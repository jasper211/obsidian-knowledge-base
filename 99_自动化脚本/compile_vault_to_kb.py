#!/usr/bin/env python3
"""
Obsidian Vault -> product_kb_v1.json 严格校验与一键编译脚本（v1.1）
--------------------------------------------------------------------
职责：
  1. 扫描本 Obsidian 仓库 `02_产品主卡/*.md` 中的 ```json kb-record``` 代码块；
  2. 执行严格 Schema 校验（必填字段、布尔类型、条款原文与页码出处、9 维功能键、双向链接检查）；
  3. 全部通过后编译生成标准 `product_kb_v1.json`，输出至：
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
DIST_OUT = Path(__file__).resolve().parent / "dist" / "product_kb_v1.json"
DEFAULT_PROJECT_KB = Path("/Users/a112233/Desktop/Jasper工作文档（不含EA项目）/项目工作区/客户方案系统/产品条款与手册知识库/product_kb_v1.json")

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
        products[pid] = rec
        print(f"[OK] 校验通过: {pid} ({rec['carrier']}《{rec['product_name']}》) <- {md.name}")

    if all_errors:
        print("\n[SCHEMA_CHECK_FAILED] 以下问题未通过严格校验，已拒绝写入 product_kb_v1.json：", file=sys.stderr)
        for idx, err in enumerate(all_errors, 1):
            print(f"  {idx}. {err}", file=sys.stderr)
        sys.exit(1)

    print(f"[ALL_SCHEMA_CHECKS_PASSED] 共 {len(products)} 款产品全部通过严格字段与原文溯源校验！")

    payload = {
        "schema_version": "1.0.0",
        "updated_at": datetime.date.today().isoformat(),
        "storage_policy": "OBSIDIAN_SSOT_TO_SERVER_JSON（本地唯一真相源在 OB知识库_vault，通过 compile_vault_to_kb.py 校验编译后同步至服务器供 kb_loader.py 远程调用）",
        "source_vault": VAULT_ROOT.name,
        "product_count": len(products),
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
