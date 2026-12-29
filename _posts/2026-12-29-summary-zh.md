---
layout: default
title: "Horizon Summary: 2026-12-29 (ZH)"
date: 2026-12-29
lang: zh
---

{% raw %}
> 从 34 条内容中筛选出 5 条重要资讯。

---

**AI 工具与 Agent**
1. [中国发现针对 AI 开发环境的木马病毒：窃取登录凭据并盗用算力](#item-ai-agent-tools-1) ⭐️ 7.0/10
2. [OpenAI 称可在 iPhone 上直接构建并预览 iOS 应用](#item-ai-agent-tools-2) ⭐️ 7.0/10

**AGI 经济与职业影响**
1. [中国首部人工智能法草案提请人大初次审议](#item-agi-economics-1) ⭐️ 7.0/10
2. [国办印发全民科学素质行动规划实施方案：2030 年公民科学素质比例达 22%，中小学加强 AI 教育](#item-agi-economics-2) ⭐️ 7.0/10
3. [美国国防部将长鑫存储移出 1260H“中国军事企业”名单](#item-agi-economics-3) ⭐️ 7.0/10

---

## AI 工具与 Agent

<a id="item-ai-agent-tools-1"></a>
### [中国发现针对 AI 开发环境的木马病毒：窃取登录凭据并盗用算力](https://www.chinanews.com.cn/gn/2026/12-28/10755870.shtml) ⭐️ 7.0/10

中国国家计算机病毒应急处理中心（CVERC）等机构通报，境内发现针对 Windows 平台 AI 开发环境的木马病毒。该病毒伪装成 Windows 系统服务长期驻留后台，通过延时休眠、反调试等方式规避检测，运行 7 款挖矿程序挖掘 30 余个币种，盗用本机 CPU 与 GPU 算力；同时窃取 Claude Code、Cursor IDE 等 AI 编程助手，Telegram、Discord 等即时通信软件以及 18 款浏览器中保存的登录凭据。

telegram · zaihuapd · 12月28日 06:00

**「对开发者的影响」** 受影响范围明确限定在 Windows 上的 AI 开发环境：在 Windows 上使用 Claude Code、Cursor IDE 等工具的开发者，需要按通报排查异常的系统服务与算力占用，并考虑轮换上述工具、Telegram、Discord 及浏览器中保存过的登录凭据。观察者网转载的预警同样提到，该木马利用 CPU/GPU 算力挖矿并图谋窃取用户凭据；论坛转述则称它还会窃取 Agent 的配置、登录凭据与已购 Token，但这部分是社区说法，尚未见技术细节佐证（tool-1-1、tool-1-2、tool-1-3）。通报未给出样本哈希、检测工具或受影响版本，也没有新工具发布，因此梳理现有环境、检查可疑服务是当前更现实的一步。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.guancha.cn/ZhengZhi/2026_12_28_914254.shtml">我 国 境 内 发 现针对 AI 开 发 环 境 的 木 马 病 毒</a></li>
<li><a href="https://t.me/AI_News_CN/48268">ChatGPT / AI 新闻聚合 – Telegram</a></li>
<li><a href="https://www.nodeloc.com/t/124679">[快讯] 我 国 境 内 发 现针对人工智能 开 发 环 境 的 木 马 病 毒 - NodeLoc</a></li>

</ul>
</details>

**标签**: `#security`, `#malware`, `#Claude Code`, `#Cursor`, `#credentials`, `#Windows`, `#AI dev environment`, `#crypto mining`

---

<a id="item-ai-agent-tools-2"></a>
### [OpenAI 称可在 iPhone 上直接构建并预览 iOS 应用](https://x.com/OpenAIDevs/status/2137619257206976604) ⭐️ 7.0/10

OpenAI Developers 于 12 月 28 日宣布，用户现可在 iPhone 上通过 Codex Cloud 构建并预览 iOS 应用，无需配置 Xcode：在桌面端或移动端描述想做的 iOS 应用，即可在对话旁看到实时预览并随时迭代。演示中，输入「给 iOS 游戏加上后空翻」后，模型修改了 Tricks.swift 并新增了可点按的 Flip 按钮。

telegram · zaihuapd · 12月29日 02:35

**「影响」** previews 支持 iPhone 和 iPad 应用开发，且据开拓者 OpenAI Developers 推文，在 ChatGPT Plus、Pro 或 Business 计划下选择 Codex 的 cloud environment 即可开始；多家媒体报道同样强调「无需 Xcode 配置」和第九号 Mac 的 iPhone 端直接预览。对个人开发者和 agent 编码工作流而言，这不再是只能在电脑端跑代码，而是在手机上描述需求、看预览、迭代 UI 的闭环。具体定价、可用地区与模型版本目前仅有计划资格这一条线索，细节仍需以官方文档为准。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://9to5mac.com/2026/12/28/codex-cloud-iphone-ipad-app-previews/">Codex Cloud lets you preview iPhone apps without a Mac</a></li>
<li><a href="https://teapawt.org/OpenAIDevs/status/2137619257206976604">OpenAI Developers (@OpenAIDevs): &quot;You can now build ...&quot; | teapawt</a></li>

</ul>
</details>

**标签**: `#OpenAI`, `#Codex Cloud`, `#iOS`, `#AI 编码`, `#agent`, `#移动端开发`, `#实时预览`

---

## AGI 经济与职业影响

<a id="item-agi-economics-1"></a>
### [中国首部人工智能法草案提请人大初次审议](https://www.news.cn/politics/20261228/cecb266678354c819fd48d442d3c0a62/c.html) ⭐️ 7.0/10

《中华人民共和国人工智能法（草案）》12 月 28 日提请十四届全国人大常委会第二十六次会议初次审议，草案共 6 章 81 条，涉及人工智能发展、治理和国际合作，并为各行业应用预留制度空间。草案明确统筹发展和安全，要求建立人工智能协调机制、覆盖全生命周期的安全风险防治体系、分级分类治理机制和动态适应监管体系，并对不履行安全义务、导致安全风险或严重后果等行为规定法律责任。目前仅公布框架性表述，具体义务、罚则、生效时间等条款细节尚未公开。

telegram · zaihuapd · 12月28日 08:18

**「影响研判」** 报道将这部草案定位为中国人工智能领域“基础性、综合性立法”，立足发展形势、国内治理需求和全球治理能力建设，并强调自主创新、应用牵引、生态协同、开放共赢（tool-1-2）。这意味着监管重心正从分散的部门规则转向统一的顶层法律框架；后续配套规章、分级分类目录和全生命周期义务的细化，将成为企业合规体系搭建与岗位需求的主要来源。

但本轮仅为初次审议，条文尚未公开，分级分类的具体门槛、企业的申报与评估义务、罚则力度和生效时间均未知；因此，对合规成本、对不同规模企业（尤其中小企业）的差异化影响，以及行业竞争格局的判断，都需等待草案全文和后续审议版本。建议关注三类可观察指标：正式文本中义务与责任的颗粒度、是否设置过渡期与豁免条款、是否明确与既有部门规章的衔接。

**标签**: `#中国`, `#AI立法`, `#政策监管`, `#分级分类治理`, `#合规`, `#初次审议`

---

<a id="item-agi-economics-2"></a>
### [国办印发全民科学素质行动规划实施方案：2030 年公民科学素质比例达 22%，中小学加强 AI 教育](https://www.gov.cn/zhengce/content/202612/content_7089830.htm) ⭐️ 7.0/10

12 月 28 日国务院办公厅印发《全民科学素质行动规划纲要实施方案》，提出到 2030 年公民具备科学素质的比例达到 22%，并部署加强中小学人工智能教育、开好信息科技课程，高等教育阶段开设人工智能等前沿科技通识课程。

telegram · zaihuapd · 12月28日 11:23

**「影响判断」** 该方案是国务院办公厅层面的中长期政策目标，而非已落地的培养成果。其将 AI 教育从基础教育延伸至高等教育通识课程，强化了中国 AI 人才供给与全民数字素养将在中长期改善的预期；但方案细节尚未涉及投入规模、师资供给、课程考核与就业结构影响，因此对短期 AI 岗位供需和 AGI 时间线判断的支撑有限。外部报道亦确认该方案于 12 月 28 日发布、2030 年 22%的目标及“十五五”时期新目标定位，可作为事实核验，但仍不等于执行效果验证。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.zhitongcaijing.com/content/detail/1543372.html">国 务 院 办 公 厅 印发《 全 民 科 学 素 质 行 动 规 划 纲 要 实 施 方 案 》</a></li>
<li><a href="https://guba.eastmoney.com/news,600028,1815818941.html">新华财经早报：12月29日_ 中 国 石化(600028)股吧_东 方 财富网股吧</a></li>

</ul>
</details>

**标签**: `#中国政策`, `#AI教育`, `#科学素质`, `#人才培养`, `#国务院办公厅`, `#中长期目标`

---

<a id="item-agi-economics-3"></a>
### [美国国防部将长鑫存储移出 1260H“中国军事企业”名单](https://public-inspection.federalregister.gov/2026-26493.pdf) ⭐️ 7.0/10

美国国防部依据哥伦比亚特区联邦巡回上诉法院 8 月 18 日禾赛科技诉国防部案的判决，将长鑫存储（CXMT）从 1260H“中国军事企业”名单中移除；通知将于 12 月 29 日刊登《联邦公报》，且不妨碍国防部以其他或补充理由将其重新列入。

telegram · zaihuapd · 12月29日 01:50

**「影响」** 这是禾赛科技案判决影响外溢的又一例证，而非个案豁免。公开资料显示，长鑫存储是 8 月 18 日判决以来第三家被移出 1260H 名单的企业；此前 12 月 16 日，诺禾致源被移出时也援引了同一司法裁决。对职业与行业格局的含义在于：1260H 名单的列入程序正受到司法审查约束，合规与供应链团队需要把“名单可因判决被移除、也可因其他理由被重新列入”纳入风险评估，而不能把此次移出视为彻底解除风险；同时也强化了企业对美国国防部名单程序提起司法挑战的可行性判断。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://news.qq.com/rain/a/20261228A0J6HN00">长鑫存储或将被美国移出1260H名单_腾讯新闻</a></li>
<li><a href="https://globaloceanlaw.com/cxmt-1260h-delisting-hesai-due-process-2026/">长鑫存储被移出 1260H 中国军工企业清单：判决以来第三家，但打赢官司...</a></li>
<li><a href="https://www.toutiao.com/article/7724374298198180388/">美国国防部将「长鑫存储」移出1260H清单 - 今日头条</a></li>

</ul>
</details>

**标签**: `#美国国防部`, `#长鑫存储`, `#1260H名单`, `#出口管制`, `#中美科技`, `#半导体`, `#内存`

---
{% endraw %}
