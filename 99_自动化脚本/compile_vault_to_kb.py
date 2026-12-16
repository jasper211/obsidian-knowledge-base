#!/usr/bin/env python3
"""
Obsidian Vault -> product_kb_v1.json 严格校验与一键编译脚本（v1.2 / 2026-12-11）
--------------------------------------------------------------------
职责：
  1. 扫描本 Obsidian 仓库 `02_产品主卡/*.md` 中的 ```json kb-record``` 代码块；
  2. 执行严格 Schema 校验（必填字段、布尔类型、条款原文与页码出处、9 维功能键、双向链接检查）；
  3. 对「产品属性框架 v1」的 3 个扩展键执行「整体选填、存在即严格校验」
     （product_attributes / special_claims / narrative_scenarios；阶段 1 不设必填，
      未填的 65 款不受影响，避免全库校验失败中断下游同步）；
  4. 全部通过后编译生成标准 `product_kb_v1.json`，输出至：
       - 本仓库 `99_自动化脚本/dist/product_kb_v1.json`
       - 项目知识库 `产品条款与手册知识库/product_kb_v1.json`（或 `--sync-to` 指定路径）

用法：
  python3 99_自动化脚本/compile_vault_to_kb.py
  python3 99_自动化脚本/compile_vault_to_kb.py --sync-to "/path/to/product_kb_v1.json"
"""

import argparse
import datetime
import json
import re
import sys
from pathlib import Path

VAULT_ROOT = Path(__file__).resolve().parent.parent
PRODUCTS_DIR = VAULT_ROOT / "02_产品主卡"
CARRIERS_DIR = VAULT_ROOT / "01_保险公司"
MECHANISMS_DIR = VAULT_ROOT / "03_条款与核心机制"
RISKS_DIR = VAULT_ROOT / "04_风险与合规红线"
OVERVIEW_DIR = VAULT_ROOT / "00_总览与看板"
DIST_OUT = Path(__file__).resolve().parent / "dist" / "product_kb_v1.json"
DEFAULT_PROJECT_KB = Path("/Users/a112233/Desktop/Jasper工作文档（不含EA项目）/项目工作区/客户方案系统/产品条款与手册知识库/product_kb_v1.json")

FRONTMATTER_RE = re.compile(r"^---\s*\n.*?\n---\s*\n", re.DOTALL)
GAP_PAT = re.compile(r"待补|文字层损坏|编码损坏|纯图像|无法pdftotext还原")


def strip_frontmatter(md_text: str) -> str:
    return FRONTMATTER_RE.sub("", md_text or "").strip()


def audit_product_ob_maturity(rec: dict) -> tuple[str, list[str]]:
    """计算单款产品的真实 OB 成熟度等级：L2_FULL（深度满血）/ L1_STANDARD（基础完整）/ L0_INCOMPLETE（含待补缺口）。"""
    gaps: list[str] = []
    bs = rec.get("basic_specs") or {}
    if GAP_PAT.search(json.dumps(bs, ensure_ascii=False)):
        gaps.append("基础规格(缴费期/门槛/币种)因原小册子文字层损坏存在『待补』缺口")
    inv = rec.get("investment_strategy") or {}
    if GAP_PAT.search(json.dumps(inv, ensure_ascii=False)):
        gaps.append("长期目标资产配置(固收/权益比例)因原小册子编码损坏存在『待补』缺口")
    feats = rec.get("features") or {}
    for fk, fobj in feats.items():
        if GAP_PAT.search(json.dumps(fobj, ensure_ascii=False)):
            gaps.append(f"功能条款 `{fk}` 含待补缺口")
    if gaps:
        return "L0_INCOMPLETE", gaps
    if all(k in rec for k in ("product_attributes", "special_claims", "narrative_scenarios")):
        return "L2_FULL", []
    return "L1_STANDARD", []

BLOCK_RE = re.compile(r"```json\s+kb-record\s*\n(.*?)\n```", re.DOTALL)
WIKILINK_RE = re.compile(r"\[\[[^\]]+\]\]")

REQUIRED_TOP_KEYS = [
    "product_id", "aliases", "carrier", "carrier_full", "product_name",
    "sources", "basic_specs", "dividend_and_clauses", "investment_strategy",
    "features", "key_risks_and_limits",
]
REQUIRED_FEATURES = [
    "currency_conversion", "policy_split", "value_lock_in", "change_insured",
    "premium_holiday_waiver", "incapacity_protection", "retirement_income",
    "education_award", "legacy_continuation",
]

# ---------------------------------------------------------------------------
# 产品属性框架 v1 扩展键（2026-12-11 Jasper 确认「阶段 1：选填」）
#   - 三键为「整体选填」：全部不填 → 直接通过（其余 65 款主卡不受影响）；
#   - 任一出现 → 三者必须同时齐全，并执行严格校验（类型、字段、ID 引用完整性）。
#   - 不加入 REQUIRED_TOP_KEYS，避免全库 67 款校验失败、中断下游同步。
#   - schema_version 保持 1.0.0；全库补齐后再升 1.1.0 并把三键改为必填。
# ---------------------------------------------------------------------------
ATTRIBUTE_KEYS = ["product_attributes", "special_claims", "narrative_scenarios"]
ATTR_ID_RE = re.compile(r"^A\d{2}$")
SCENE_ID_RE = re.compile(r"^S\d{2}$")
SCENE_VOCAB = {f"S{i:02d}" for i in range(1, 11)}


def validate_attribute_extension(rec: dict, md_name: str) -> list[str]:
    """属性扩展键：整体选填，存在即严格校验。"""
    errs = []
    present = [k for k in ATTRIBUTE_KEYS if k in rec]
    if not present:
        return errs  # 未启用扩展 → 完全放行

    for k in ATTRIBUTE_KEYS:
        if k not in rec:
            errs.append(f"{md_name}: 属性扩展键不完整（检测到 {present}，缺少 `{k}`；三键须同时存在）")

    pa = rec.get("product_attributes")
    claims = rec.get("special_claims")
    scenes = rec.get("narrative_scenarios")
    attr_ids: set[str] = set()

    # ---- L2 属性底座 ----
    if not isinstance(pa, dict):
        errs.append(f"{md_name}: `product_attributes` 必须为对象")
    else:
        if not str(pa.get("framework_version", "")).strip():
            errs.append(f"{md_name}: `product_attributes.framework_version` 缺失或为空")
        attrs = pa.get("attributes")
        if not isinstance(attrs, list) or not attrs:
            errs.append(f"{md_name}: `product_attributes.attributes` 必须为非空列表")
        else:
            for i, a in enumerate(attrs, 1):
                if not isinstance(a, dict):
                    errs.append(f"{md_name}: `attributes[{i}]` 必须为对象")
                    continue
                aid = a.get("attr_id", "")
                if not isinstance(aid, str) or not ATTR_ID_RE.match(aid):
                    errs.append(f"{md_name}: `attributes[{i}].attr_id` 须为 Axx 格式（当前 {aid!r}）")
                elif aid in attr_ids:
                    errs.append(f"{md_name}: `attr_id` 重复：{aid}")
                else:
                    attr_ids.add(aid)
                if not str(a.get("name", "")).strip():
                    errs.append(f"{md_name}: `attributes[{i}].name` 缺失或为空")
                if not isinstance(a.get("is_admin_arrangement"), bool):
                    errs.append(f"{md_name}: `attributes[{i}].is_admin_arrangement` 必须为布尔值")
                if not str(a.get("source", "")).strip():
                    errs.append(f"{md_name}: `attributes[{i}].source` 缺失或为空（须带页码）")

    def check_refs(ids, where):
        if not isinstance(ids, list):
            errs.append(f"{md_name}: `{where}` 必须为列表")
            return
        for x in ids:
            if x not in attr_ids:
                errs.append(f"{md_name}: `{where}` 引用了 L2 未定义的 attr_id `{x}`")

    # ---- L3 特殊宣称（允许空列表 []：当原版小册子确无“市场首创/罕有/唯一”等排他宣称词时如实记空；非空时逐项严检） ----
    if not isinstance(claims, list):
        errs.append(f"{md_name}: `special_claims` 必须为列表（无特殊宣称填 []）")
    else:
        for i, c in enumerate(claims, 1):
            if not isinstance(c, dict):
                errs.append(f"{md_name}: `special_claims[{i}]` 必须为对象")
                continue
            for f in ("claim_word", "attr_id", "mechanism_one_liner",
                      "comparison_basis", "as_of_date", "client_wording_boundary", "source"):
                if not str(c.get(f, "")).strip():
                    errs.append(f"{md_name}: `special_claims[{i}].{f}` 缺失或为空")
            if c.get("attr_id") and c["attr_id"] not in attr_ids:
                errs.append(f"{md_name}: `special_claims[{i}].attr_id` 引用了 L2 未定义的属性 `{c['attr_id']}`")
            if not isinstance(c.get("is_admin_arrangement"), bool):
                errs.append(f"{md_name}: `special_claims[{i}].is_admin_arrangement` 必须为布尔值")

    # ---- L4 叙事场景 ----
    if not isinstance(scenes, list) or not scenes:
        errs.append(f"{md_name}: `narrative_scenarios` 必须为非空列表")
    else:
        sids: set[str] = set()
        for i, s in enumerate(scenes, 1):
            if not isinstance(s, dict):
                errs.append(f"{md_name}: `narrative_scenarios[{i}]` 必须为对象")
                continue
            sid = s.get("scene_id", "")
            if not isinstance(sid, str) or not SCENE_ID_RE.match(sid):
                errs.append(f"{md_name}: `narrative_scenarios[{i}].scene_id` 须为 Sxx 格式（当前 {sid!r}）")
            elif sid in sids:
                errs.append(f"{md_name}: `scene_id` 重复：{sid}")
            else:
                sids.add(sid)
            if not str(s.get("scene_name", "")).strip():
                errs.append(f"{md_name}: `narrative_scenarios[{i}].scene_name` 缺失或为空")
            if not str(s.get("boundary", "")).strip():
                errs.append(f"{md_name}: `narrative_scenarios[{i}].boundary` 缺失或为空（场景边界必填）")
            check_refs(s.get("primary_attrs"), f"narrative_scenarios[{i}].primary_attrs")
            check_refs(s.get("supporting_attrs"), f"narrative_scenarios[{i}].supporting_attrs")
        for sid in sorted(SCENE_VOCAB - sids):
            errs.append(f"{md_name}: 场景词表缺 `{sid}`（册子无对应内容时须填显式 not_covered 记录）")

    return errs


def validate_record(rec: dict, md_name: str, md_text: str) -> list[str]:
    errs = []
    # 1. 双向链接检查
    links = WIKILINK_RE.findall(md_text)
    if len(links) < 4:
        errs.append(f"{md_name}: 双向链接 [[...]] 数量过少（当前 {len(links)} 个，至少需要关联保司、条款出处、机制与风险共 >=4 个）")

    # 2. 顶层必填键
    for k in REQUIRED_TOP_KEYS:
        if k not in rec:
            errs.append(f"{md_name}: 缺少顶层必填字段 `{k}`")
    if errs:
        return errs

    if not isinstance(rec["product_id"], str) or not rec["product_id"].strip():
        errs.append(f"{md_name}: `product_id` 必须为非空字符串")
    if not isinstance(rec["aliases"], list) or len(rec["aliases"]) < 2:
        errs.append(f"{md_name}: `aliases` 必须为至少包含 2 个别名的列表")

    # 3. 官方来源检查
    src = rec["sources"]
    for sk in ("policy_doc", "brochure"):
        if not isinstance(src.get(sk), dict) or not str(src[sk].get("doc_code", "")).strip():
            errs.append(f"{md_name}: `sources.{sk}.doc_code` 缺失或为空（必须填写官方文件编号）")

    # 4. 基础规格检查
    bs = rec["basic_specs"]
    if not isinstance(bs.get("currency_count"), int):
        errs.append(f"{md_name}: `basic_specs.currency_count` 必须为整数")
    if not isinstance(bs.get("cooling_off_days"), int):
        errs.append(f"{md_name}: `basic_specs.cooling_off_days` 必须为整数")

    # 5. 红利与条款原文检查
    dc = rec["dividend_and_clauses"]
    for bk in ("rb_cv_guaranteed", "loan_termination_includes_rb"):
        if not isinstance(dc.get(bk), bool):
            errs.append(f"{md_name}: `dividend_and_clauses.{bk}` 必须为布尔值 true/false")
    for ck in ("rb_clause", "tb_clause", "loan_termination_clause"):
        cobj = dc.get(ck)
        if not isinstance(cobj, dict) or not str(cobj.get("ref", "")).strip() or not str(cobj.get("quote", "")).strip():
            errs.append(f"{md_name}: `dividend_and_clauses.{ck}` 必须同时包含非空的 `ref`（出处页码）与 `quote`（原文摘录）")

    # 6. 投资策略检查
    inv = rec["investment_strategy"]
    if not isinstance(inv, dict) or not str(inv.get("ref", "")).strip() or not str(inv.get("summary", "")).strip():
        errs.append(f"{md_name}: `investment_strategy` 必须包含非空的 `ref`（小册子页码）与 `summary`")

    # 7. 9 维功能键检查
    feats = rec["features"]
    if not isinstance(feats, dict):
        errs.append(f"{md_name}: `features` 必须为对象")
    else:
        for fk in REQUIRED_FEATURES:
            fobj = feats.get(fk)
            if not isinstance(fobj, dict) or not isinstance(fobj.get("available"), bool) or not str(fobj.get("detail", "")).strip():
                errs.append(f"{md_name}: `features.{fk}` 缺失或格式不完整（须含布尔值 `available` 与非空 `detail`）")

    # 8. 风险清单检查
    if not isinstance(rec["key_risks_and_limits"], list) or len(rec["key_risks_and_limits"]) < 1:
        errs.append(f"{md_name}: `key_risks_and_limits` 必须至少包含 1 条风险/限制说明")

    # 9. 产品属性框架 v1 扩展键（整体选填，存在即严格校验）
    errs.extend(validate_attribute_extension(rec, md_name))

    return errs


def compile_vault(sync_to: Path | None = None) -> dict:
    products = {}
    all_errors = []
    md_files = sorted(PRODUCTS_DIR.glob("*.md"))
    if not md_files:
        raise SystemExit(f"[ERROR] 未在 {PRODUCTS_DIR} 找到任何产品主卡 .md 文件")

    for md in md_files:
        text = md.read_text(encoding="utf-8")
        m = BLOCK_RE.search(text)
        if not m:
            all_errors.append(f"{md.name}: 未找到 ```json kb-record ... ``` 代码块")
            continue
        try:
            rec = json.loads(m.group(1))
        except json.JSONDecodeError as e:
            all_errors.append(f"{md.name}: json kb-record JSON 语法错误 -> {e}")
            continue

        errs = validate_record(rec, md.name, text)
        if errs:
            all_errors.extend(errs)
            continue

        pid = rec["product_id"]
        if pid in products:
            all_errors.append(f"{md.name}: product_id `{pid}` 重复")
            continue
        ob_tier, ob_gaps = audit_product_ob_maturity(rec)
        rec["ob_tier"] = ob_tier
        rec["ob_gaps"] = ob_gaps
        rec["vault_card_file"] = md.name
        prose_part = strip_frontmatter(text[:m.start()])
        split_idx = prose_part.find("## 机器可读知识库记录")
        if split_idx != -1:
            prose_part = prose_part[:split_idx]
        rec["vault_markdown_body"] = prose_part.strip()
        products[pid] = rec
        print(f"[OK] 校验通过 [{ob_tier}]: {pid} ({rec['carrier']}《{rec['product_name']}》) <- {md.name}")

    if all_errors:
        print("\n[SCHEMA_CHECK_FAILED] 以下问题未通过严格校验，已拒绝写入 product_kb_v1.json：", file=sys.stderr)
        for idx, err in enumerate(all_errors, 1):
            print(f"  {idx}. {err}", file=sys.stderr)
        sys.exit(1)

    print(f"[ALL_SCHEMA_CHECKS_PASSED] 共 {len(products)} 款产品全部通过严格字段与原文溯源校验！")

    carrier_profiles = {}
    if CARRIERS_DIR.exists():
        for cmd in sorted(CARRIERS_DIR.glob("*.md")):
            raw_c = cmd.read_text(encoding="utf-8")
            cname = cmd.stem.split("_")[0]
            carrier_profiles[cname] = strip_frontmatter(raw_c)

    mechanism_notes = {}
    if MECHANISMS_DIR.exists():
        for mmd in sorted(MECHANISMS_DIR.glob("*.md")):
            mechanism_notes[mmd.stem] = strip_frontmatter(mmd.read_text(encoding="utf-8"))

    risk_redlines = {}
    if RISKS_DIR.exists():
        for rmd in sorted(RISKS_DIR.glob("*.md")):
            risk_redlines[rmd.stem] = strip_frontmatter(rmd.read_text(encoding="utf-8"))

    matrix_8d_md = ""
    if (OVERVIEW_DIR / "8维核心机制横向对照.md").exists():
        matrix_8d_md = strip_frontmatter((OVERVIEW_DIR / "8维核心机制横向对照.md").read_text(encoding="utf-8"))

    tier_counts = {
        "L2_FULL": sum(1 for r in products.values() if r.get("ob_tier") == "L2_FULL"),
        "L1_STANDARD": sum(1 for r in products.values() if r.get("ob_tier") == "L1_STANDARD"),
        "L0_INCOMPLETE": sum(1 for r in products.values() if r.get("ob_tier") == "L0_INCOMPLETE"),
    }

    payload = {
        "schema_version": "1.0.0",
        "updated_at": datetime.date.today().isoformat(),
        "storage_policy": "OBSIDIAN_SSOT_TO_SERVER_JSON（本地唯一真相源在 OB知识库_vault，通过 compile_vault_to_kb.py 校验编译后同步至服务器供 kb_loader.py 远程调用）",
        "source_vault": VAULT_ROOT.name,
        "product_count": len(products),
        "ob_tier_counts": tier_counts,
        "attribute_framework_version": "1.0",
        "attribute_enabled_products": sorted(pid for pid, r in products.items() if "product_attributes" in r),
        "carrier_profiles": carrier_profiles,
        "mechanism_notes": mechanism_notes,
        "risk_redlines": risk_redlines,
        "matrix_8d_md": matrix_8d_md,
        "products": products,
    }

    DIST_OUT.parent.mkdir(parents=True, exist_ok=True)
    DIST_OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"[DONE] 已编译输出 -> {DIST_OUT}（共 {len(products)} 款产品）")

    target = sync_to or (DEFAULT_PROJECT_KB if DEFAULT_PROJECT_KB.parent.exists() else None)
    if target:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"[SYNC] 已同步至项目知识库 -> {target}")

    return payload


def main():
    parser = argparse.ArgumentParser(description="校验并编译 Obsidian 产品主卡为 product_kb_v1.json")
    parser.add_argument("--sync-to", type=Path, default=None, help="额外同步目标路径（默认同步到客户方案系统知识库）")
    args = parser.parse_args()
    compile_vault(args.sync_to)


if __name__ == "__main__":
    main()
