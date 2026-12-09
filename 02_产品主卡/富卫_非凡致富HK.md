---
type: product
product_id: FWD_FZ
carrier: 富卫
carrier_code: FWD
product_name: 非凡致富(HK)保险计划
policy_doc_code: LBC IUL V052025H
brochure_code: PMH237AC2609
rb_cv_guaranteed: false
currency_count: 1
cooling_off_days: 21
tags: [港险, 富卫, 指数型万用寿险, IUL]
---

# 富卫《非凡致富(HK)保险计划》（FWD_FZ）

- **所属保司**：[[富卫_FWD]]
- **官方来源**：[[富卫_保单条款_LBC_IUL]] ｜ [[富卫_产品小册子_PMH237AC2609]]
- **产品性质**：指数型万用寿险（非传统分红储蓄）｜[[21日冷静期与退保折损]]
- **风险披露**：[[6.5%监管演示上限]]｜[[悲观假设不跨家排名红线]]（演示口径适用时）

## 一、核心法定条款摘录
- **无归原／终期红利**：产品类别为指数型万用寿险（小册子计划一览表）。
- **借款终止（条款约第39页）**：> “當保單貸款結餘相等於或超逾 (i) 現金價值及 (ii) 累積保證現金價值之較高者及我們在寬限期屆滿時仍未收到違約款項；”

## 二、指数／派息机制（小册子）
- 指数选项：S&P 500 Engle；保证下限率 0%；最低参与率 50%。

---

## 机器可读知识库记录（`compile_vault_to_kb.py` 自动编译源）
```json kb-record
{
  "product_id": "FWD_FZ",
  "aliases": [
    "FZ",
    "FWD_FZ",
    "非凡致富HK",
    "非凡致富(HK)",
    "非凡致富(HK)保险计划"
  ],
  "carrier": "富卫",
  "carrier_full": "富衛人壽保險（百慕達）有限公司",
  "product_name": "非凡致富(HK)保险计划",
  "sources": {
    "policy_doc": {
      "doc_code": "LBC IUL V052025H",
      "title": "非凡致富(HK)保险计划 保单条款（中文译本43页；以英文版本为准）",
      "pages": 43
    },
    "brochure": {
      "doc_code": "PMH237AC2609",
      "title": "非凡致富(HK)保险计划 产品小册子（21页）",
      "pages": 21
    }
  },
  "basic_specs": {
    "pay_terms": [
      "一次性",
      "5年",
      "10年"
    ],
    "min_annual_premium": {
      "灵活保费": "最低投保额 500,000美元；所有保费缴付受制于公司不时厘定的最低及最高保费金额（小册子计划一览表）"
    },
    "issue_age": {
      "灵活保费": "1（15日）–75岁（下次生日年龄）"
    },
    "currencies": [
      "USD"
    ],
    "currency_count": 1,
    "cooling_off_days": 21
  },
  "dividend_and_clauses": {
    "structure_type": "指数型万用寿险（非传统分红三段式）：户口价值／累积保证户口价值 + 指数户口派息（挂钩指数表现）；不设归原／复归／终期红利",
    "rb_cv_guaranteed": false,
    "loan_termination_includes_rb": false,
    "rb_clause": {
      "ref": "产品小册子（PMH237AC2609）计划一览表「产品类别」；保单条款全文",
      "quote": "本计划不设每年派发之归原／复归红利或终期红利。产品类别为「指数型万用寿险」。回报主要来自指数户口（挂钩 S&P 500 Engle 8% VT TCA Index (USD) ER 等）之派息及保证相关户口机制（详见条款／小册子）。"
    },
    "tb_clause": {
      "ref": "产品小册子计划一览表指数户口；保单条款指数相关章节",
      "quote": "指数户口基于相关指数表现而派发利息；保证下限率 0%；现时参与率 100%、最低参与率 50%（小册子）。小册子另述指数户口保证派息率每年 2.30% 等机制（以条款英文版为准）。"
    },
    "loan_termination_clause": {
      "ref": "保单条款（LBC IUL V052025H）印刷页约第39页 第12条 保单终止条款第6项；及第3.2条宽限期",
      "quote": "根據第 3.2 條款，當保單貸款結餘相等於或超逾 (i) 現金價值及 (ii) 累積保證現金價值之較高者及我們在寬限期屆滿時仍未收到違約款項；"
    },
    "loan_excess_risk_clause": {
      "ref": "保单条款印刷页约第15、39页",
      "quote": "贷款余额超逾现金价值与累积保证现金价值之较高者后进入宽限期；宽限期届满仍未收到违约款项则失效／终止。非「通知后31天强平」之安达模式。"
    },
    "loan_cap_rule": "见条款保单贷款章节；利息按日累积并入本金（条款约第36页）",
    "surrender_delay_right": "宽限期期间保单维持生效；见条款第3.2条"
  },
  "investment_strategy": {
    "ref": "产品小册子（PMH237AC2609）指数户口／特点页；非传统债券／增长资产百分比表",
    "range": {
      "fixed_income": "不适用（IUL）",
      "growth_assets": "不适用（IUL）"
    },
    "long_term_target": {
      "fixed_income": "不适用（IUL）",
      "growth_assets": "不适用（IUL）"
    },
    "summary": "指数型万用寿险：指数户口派息与 S&P 500 Engle 8% VT TCA Index (USD) ER 表现挂钩；保证下限率 0%；另有保证相关户口／派息机制（小册子述每年 2.30% 等，以条款为准）。无传统分红目标资产百分比表。"
  },
  "features": {
    "currency_conversion": {
      "available": false,
      "detail": "保单货币为美元。"
    },
    "policy_split": {
      "available": false,
      "detail": "未见与盈聚同类之保单分拆专条明示。"
    },
    "value_lock_in": {
      "available": false,
      "detail": "无终期红利锁定；指数户口设分段锁定日期等机制（条款保单资料页／指数章节）。"
    },
    "change_insured": {
      "available": true,
      "detail": "条款含更改被保人相关安排（详见条款）。"
    },
    "premium_holiday_waiver": {
      "available": false,
      "detail": "灵活保费结构；未见传统保费假期专条。"
    },
    "incapacity_protection": {
      "available": true,
      "detail": "失去行为能力权益（终止条款列明）。"
    },
    "retirement_income": {
      "available": true,
      "detail": "可透过户口价值／贷款／提取安排取用（见条款）。"
    },
    "education_award": {
      "available": false,
      "detail": "未见学术优异奖。"
    },
    "legacy_continuation": {
      "available": true,
      "detail": "身故权益／预支身故权益等（条款）。"
    }
  },
  "key_risks_and_limits": [
    "中文译本仅供参考，概以英文版本为准（条款页首声明）。",
    "指数过往表现不代表将来；投资者不能直接投资于指数（条款指数声明）。",
    "最低投保额 500,000 美元；灵活保费。",
    "贷款超额后须在宽限期内缴付违约款项，否则终止（条款第12条）。"
  ]
}
```
