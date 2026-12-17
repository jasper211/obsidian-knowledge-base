---
type: product
product_id: CHUBB_MLFZ
carrier: 安达
carrier_code: CHUBB
product_name: 安达传承守创保险计划 V – 丰足
policy_doc_code: NB482/25.07 (HRF)
brochure_code: 传承守创V小册子_20250630
rb_cv_guaranteed: false
currency_count: 1
cooling_off_days: 21
tags:
  - 港险储蓄
  - 安达
  - 增保红利
  - 31天强平
---

# 安达《传承守创保险计划 V – 丰足》（CHUBB_MLFZ）

- **所属保司**：[[安达_CHUBB]]
- **官方来源**：[[安达_保单条款_NB482]] ｜ [[安达_产品小册子_传承守创V共用]]（与丰成共用，MD5 相同）
- **英文名**：Chubb MyLegacy Insurance Plan V – Harvest
- **核心优势机制**：[[复归红利现金价值非保证]]｜[[红利锁定与解锁机制]]｜[[保单拆分与传承指定]]｜[[保费假期与延缴宽限]]｜[[保单贷款超额1个月强平风险]]｜[[21日冷静期与退保折损]]

## 一、核心法定条款摘录
- 增保／终期结构与丰成相同（第40页）；**仅 5 年缴**，终期红利需生效满 5 年（第39页）。
- 贷款超额 **31 天**强平（第43页）——文义与丰成相同。

## 二、与丰成差异
- 缴付年期仅 5 年；分拆自第 6 个保单周年日；条款编号 NB482/HRF。

---

## 机器可读知识库记录（`compile_vault_to_kb.py` 自动编译源）
```json kb-record
{
  "product_id": "CHUBB_MLFZ",
  "aliases": [
    "MLFZ",
    "CHUBB_MLFZ",
    "传承守创V丰足",
    "安达传承守创V—丰足",
    "MyLegacy V Harvest",
    "Chubb MyLegacy Insurance Plan V – Harvest"
  ],
  "carrier": "安达",
  "carrier_full": "安達人壽保險香港有限公司",
  "product_name": "安达传承守创保险计划 V – 丰足",
  "sources": {
    "policy_doc": {
      "doc_code": "NB482/25.07 (HRF)",
      "title": "安达传承守创 V – 丰足 保单条款（48页；中英对照）",
      "pages": 48
    },
    "brochure": {
      "doc_code": "传承守创V小册子_20250630（与丰成MD5相同）",
      "title": "安达传承守创 V 产品小册子（16页；与丰成同一文件内容，MD5=28eb7269…）",
      "pages": 16
    }
  },
  "basic_specs": {
    "pay_terms": [
      "5年"
    ],
    "min_annual_premium": {
      "5年": "见共用图像小册子（文字层缺失，待补）"
    },
    "issue_age": {
      "5年": "见共用图像小册子（待补）"
    },
    "currencies": [
      "USD"
    ],
    "currency_count": 1,
    "cooling_off_days": 21
  },
  "dividend_and_clauses": {
    "structure_type": "三段式（保证现金价值 + 增保红利 + 终期红利；可配合支付储备户口／锁定）",
    "rb_cv_guaranteed": false,
    "loan_termination_includes_rb": true,
    "rb_clause": {
      "ref": "保单条款（NB482/25.07）中文第40页 第6.2.2条",
      "quote": "派發紅利時，我們會釐定派發至您的保單的增保紅利之參考價值金額。一經派發至您的保單，參考價值將獲保證，並會永久成為您的保單的一部份。……累積增保紅利的現金價值為非保證，我們將於支付該現金價值時釐定其金額。"
    },
    "tb_clause": {
      "ref": "保单条款（NB482/25.07）中文第39–40页",
      "quote": "終期紅利的參考價值及現金價值均為非保證……（丰足）保費繳付年期5年，您的保單需生效之年期以獲得終期紅利：5年。"
    },
    "loan_termination_clause": {
      "ref": "保单条款中文第32页 第2.11条f；第43页 第8.1.5条（与丰成同文，文档号 NB482/HRF）",
      "quote": "未償還貸款及其累積利息超過現金價值及任何累積增保紅利的現金價值之總和。……如在該通知日期的 31 天內仍未償還貸款時，您的保單將會自動終止。"
    },
    "loan_excess_risk_clause": {
      "ref": "保单条款第43页 第8.1.5条",
      "quote": "超额通知后 31 天强平；终止线含现金价值 + 累积增保红利现金价值，不含未计入之终期红利现价。"
    },
    "loan_cap_rule": "现金价值之90% + 累积增保红利现金价值之90%，扣除负债（第43页）",
    "surrender_delay_right": "贷款发放可延迟至多6个月（第43页）"
  },
  "investment_strategy": {
    "ref": "共用图像小册子（与丰成 MD5 相同）— 无文字层",
    "range": {
      "fixed_income": "待补（图像小册子）",
      "growth_assets": "待补（图像小册子）"
    },
    "long_term_target": {
      "fixed_income": "待补（图像小册子）",
      "growth_assets": "待补（图像小册子）"
    },
    "summary": "与丰成共用同一小册子文件；投资比例待 OCR 补录。"
  },
  "features": {
    "currency_conversion": {
      "available": false,
      "detail": "同丰成；图像小册子待补。"
    },
    "policy_split": {
      "available": true,
      "start_year": 6,
      "detail": "5年缴：自第6个保单周年日起可申请部份退保价值转换分拆保单（第47页）。"
    },
    "value_lock_in": {
      "available": true,
      "detail": "终期红利锁定至支付储备户口（第8.5条一带）。"
    },
    "change_insured": {
      "available": true,
      "detail": "条款含更改受保人。"
    },
    "premium_holiday_waiver": {
      "available": true,
      "detail": "条款设保费假期。"
    },
    "incapacity_protection": {
      "available": true,
      "detail": "备用定期提取指示（第47页 8.9）。"
    },
    "retirement_income": {
      "available": true,
      "detail": "现金提取、年金选择、备用定期提取。"
    },
    "education_award": {
      "available": false,
      "detail": "条款摘录未见学术成就奖。"
    },
    "legacy_continuation": {
      "available": true,
      "detail": "分拆、更改受保人、人寿保险金支付选择。"
    }
  },
  "key_risks_and_limits": [
    "仅5年缴；终期红利需生效满5年（第39页）——与丰成不同。",
    "贷款超额 31 天强平（第43页）。",
    "文档编号 NB482/HRF；小册子与丰成内容相同（MD5 一致）。"
  ]
}
```
