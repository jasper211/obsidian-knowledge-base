---
type: product
product_id: BLUE_WWGXB3
carrier: BLUE
carrier_code: BLUE
product_name: WeWealth「GO 息寶 3」储蓄保险计划
policy_doc_code: BBPSAR31-PPTC-260227
brochure_code: BBPSAR31-PBTC-260227
rb_cv_guaranteed: false
currency_count: 1
cooling_off_days: 21
tags: [港险储蓄, BLUE, 终期红利, 无复归, 小册子编码损坏]
---

# BLUE《WeWealth「GO 息寶 3」储蓄保险计划》（BLUE_WWGXB3）

- **所属保司**：[[BLUE_BLUE]]
- **官方来源**：[[BLUE_保单条款_BBPSAR31-PPTC-260227]] ｜ [[BLUE_产品小册子_BBPSAR31-PBTC-260227]]
- **核心优势机制**：[[保单拆分与传承指定]]
- **红利与风险披露**：[[21日冷静期与退保折损]]｜[[6.5%监管演示上限]]｜[[悲观假设不跨家排名红线]]

## 一、核心法定条款摘录
- **冷静期（条款 p.1）**：> “冷静期为发出保单合约或保单签发通知书予保单持有人后二十一（21）历日内（以较先者为准）。”
- **终期红利（条款 p.2）**：> “由第四（4）个保单周年日起，终期红利将会于每个保单周年日公布……终期红利并不是永久附加于本保单。……因此已公布的终期红利的金额并非保证。”
- **身故（条款 p.2）**：已缴总保费102% 与 保证现金价值100% 之较高者，加终期红利（如有）。
- **公司定义（条款 p.19）**：> “我们、我们的、本公司 指 Blue Insurance Limited。”

## 二、客观限制／缺口
- 条款**未见保单贷款／自动保费贷款专条**（对比时勿套用贷款超额红线）。
- 产品小册子 Illustrator 文字层 CJK **无法 pdftotext 还原**；投保年龄、缴付年期、最低保费、目标资产配置 **待补**。

---

## 机器可读知识库记录（`compile_vault_to_kb.py` 自动编译源）
```json kb-record
{
  "product_id": "BLUE_WWGXB3",
  "aliases": [
    "WeWealth GO 息宝 3",
    "WeWealth「GO 息寶 3」",
    "GO息宝3",
    "息宝3",
    "WWGXB3"
  ],
  "carrier": "BLUE",
  "carrier_full": "Blue Insurance Limited",
  "product_name": "WeWealth「GO 息寶 3」储蓄保险计划",
  "sources": {
    "policy_doc": {
      "doc_code": "BBPSAR31-PPTC-260227",
      "title": "WeWealth「GO 息寶 3」储蓄保险计划 保单条款（约19页）",
      "pages": 19
    },
    "brochure": {
      "doc_code": "BBPSAR31-PBTC-260227",
      "title": "WeWealth「GO 息寶 3」产品小册子（约10页；CJK文字层损坏）",
      "pages": 10
    }
  },
  "basic_specs": {
    "pay_terms": ["见产品小册子（文字层损坏，待补）"],
    "min_annual_premium": {
      "各档": "最低保费／名义金额见产品小册子（Illustrator编码损坏，待补）"
    },
    "issue_age": {
      "各档": "投保年龄见产品小册子（文字层损坏，待补）"
    },
    "currencies": ["待补（条款仅述保单附表货币或等值港元支付；意外身故上限以美元表述）"],
    "currency_count": 1,
    "cooling_off_days": 21
  },
  "dividend_and_clauses": {
    "structure_type": "保证现金价值 + 终期红利[自第4保单周年公布，非永久附加、非保证]；无复归／归原／年终红利结构；条款未见保单贷款专条",
    "rb_cv_guaranteed": false,
    "loan_termination_includes_rb": false,
    "rb_clause": {
      "ref": "保单条款（BBPSAR31-PPTC-260227）— 无复归红利；见第2.2条终期红利",
      "quote": "本保单为分红保险计划，可分享我们的可分红盈余。于本保单有效而受保人在生期间，由第四（4）个保单周年日起，终期红利将会于每个保单周年日公布……（本产品不设复归／归原红利。）"
    },
    "tb_clause": {
      "ref": "保单条款（BBPSAR31-PPTC-260227）第2.2条 终期红利",
      "quote": "终期红利并不是永久附加于本保单。已公布的终期红利的金额由我们根据名义金额厘定，或会在我们其后公布时增加或减少，因此已公布的终期红利的金额并非保证。终期红利会于支付身故赔偿、退保价值、部份退保价值或期满价值时派发。"
    },
    "loan_termination_clause": {
      "ref": "保单条款（BBPSAR31-PPTC-260227）全文检索 — 未见保单贷款专条；终止见第6条／退保价值第2.5条",
      "quote": "您可以根据本公司适时所订明的指引向我们发送通知，于任何时间终止保单并获得保证现金价值的百分之一百（100%）及终期红利（如有）的总和……（条款未见保单贷款、最高贷款限额或债项超过现价即终止之专条。）"
    },
    "loan_excess_risk_clause": {
      "ref": "保单条款 — 不适用友邦式贷款超额红线",
      "quote": "本产品条款未见保单贷款／自动保费贷款及贷款超额强平安排；对比时勿套用「复归现价下调→1个月强平」口径。"
    },
    "loan_cap_rule": "条款未见保单贷款上限；退保／部分退保付款可延迟最多6个月",
    "surrender_delay_right": "退保价值／部分退保付款可自通知日起延迟最多六（6）个月（条款第2.5／2.6条）"
  },
  "investment_strategy": {
    "ref": "产品小册子（BBPSAR31-PBTC-260227）文字层为Illustrator自定义编码，CJK无法pdftotext还原",
    "range": {
      "fixed_income": "待补（小册子编码损坏）",
      "growth_assets": "待补（小册子编码损坏）"
    },
    "long_term_target": {
      "fixed_income": "待补（小册子编码损坏）",
      "growth_assets": "待补（小册子编码损坏）"
    },
    "summary": "目标资产配置待可检索版小册子或人工OCR补录；红利／身故／冷静期以保单条款为准。"
  },
  "features": {
    "currency_conversion": {
      "available": false,
      "detail": "条款仅规定支付货币为保单附表货币或等值港元；未见保单货币转换选项（小册子待补）。"
    },
    "policy_split": {
      "available": true,
      "detail": "第2个保单周年日起可将名义金额按比例拆分为二或多张分拆保单；每保单年度仅可提出一次；须符合最低名义金额行政规则。"
    },
    "value_lock_in": {
      "available": false,
      "detail": "条款未见终期红利锁定／解锁选项。"
    },
    "change_insured": {
      "available": true,
      "detail": "第1个保单周年日起可更改受保人；连续更改须至少相隔1年；不改变名义金额、已缴总保费、保证现价、终期红利及保单年度。"
    },
    "premium_holiday_waiver": {
      "available": false,
      "detail": "条款未见保费假期专条。"
    },
    "incapacity_protection": {
      "available": false,
      "detail": "条款未见独立丧失行为能力选项。"
    },
    "retirement_income": {
      "available": true,
      "detail": "第2周年起可部分退保套现（按名义金额减少比例支付保证现价及终期）；亦可全数退保。"
    },
    "education_award": {
      "available": false,
      "detail": "条款未见学术优异奖。"
    },
    "legacy_continuation": {
      "available": true,
      "detail": "可更改保单持有人／受益人／受保人；身故及意外身故（首5年内，上限每受保人于WeWealth系列合计125,000美元）支付予受益人。"
    }
  },
  "key_risks_and_limits": [
    "终期红利非永久附加、非保证，其后公布可增可减。",
    "条款未见保单贷款；小册子规格与投资比例因编码损坏待补。",
    "冷静期为21历日（条款明示）。"
  ]
}
```
