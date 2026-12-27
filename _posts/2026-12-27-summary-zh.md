---
layout: default
title: "Horizon Summary: 2026-12-27 (ZH)"
date: 2026-12-27
lang: zh
---

{% raw %}
> 从 26 条内容中筛选出 2 条重要资讯。

---

**AI 工具与 Agent**
1. [蚂蚁百灵开源 Ling-3.3-flash：1M 上下文，AA 智能指数 41 居开源第二](#item-ai-agent-tools-1) ⭐️ 7.0/10

**AGI 经济与职业影响**
1. [中国前 11 个月芯片设备进口额达 315 亿美元创纪录：采购转向刻蚀与沉积设备](#item-agi-economics-1) ⭐️ 7.0/10

---

## AI 工具与 Agent

<a id="item-ai-agent-tools-1"></a>
### [蚂蚁百灵开源 Ling-3.3-flash：1M 上下文，AA 智能指数 41 居开源第二](https://www.bjnews.com.cn/detail/1798260168129048.html) ⭐️ 7.0/10

蚂蚁百灵发布并开源 Ling-3.3-flash，支持 1M Token 上下文；每百万 Token 输入 2.2 元、输出 8.8 元，缓存命中 0.22 元。AA 智能指数由上一代 30 升至 41，在全球开源模型中排第二、开源 Flash 模型中居首。

telegram · zaihuapd · 12月26日 07:55

**「实际影响」** 对需要长上下文的应用和 agent，1M 上下文可直接覆盖长文档、仓库级代码等场景；若走自部署，MIT 许可降低了使用门槛。成本上输出单价是输入的 4 倍，且 AA 评测中每任务生成约 19.5 万输出 token，高于同类中位 13.4 万，agent 多轮循环需限制输出长度以免放大费用。注意：来源给出 token 定价，但 AA 单模型页标注暂无公开 API，接入渠道和自部署硬件要求需另行确认。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://artificialanalysis.ai/models/ling-3-3-flash">Ling 3.3 Flash: Intelligence, Performance &amp; Price Analysis</a></li>
<li><a href="https://aiho.net/news/2026/ling-3-3-flash-open-weights.html">Ling-3.3-flash 开放权重：MIT 许可与 AA 41 分 — AI 之家</a></li>

</ul>
</details>

**标签**: `#开源模型`, `#LLM发布`, `#Ant-Ling`, `#1M上下文`, `#价格`, `#AA智能指数`, `#模型选型`

---

## AGI 经济与职业影响

<a id="item-agi-economics-1"></a>
### [中国前 11 个月芯片设备进口额达 315 亿美元创纪录：采购转向刻蚀与沉积设备](https://www.tomshardware.com/tech-industry/semiconductors/chinas-chipmaking-equipment-imports-hit-a-record-usd31-5-billion-us-suppliers-pivot-to-southeast-asia-as-tight-asml-supply-limits-lithography-buys) ⭐️ 7.0/10

据 SemiAnalysis 数据并经 Tom's Hardware 报道，中国 2026 年前 11 个月半导体生产设备进口额达到创纪录的 315 亿美元；尽管市场此前预期中国芯片厂商会在 MATCH 法案于 2026 年底生效前加速采购光刻设备，实际采购却转向刻蚀与沉积设备，光刻系统购买放缓，同时新加坡和马来西亚随着美国供应商扩大东南亚生产，已成为中国晶圆厂设备的重要来源地。

telegram · zaihuapd · 12月26日 12:13

**「影响」** 这组数据强化了一个判断：外部管制压力正在重塑中国设备采购的结构，而不是简单地推高光刻采购——刻蚀、沉积等环节的设备需求与本地化替代可能获得更多资源，光刻环节则受制于 ASML 供应。供应链与设备工程类岗位的增量也可能随之从光刻相关环节转向刻蚀、沉积以及东南亚的制造与转口节点。外部报道对 MATCH 法案的进展给出了不完全一致的描述：有报道称其于 2026 年 4 月颁布并扩展到成熟制程设备（tool-1-1），另有报道称美国国会领导层在 2026 年 12 月 15 日将 MATCH 法案纳入国防授权立法，并称约 85 亿美元的 ASML 对华年收入面临直接风险（tool-1-2），还有报道将其状态描述为 4 月法案到 12 月 NDAA 文本之间的演变（tool-1-3）。因此，政策生效时点及其对设备流向的实际约束仍存在不确定性。另需注意，本条目为二手转述摘要，缺少方法论与细分数据，上述结构性判断应视为初步信号而非定论。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://informedclearly.com/en/trade-war/58105/match-act-semiconductor-export-controls-2026">MATCH Act 2026: Semiconductor Export Controls Reach Critical ...</a></li>
<li><a href="https://eastasiabrief.com/trade-policy/us-match-act-targets-8-5b-allied-chip-tool-2365">US MATCH Act targets $8.5B in allied chip tool sales to China</a></li>
<li><a href="https://timewell.jp/en/columns/match-act-us-china-semiconductor-export-japan-impact-2026">What Is the MATCH Act? Bill Status, the Allied Deadline, and ...</a></li>

</ul>
</details>

**标签**: `#半导体设备`, `#芯片供应链`, `#出口管制`, `#MATCH法案`, `#东南亚制造`, `#SemiAnalysis`

---
{% endraw %}
