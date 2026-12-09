---
type: product
product_id: CHUBB_MLFC
carrier: 安达
carrier_code: CHUBB
product_name: 安达传承守创保险计划 V – 丰成
policy_doc_code: NB481/25.07 (HRE)
brochure_code: 传承守创V小册子_20250630
rb_cv_guaranteed: false
currency_count: 1
cooling_off_days: 21
tags: [港险储蓄, 安达, 增保红利, 31天强平]
---

# 安达《传承守创保险计划 V – 丰成》（CHUBB_MLFC）

- **所属保司**：[[安达_CHUBB]]
- **官方来源**：[[安达_保单条款_NB481]] ｜ [[安达_产品小册子_传承守创V共用]]
- **英文名**：Chubb MyLegacy Insurance Plan V – Blossom
- **核心优势机制**：[[复归红利现金价值非保证]]（增保红利参考价值一经派发获保证）｜[[红利锁定与解锁机制]]｜[[保单拆分与传承指定]]｜[[保费假期与延缴宽限]]｜[[保单贷款超额1个月强平风险]]｜[[21日冷静期与退保折损]]

## 一、核心法定条款摘录
- **增保红利（第40页）**：参考价值一经派发获保证；累积增保红利现金价值非保证。
- **借款终止（第32、43页）**：未偿还贷款及利息超过现金价值 + 累积增保红利现金价值 → 通知后 **31 天**内未偿还则自动终止。

## 二、与丰足差异（条款）
- 缴付年期：2／5／8／12 年（丰足仅 5 年）。
- 终期红利起算年期及分拆起始周年随缴付年期而变（第39、47页）。

---

## 机器可读知识库记录（`compile_vault_to_kb.py` 自动编译源）
```json kb-record
{
  "product_id": "CHUBB_MLFC",
  "aliases": [
    "MLFC",
    "CHUBB_MLFC",
    "传承守创V丰成",
    "安达传承守创V—丰成",
    "MyLegacy V Blossom",
    "Chubb MyLegacy Insurance Plan V – Blossom"
  ],
  "carrier": "安达",
  "carrier_full": "安達人壽保險香港有限公司",
  "product_name": "安达传承守创保险计划 V – 丰成",
  "sources": {
    "policy_doc": {
      "doc_code": "NB481/25.07 (HRE)",
      "title": "安达传承守创 V – 丰成 保单条款（48页；中英对照）",
      "pages": 48
    },
    "brochure": {
      "doc_code": "传承守创V小册子_20250630（与丰足MD5相同）",
      "title": "安达传承守创 V 产品小册子（16页；与丰足为同一文件内容）",
      "pages": 16
    }
  },
  "basic_specs": {
    "pay_terms": [
      "2年",
      "5年",
      "8年",
      "12年"
    ],
    "min_annual_premium": {
      "各缴付年期": "最低名义／保费门槛见产品小册子（该小册子为纯图像PDF、无文字层，本批未能 pdftotext／pymupdf 抽取；缺口待 OCR 或官方可检索版本补录）"
    },
    "issue_age": {
      "各缴付年期": "见小册子（同上图像缺口）；条款未在摘录页列出完整年龄表"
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
      "ref": "保单条款（NB481/25.07）中文第40页 第6.2.2条（增保红利对应复归／归原类）",
      "quote": "派發紅利時，我們會釐定派發至您的保單的增保紅利之參考價值金額。一經派發至您的保單，參考價值將獲保證，並會永久成為您的保單的一部份。……累積增保紅利的現金價值為非保證，我們將於支付該現金價值時釐定其金額。"
    },
    "tb_clause": {
      "ref": "保单条款（NB481/25.07）中文第39–40页 第6.2条",
      "quote": "終期紅利的參考價值及現金價值均為非保證，我們將於支付該等價值時釐定其金額。由第3個保單週年日起每年派發增保紅利；终期红利视缴付年期需生效满3／6／6／8年（对应2／5／8／12年缴）。"
    },
    "loan_termination_clause": {
      "ref": "保单条款中文第32页 第2.11条f；第43页 第8.1.5条",
      "quote": "未償還貸款及其累積利息超過現金價值及任何累積增保紅利的現金價值之總和。……如在該通知日期的 31 天內仍未償還貸款時，您的保單將會自動終止。"
    },
    "loan_excess_risk_clause": {
      "ref": "保单条款第43页 第8.1.5条；英文第19页对应条文",
      "quote": "超额后发通知，31天内未偿还则自动终止（一个月强平型）。现金价值定义不含累积增保红利现价及终期红利现价（第39页 6.1.2），但终止线另加增保红利现价。"
    },
    "loan_cap_rule": "上限为现金价值之90% + 累积增保红利现金价值之90%，扣除负债（第43页 第8.1.1条）",
    "surrender_delay_right": "贷款发放可延迟至多6个月；提取延期30天或以上付息（第43页一带）"
  },
  "investment_strategy": {
    "ref": "产品小册子（与丰足共用，20250630）— 纯图像无文字层，未能摘录资产百分比",
    "range": {
      "fixed_income": "待补（图像小册子）",
      "growth_assets": "待补（图像小册子）"
    },
    "long_term_target": {
      "fixed_income": "待补（图像小册子）",
      "growth_assets": "待补（图像小册子）"
    },
    "summary": "小册子 PDF 无文字层（pymupdf／pdftotext 均空），投资比例待 OCR 或官方可检索版补录；机制与红利摘录以保单条款为准。"
  },
  "features": {
    "currency_conversion": {
      "available": false,
      "detail": "条款／已摘录页未见多币种签发表；以保单货币为准（缺口：图像小册子）。"
    },
    "policy_split": {
      "available": true,
      "detail": "部份退保价值转换至分拆保单；2／5／8／12年缴分别自第3／6／9／13个保单周年日起（第47页）。"
    },
    "value_lock_in": {
      "available": true,
      "detail": "终期红利可锁定至支付储备户口（定义及第8.5条一带）。"
    },
    "change_insured": {
      "available": true,
      "detail": "条款含更改受保人。"
    },
    "premium_holiday_waiver": {
      "available": true,
      "detail": "条款设保费假期（第37页一带）。"
    },
    "incapacity_protection": {
      "available": true,
      "detail": "备用定期提取指示：确诊指定疾病可执行（第47页 8.9）。"
    },
    "retirement_income": {
      "available": true,
      "detail": "现金提取、年金选择、备用定期提取。"
    },
    "education_award": {
      "available": false,
      "detail": "未见与多元货币相同之学术成就奖专条（本产品条款摘录未列）。"
    },
    "legacy_continuation": {
      "available": true,
      "detail": "分拆保单、更改受保人、人寿保险金支付选择。"
    }
  },
  "key_risks_and_limits": [
    "增保红利现金价值非保证；终期红利参考价值及现价均非保证（第40页）。",
    "贷款超额后 31 天强平（第43页）——适用 [[保单贷款超额1个月强平风险]]。",
    "与丰足条款差异：缴付年期 2/5/8/12 年及对应终期红利／分拆起始年不同；文档编号 NB481/HRE。",
    "共用小册子为纯图像，规格／投资比例待补。"
  ]
}
```
