---
type: sop
updated_at: 2026-12-11
target_audience: 其他可执行入库的 AI 模型（如具备企业微信微盘读取能力的模型）
---

# 港险产品知识库 · 给其他模型的入库执行手册（SOP）

> **目标**：把企业微信微盘中的官方「保单条款 + 产品小册子」高保真转化为本 Obsidian Vault 的双向链接笔记，并通过 `99_自动化脚本/compile_vault_to_kb.py` 严格校验后编译生成 `product_kb_v1.json`。

---

## 一、五条硬性红线（违反即打回）
1. **轻量模式**：只写入 Markdown 笔记，**不要把原始 PDF 拷贝进本 Vault**（原始文件留在企业微信微盘或外部存档）。
2. **逐字摘录 + 必须标页码**：红利性质条款、保单借款自动终止条款、贷款超额/主要产品风险条款，**必须逐字摘录官方原文并标注条款编号与页码**（如 `保单条款（编号）第X页 第X条`），严禁用口水话改写或凭记忆编造。
3. **不篡改英文 Key 名**：`02_产品主卡/*.md` 底部的 ```` ```json kb-record ```` 代码块中所有英文键名必须与下述模板 100% 一致（参考样板：[[永明_万年青星河尊享III]]、[[友邦_财富盈活]]）。
4. **必须打通双向链接**：每入库 1 款产品，必须同步维护 6 个目录：
   - `01_保险公司/`：若保司节点不存在则新建（如 `宏利_ML.md`、`保诚_PRU.md`、`安盛_AXA.md`、`富卫_FWD.md`、`安达_CHUBB.md`）；若已存在则追加新产品链接。
   - `02_产品主卡/`：新建 `<保司简称>_<产品简称>.md`（含 YAML frontmatter + 可读正文 + `json kb-record`）。
   - `03_条款与核心机制/`：挂载已有机制节点（如 `[[多币种转换机制]]`、`[[复归红利现金价值非保证]]`）；若出现全市场独有新机制，可新建机制节点并双向互链。
   - `04_风险与合规红线/`：挂载适用红线节点（如 `[[保单贷款超额1个月强平风险]]`、`[[6.5%监管演示上限]]`、`[[悲观假设不跨家排名红线]]`、`[[21日冷静期与退保折损]]`）。
   - `05_官方原文出处/`：为每份条款 PDF 和小册子 PDF 各建 1 篇出处索引笔记（记录文件编号、页数、关键页码锚点）。
   - `00_总览与看板/`：同步更新 [[港险产品知识库总览]]、[[8维核心机制横向对照]]、[[微盘同步与入库台账]]。
5. **必须跑通严格校验**：每入库完 1 批产品，必须执行：
   ```bash
   python3 99_自动化脚本/compile_vault_to_kb.py
   ```
   若脚本报错（退出码非 0），必须按报错提示逐条补齐修复，直到打印 `[ALL_SCHEMA_CHECKS_PASSED]` 与 `[DONE]` 为止。

---

## 二、`02_产品主卡/*.md` 必填 `json kb-record` 标准字段模板
> 特别说明：若某产品**没有**归原/复归红利（例如宏利《宏挚传承》仅有保证现价 + 终期红利），请将 `rb_cv_guaranteed` 设为 `false`，`loan_termination_includes_rb` 设为 `false`，并在 `rb_clause.quote` 写明「本计划不设每年派发之归原/复归红利，仅提供保证现金价值及非保证终期红利（附出处页码）」。

```json
{
  "product_id": "CARRIER_PRODCODE（如 PRU_TRST / ML_GV / AXA_FM2 / FWD_MW2 / CHUBB_ML）",
  "aliases": ["计划书简称", "保司简称", "中文产品全名", "英文产品名"],
  "carrier": "保司简称（如 保诚 / 宏利 / 安盛 / 富卫 / 安达）",
  "carrier_full": "保险公司法定全称",
  "product_name": "产品官方中文全名",
  "sources": {
    "policy_doc": { "doc_code": "条款官方编号", "title": "条款文件标题（含页数）", "pages": 30 },
    "brochure": { "doc_code": "小册子官方编号", "title": "小册子标题（含页数与编印年月）", "pages": 36 }
  },
  "basic_specs": {
    "pay_terms": ["一次性", "5年"],
    "min_annual_premium": { "5年": "最低年缴金额（附币种）" },
    "issue_age": { "5年": "0–75岁" },
    "currencies": ["USD", "HKD", "RMB"],
    "currency_count": 3,
    "cooling_off_days": 21
  },
  "dividend_and_clauses": {
    "structure_type": "三段式 / 两段式说明",
    "rb_cv_guaranteed": false,
    "loan_termination_includes_rb": false,
    "rb_clause": { "ref": "保单条款（编号）第X页 第X条", "quote": "逐字摘录原文" },
    "tb_clause": { "ref": "保单条款（编号）第X页 第X条", "quote": "逐字摘录原文" },
    "loan_termination_clause": { "ref": "保单条款（编号）第X页 第X条", "quote": "逐字摘录原文" },
    "loan_excess_risk_clause": { "ref": "小册子（编号）第X页 风险第X条（如有）", "quote": "逐字摘录原文（无则写无明示）" },
    "loan_cap_rule": "保单贷款上限规则（附页码）",
    "surrender_delay_right": "退保/贷款延期支付权利（附页码）"
  },
  "investment_strategy": {
    "ref": "产品小册子（编号）第X页",
    "range": { "fixed_income": "XX%–XX%", "growth_assets": "XX%–XX%" },
    "long_term_target": { "fixed_income": "XX%–XX%", "growth_assets": "XX%–XX%" },
    "summary": "一句话概括目标资产配置与地域侧重"
  },
  "features": {
    "currency_conversion": { "available": true, "start_year": 3, "count": 9, "detail": "详述" },
    "policy_split": { "available": true, "start_year": 3, "detail": "详述" },
    "value_lock_in": { "available": true, "start_year": 10, "range_pct": "10%–50%", "unlock_available": false, "detail": "详述" },
    "change_insured": { "available": true, "detail": "详述" },
    "premium_holiday_waiver": { "available": true, "detail": "详述" },
    "incapacity_protection": { "available": true, "detail": "详述" },
    "retirement_income": { "available": true, "detail": "详述" },
    "education_award": { "available": false, "detail": "详述或写无此项奖赏" },
    "legacy_continuation": { "available": true, "detail": "详述" }
  },
  "key_risks_and_limits": [
    "风险或限制点 1（含页码出处）",
    "风险或限制点 2",
    "风险或限制点 3"
  ]
}
```


---

## 二之补、可选扩展字段：产品属性框架 v1（2026-12-11 起）

- **规范文件**：[[产品属性框架_v1]]，即 `00_总览与看板/产品属性框架_v1.md`。
- 自 2026-12-11 起，`json kb-record` 可**选填** 3 个顶层键：`product_attributes`（L1 补强＋L2 属性）、`special_claims`（L3 特殊宣称）、`narrative_scenarios`（L4 属性→叙事场景映射）。
- **整体选填**：三键全不填时不影响编译；任一填入则三者必须同时齐全，`compile_vault_to_kb.py` 会严格校验 `attr_id` 引用完整性、`comparison_basis`／`as_of_date`、`is_admin_arrangement` 布尔类型与 `S01–S10` 场景覆盖。
- 这 3 个键是**模板之外的可选扩展**，不计入红线 3 的「必填英文 key 100% 一致」检查；**既有英文 key 一律不得改动**。
- 目前仅 [[永明_万年青星河尊享III]]（`SLHK_SJG3`）与 [[友邦_财富盈活]]（`AIA_WF`）两张主卡已填，作为样板；其余产品按框架逐步补齐。

---

## 三、可直接复制给「能读企微微盘的其他模型」的标准提示词

> 每次让其他模型同步新产品时，直接复制下方整段发给它（只需替换【】里的产品名/微盘路径）：

```text
请从企业微信微盘读取【这里填产品名或微盘文件夹路径，例如：保诚《信守明天》、宏利《宏挚传承》】的官方「保单条款」与「产品小册子」PDF，并将其结构化入库到我本机的 Obsidian 知识库：
/Users/a112233/Desktop/Jasper工作文档（不含EA项目）/OB知识库_vault

执行前请务必先完整阅读以下 3 份文件并严格 1:1 遵循：
1. 00_总览与看板/README_给其他模型的入库执行手册.md
2. 02_产品主卡/永明_万年青星河尊享III.md（样板 A：归原红利派发即保证）
3. 02_产品主卡/友邦_财富盈活.md（样板 B：复归红利现金价值非保证 + 贷款超额风险）

硬性要求：
1. 严禁把 PDF 文件拷进 OB 仓库（保持轻量模式），只写 Markdown 笔记。
2. 所有条款摘录必须逐字引用 PDF 原文并标注官方文件编号、条款号与页码，绝不估算或编造。
3. 同步更新 01_保险公司/、02_产品主卡/（含完整 json kb-record 块）、03_条款与核心机制/、04_风险与合规红线/、05_官方原文出处/ 及 00_总览与看板/ 下的三张总表，确保 [[双向链接]] 完整。
4. 写完后必须在终端运行：
   python3 "/Users/a112233/Desktop/Jasper工作文档（不含EA项目）/OB知识库_vault/99_自动化脚本/compile_vault_to_kb.py"
   若校验报错，请按报错提示逐项修到 [ALL_SCHEMA_CHECKS_PASSED] 与 [DONE] 为止，最后向我汇报新增产品清单、关键条款页码及编译后的产品总数。
```
