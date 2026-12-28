---
layout: default
title: "Horizon Summary: 2026-12-28 (ZH)"
date: 2026-12-28
lang: zh
---

{% raw %}
> 从 30 条内容中筛选出 4 条重要资讯。

---

**AI 工具与 Agent**
1. [Antigravity 开放云端部署：所有用户可直接在对话中发布应用到 Google Cloud](#item-ai-agent-tools-1) ⭐️ 7.0/10

**AGI 经济与职业影响**
1. [特朗普拒签《2026 年出口管制现代化法案》但不行使否决权，法案将于 1 月 1 日自动生效](#item-agi-economics-1) ⭐️ 8.0/10
2. [英伟达 AI 芯片占全球 EUV 产能 6–9%，较 2023 年的 1%大幅上升](#item-agi-economics-2) ⭐️ 7.0/10
3. [AI 债务保险成本飙升至纪录高位](#item-agi-economics-3) ⭐️ 7.0/10

---

## AI 工具与 Agent

<a id="item-ai-agent-tools-1"></a>
### [Antigravity 开放云端部署：所有用户可直接在对话中发布应用到 Google Cloud](https://x.com/_mohansolo/status/2136898716070227969) ⭐️ 7.0/10

Google DeepMind 的 Varun Mohan 宣布，所有 Antigravity 用户都可以通过 Google Cloud 远程代理直接部署应用，无需在本地配置云工具。按照来源的描述，用户在对话中描述应用后，系统会自动配置 Cloud Run、Firestore 和 Google 登录，并生成可分享的 HTTPS 链接。符合条件的 Google AI Pro 或 Ultra 个人账号无需绑定信用卡，最多可免费部署 10 个线上应用。

telegram · zaihuapd · 12月27日 03:00

**「影响」** 这次更新把在 Antigravity 里做原型到上线部署之间的流程大幅简化为几乎不用额外操作：加上远程代理和云端自动配置，不用自己处理 IAM、Cloud Run、鉴权这类样板工作。使用 Antigravity 的个人开发者本周就可以直接试；免费额度需要 Google AI Pro/Ultra 个人账号，最多 10 个线上应用，超出部分成本与条件原文未说明。对不用 Antigravity 的读者，比如其他 IDE 或自建编排栈，这次更新不改变现有方案。注意来源未提及地区可用性、Firestore 用量的计费口径，以及功能具体上线时间。

**标签**: `#Antigravity`, `#Google Cloud`, `#agent部署`, `#AI应用开发`, `#Cloud Run`, `#免费额度`

---

## AGI 经济与职业影响

<a id="item-agi-economics-1"></a>
### [特朗普拒签《2026 年出口管制现代化法案》但不行使否决权，法案将于 1 月 1 日自动生效](https://apnews.com/article/trump-china-chips-nvidia-controls-c71d4ef00d5decd2a4ab04734edd265d) ⭐️ 8.0/10

特朗普拒绝签署《2026 年出口管制现代化法案》，称其“没有必要”且损害美中关系，但明确不行使否决权，法案仍将于 2027 年 1 月 1 日自动生效。该法将 AI 芯片性能门槛写入法律，并把管制扩展至芯片流向追踪、远程算力租赁、代工产能与出货比例、盟友设备及维修服务，以及 AI 模型蒸馏等环节。

telegram · zaihuapd · 12月28日 01:01

**「影响」** 1\. 管制被“法律化”，行政松绑空间收窄。法案把 TPP、DRAM 带宽等性能门槛写入联邦法律，并明确禁止英伟达 Blackwell 级别等顶级 AI 芯片对华出口；未来若要放松，须由国会修法，而非商务部单方面调整。这意味着即使白宫公开表示不满，也难通过行政裁量快速改变规则。AP 报道确认，特朗普虽称法案“荒谬”并拒绝签字，但允许其于 1 月 1 日成为法律。

2\. 全链条封堵提高合规成本。法案要求受控芯片配备位置验证等安全机制，要求商务部在 60 天内就境外云端远程访问美制受控 AI 芯片出台许可证规则，并限制代工厂将对美客户产能挪用于对华出口、对华及澳门累计出货量不得超过美国境内交付量的 50%。此前报道显示，中国仍通过走私等渠道获得高端芯片，中国 AI 企业也曾通过海外算力或向 neocloud 租赁先进芯片，说明新规针对的是已出现的规避路径，云算力与第三国转运风险将上升。

3\. 盟友协同与设备长臂管辖或引发摩擦。法案把管制延伸至 ASML 光刻机、东京威力科创设备等瓶颈设备，并将已售设备的维护与技术服务纳入许可；同时要求盟友在 150 天内（最多延长 90 天）对齐管制，否则商务部可扩大域外管辖。欧盟委员会和荷兰政府已对域外管辖条款表示遗憾和反对，跨大西洋执行协调可能成为下一阶段摩擦点。

4\. 政治与产业信号偏强硬。众议院曾以 331 票赞成、0 票反对通过该法案，显示两党在收紧对华芯片管制上高度一致；在此背景下，市场对英伟达等企业短期内获得对华销售松绑的预期被削弱，而合规、追踪、许可申请和国会事前审查将成为企业出口成本的新增变量。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.yahoo.com/news/politics/articles/trump-says-won-t-sign-215410752.html">Trump says he won’t sign chips export control bill but it can become...</a></li>
<li><a href="https://apnews.com/article/trump-china-chips-nvidia-controls-c71d4ef00d5decd2a4ab04734edd265d">Trump won&#x27;t sign chips export control bill but it will... | AP News</a></li>
<li><a href="https://mishtalk.com/economics/house-votes-331-0-to-restrict-chip-exports-will-trump-sign-or-veto/">House Votes 331-0 to Restrict Chip Exports . Will Trump Sign or Veto?</a></li>
<li><a href="https://www.theguardian.com/world/2026/dec/02/how-china-smuggles-in-banned-ai-chips-nvidia-us-export-controls">Smuggling, leasing and stockpiling: how China sneaks in ...</a></li>
<li><a href="https://www.cnbc.com/2026/08/19/china-ai-nvidia-chips-us-export-controls.html">China AI firms tap Nvidia power overseas as U.S ... - CNBC</a></li>
<li><a href="https://www.cnbc.com/2026/11/05/moonshot-ai-nvidia-chips-europe-china.html">China&#x27;s Moonshot AI sought Nvidia chip access in ... - CNBC</a></li>

</ul>
</details>

**标签**: `#AI芯片`, `#出口管制`, `#英伟达`, `#中美关系`, `#半导体政策`, `#AI算力`, `#产业格局`

---

<a id="item-agi-economics-2"></a>
### [英伟达 AI 芯片占全球 EUV 产能 6–9%，较 2023 年的 1%大幅上升](https://epoch.ai/data-insights/nvidia-euv-capacity-share) ⭐️ 7.0/10

Epoch AI 估算，英伟达 AI 芯片目前使用全球 EUV 产能的 6–9%，高于 2023 年的约 1%，凸显 AI 在先进制程半导体供应中的份额正在上升。

hackernews · acossta · 12月27日 13:29 · [社区讨论](https://news.ycombinator.com/item?id=51073598)

**「影响」** 若该估算成立，AI 芯片已从 EUV 产能的边缘用户变为重要边际需求方，这将强化先进制程、EUV 设备与高带宽内存/先进封装环节的战略议价权，并提升相关工艺整合、设备维护和供应链岗位的职业价值。外部背景是，ASML 被视为 EUV 光刻机的垄断供应商，并因 AI 需求上调 2026 年营收预测、扩大产能（tool-2-1、tool-2-3）。但判断仍需保留：现有信息只有结论性数字，没有方法论、误差范围或统计口径；评论中“50%的 EUV 产能用于 HBM”等说法未经证实，只能视为社区观点。若 EUV 产能扩张快于 AI 需求，或英伟达份额上升主要反映先进逻辑与 HBM 的共同扩张，则“AI 挤占前沿产能”的叙事会被削弱；评论对单一供应商集中度和消费者难以获得先进内存的担忧，也属于待验证的风险讨论。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.investorstack.in/primers/semiconductors">Semiconductors | Primers | InvestorStack</a></li>
<li><a href="https://www.linkedin.com/posts/eastern-herald_asml-raises-2026-forecast-a-second-time-as-activity-7483109580168744960-qNXO">ASML Raises 2026 Forecast to €43-45 Billion | The Eastern... | LinkedIn</a></li>

</ul>
</details>

**标签**: `#AI hardware`, `#EUV`, `#Nvidia`, `#semiconductor supply chain`, `#industry economics`, `#data insight`

---

<a id="item-agi-economics-3"></a>
### [AI 债务保险成本飙升至纪录高位](https://www.ft.com/content/919bc3ef-13a5-41d0-8871-afe4666240de) ⭐️ 7.0/10

FT 报道称，与 AI 相关债务挂钩的信用违约保险成本已升至纪录高位，构成市场对 AI 基础设施融资风险重新定价的硬定价信号；评论区有人提到 CoreWeave 约 1400 个基点，并与金融危机期间银行 CDS 约 400 个基点作对比，但文章正文未随条目提供，相关细节尚无法独立核实。

hackernews · cs702 · 12月27日 19:28 · [社区讨论](https://news.ycombinator.com/item?id=51077249)

**「影响」** 这一信号意味着信用市场开始把 AI 资本开支的融资风险从“增长故事”中单独拎出来定价。FT 图表显示，超大规模云厂商的 CDS 保护成本持续攀升；CoreWeave 的五年期 CDS 在 11 月底一度超过 1400 个基点，随后仅小幅回落（tool-1-1），另有报道称其 11 月 25 日报 1314 个基点、个别读数高至 1447 个基点，隐含违约概率约 68%（tool-1-2）。随后该利差回落至 1285 个基点、但仍处高位，同时 Oracle 的 CDS 小幅走阔至 379 个基点（tool-1-3）。若这些读数成立，影响在于：高杠杆的新兴云厂商债务正被市场按“困境资产”定价，而超大规模厂商和 Oracle 的融资风险虽被上调，却仍更接近投资级区间；AI 基础设施融资未来将更依赖股权、内部现金流或更昂贵的债务，且信用市场对资本开支的容忍度会成为 AI 扩张速度的实际约束。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.ft.com/content/919bc3ef-13a5-41d0-8871-afe4666240de?syn-25a6b1a6=1">AI debt insurance cost surges to record level</a></li>
<li><a href="https://cryptobriefing.com/coreweave-cds-tops-1400-bps-ai-spending/">CoreWeave &#x27;s five-year CDS breaks above 1,400 bps on AI spending...</a></li>
<li><a href="https://www.moneycontrol.com/news/business/markets/coreweave-cds-spread-eases-to-1-285-bps-but-remains-elevated-oracle-debt-protection-costs-rise-14106048.html">CoreWeave CDS spread eases to 1,285 bps but remains elevated...</a></li>

</ul>
</details>

**标签**: `#AI capex`, `#credit markets`, `#CDS`, `#datacenter financing`, `#CoreWeave`, `#risk repricing`, `#FT`

---
{% endraw %}
