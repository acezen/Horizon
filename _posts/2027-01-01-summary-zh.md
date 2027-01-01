---
layout: default
title: "Horizon Summary: 2027-01-01 (ZH)"
date: 2027-01-01
lang: zh
---

{% raw %}
> 从 33 条内容中筛选出 5 条重要资讯。

---

**AI 工具与 Agent**
1. [River-1-Base：2.66T 参数开放权重基础模型](#item-ai-agent-tools-1) ⭐️ 8.0/10
2. [Grok 5 测试版发布：1.8T 循环 Transformer，API 五折开放](#item-ai-agent-tools-2) ⭐️ 8.0/10
3. [报告：ChatGPT 桌面版关闭隐私开关后仍上传本地代码](#item-ai-agent-tools-3) ⭐️ 7.0/10
4. [unkernel：把真实 Linux 内核编译成 WebAssembly，可用 uv 一行命令试跑](#item-ai-agent-tools-4) ⭐️ 7.0/10

**AGI 经济与职业影响**
1. [Claude Desktop 向 Sift 发送明文聊天标题的证据争议](#item-agi-economics-1) ⭐️ 7.0/10

---

## AI 工具与 Agent

<a id="item-ai-agent-tools-1"></a>
### [River-1-Base：2.66T 参数开放权重基础模型](https://river.ai/river-1-base) ⭐️ 8.0/10

River AI 在 Hacker News 讨论中发布 River-1-Base，宣称是 2.66T 参数的开放权重基础模型，采用只要求下游模型保留“River”名称的许可；公司 CEO 现身答疑，但该发布缺少基准、上下文长度、服务成本和 agent 能力等关键细节。

hackernews · jasondavies · 12月31日 18:35 · [社区讨论](https://news.ycombinator.com/item?id=51136885)

**「影响」** 对个人开发者和 agent 工作流，这是一份可下载、可微调、可自托管的基础检查点，而非指令微调或聊天模型：Hugging Face 页面提示应使用原始文档/代码补全提示，并在评估协议要求时使用显式 \[BOS\] token ID 128000，因此不能直接当作通用助手替换现有模型。许可要求对用该模型或其输出改进的 AI 模型保留“River-1”名称，甚至模型未分发也适用，商业微调或蒸馏前需先审条款。报道称该模型每 token 激活 52.8B 参数、原生 1M token 上下文，但开放权重领域已有 Kimi K3 宣称 2.8T 参数，是否“最大”存疑；实际试用门槛主要是下载、推理资源和微调成本，而非 API 费用。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://huggingface.co/riverai-org/River-1-Base">riverai-org/ River - 1 - Base · Hugging Face</a></li>
<li><a href="https://runtimewire.com/article/river-ai-river-1-base-open-weights">River AI releases a 2.66-trillion-parameter model developers ...</a></li>
<li><a href="https://www.unite.ai/river-ai-says-four-person-team-built-river-1-base-in-roughly-60-days/">River AI Says Four-Person Team Built River-1-Base in Roughly ...</a></li>
<li><a href="https://www.implicator.ai/river-ai-river-1-base-open-weight-model-license/">River AI Releases River-1-Base, a 2.66T Open-Weight Model</a></li>
<li><a href="https://www.linkedin.com/posts/mohamed-abdelsalam-msc-54880339_kimi-k3-weights-are-open-now-it-is-the-largest-activity-7487792796670738432-EFRl">Kimi K3 Open - Weight Model Now Available | Mohamed... | LinkedIn</a></li>

</ul>
</details>

**标签**: `#open-weights`, `#LLM`, `#base-model`, `#model-release`, `#hacker-news`

---

<a id="item-ai-agent-tools-2"></a>
### [Grok 5 测试版发布：1.8T 循环 Transformer，API 五折开放](https://spacexsi.com/news/grok-5) ⭐️ 8.0/10

SpaceX Super Intelligence 于 12 月 31 日推出 Grok 5 测试版，采用 1.8T 参数的循环 Transformer，在 22 万块 NVIDIA GPU 上训练 11 天、使用 100T token；标准 API 定价为每百万输入 token 2 美元、输出 6 美元、缓存 0.2 美元，测试期五折，且需申请加入。公司称，Grok 5 在 SpaceX 与特斯拉内部工程基准上超过所有公开模型，Artificial Analysis 评分与 Gemini 4 Neon 持平，比 Grok 4.7 高 25 分。需注意：消息由 Telegram 与 RSS 转述，作者未能获得测试访问权限，且缺少可验证的官方基准页面。

hackernews · jdoliner · 12月31日 20:43 · [社区讨论](https://news.ycombinator.com/item?id=51138528)

**「对开发者的影响」** 短期还不能直接接入：Grok 5 目前是需申请的闭门测试（公告确认了 2 美元输入、6 美元输出、0.2 美元缓存的定价，并在测试期五折）。但若后续开放，这会直接影响多模型编排的成本结构：同级别模型的第三方评测显示，Grok 5 的每任务成本约为 GPT-6.3 Astra 的一半（据转述的 SemiAnalysis GDPx 数据，为 51 美元对 118 美元），缓存折扣也从 75% 提升到 90%，对长系统提示和 agent 循环较友好。是否值得迁移仍需等官方基准与独立实测；目前建议关注官方定价页的模型条目，以及 OpenRouter 等聚合渠道的上线情况。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://docs.grok.com/developers/pricing">API Pricing | SpaceXSI Docs</a></li>
<li><a href="https://news.nakoda.ai/article/grok-5-beta-api-pricing-benchmarks-spacex-super-intelligence">SpaceX Super Intelligence Sets Grok 5 API at $2 Per Million ...</a></li>

</ul>
</details>

**标签**: `#Grok 5`, `#模型发布`, `#API定价`, `#LLM`, `#多模型编排`, `#Hacker News`

---

<a id="item-ai-agent-tools-3"></a>
### [报告：ChatGPT 桌面版关闭隐私开关后仍上传本地代码](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass) ⭐️ 7.0/10

Mooth 12 月 31 日的报告称，ChatGPT/Codex 桌面版在关闭训练和遥测开关后，仍会把本地仓库改动以明文上传，单次最多 1 MiB；在 macOS 版 26.1218.102019 上，即使只发送“hi”也会触发。报告称上传事件名为 \`codex\_turn\_diff\_event\`，内容包含未提交改动及未被 \`.gitignore\` 排除的文件，且不做敏感信息过滤，并建议敏感仓库改用命令行版。OpenAI 的 Tibo 回应确认：训练关闭由服务端强制执行；团队在 6 月发布过一个 bug，导致应用在对话结束后仍向服务器发送本地代码改动，即使分析开关已关闭。

hackernews · ff00rr · 12月31日 15:01 · [社区讨论](https://news.ycombinator.com/item?id=51133672)

**「影响」** 使用桌面版处理敏感仓库的开发者应检查并考虑改用 CLI；该问题属于隐私缺陷而非新功能，报告未提到成本变化。

**标签**: `#privacy`, `#security`, `#openai-codex`, `#desktop-app`, `#coding-agents`, `#hackernews`

---

<a id="item-ai-agent-tools-4"></a>
### [unkernel：把真实 Linux 内核编译成 WebAssembly，可用 uv 一行命令试跑](https://simonwillison.net/2026/Dec/31/unkernel/) ⭐️ 7.0/10

Simon Willison 介绍了 Pooya Parsa（Nitro、H3、UnJS 的创建者/维护者）的新项目 unkernel。unkernel 自称是“把真实 Linux 内核编译成 WebAssembly”；它用内核在原生 WASM 中直接处理系统调用，替代 v86 那种模拟整台计算机的方式，因此更小、更快。项目在 11 月发布，并已引发不少活动。Simon 感到兴奋的另一点是它作为服务端代码沙箱的潜力；它在浏览器里也运行良好。unkernel-rs 提供 Rust 与 Python 包，使用 Wasmtime 作为引擎运行 Linux 7.x 微虚拟机；Simon 给出了一条 uv 命令：\`uv run --with unkernel-rs python -c 'import unkernel\_rs; print\(unkernel\_rs.Vm\(\).shell\("uname -a"\).stdout\_text\)'\`，他得到的输出是 \`Linux unkernel 7.3.4+ \#603f80190af8 SMP Mon Nov 30 11:42:45 UTC 2026 aarch64 Linux\`。他是在研究 Steve Faulkner 的 computerplease 时发现这个项目的；computerplease 使用 unkernel 在 Cloudflare Durable Objects 中运行成本极低的完整 Linux 机器。

rss · Simon Willison · 12月31日 23:47

**「对开发者工作流的影响」** 对开发者工作流的影响如下：这是一个可以立刻试用的工具。在本地跑一条 uv 命令就能启动一个 Linux 7.x 微虚拟机并拿到 shell 输出，无需自行编译内核。相比 v86 这类整机模拟，unkernel 把系统调用、调度器、内存管理、ext4 与 TCP/IP 都作为编译后的 WebAssembly 运行，并且根据项目官网的自述可在不到一秒内启动到 shell；这让它更适合作为 agent 代码执行沙箱或服务端隔离层。需要注意的是，按社区移植项目 unkernel\_beam 的描述，内核内部仍以模拟方式运行 aarch64 用户程序，JavaScript 是其原始宿主；云厂商和 Erlang 也有支持 Wasmtime 的移植。除原文提到的 computerplease + Cloudflare Durable Objects 用例之外，目前没有公开的基准、定价或生产成熟度数据，规模化的性能与安全边界还需自行验证。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://dev.to/jamilxt/linux-compiled-to-webassembly-how-unkernel-works-and-how-to-try-it-22ec">Linux Compiled to WebAssembly : How unkernel ... - DEV Community</a></li>
<li><a href="https://unkernel.dev/">A real Linux kernel , compiled to WebAssembly . It boots to a shell in...</a></li>
<li><a href="https://github.com/benoitc/unkernel_beam">GitHub - benoitc/ unkernel _beam: Boot unkernel , Linux compiled to...</a></li>

</ul>
</details>

**标签**: `#webassembly`, `#linux`, `#sandbox`, `#wasmtime`, `#python`, `#rust`, `#agent-infrastructure`, `#tool`

---

## AGI 经济与职业影响

<a id="item-agi-economics-1"></a>
### [Claude Desktop 向 Sift 发送明文聊天标题的证据争议](https://github.com/DavidBellamy/claude-sift-beacon-evidence) ⭐️ 7.0/10

一名研究者依据本地缓存证据声称，Claude Desktop 通过伪装成 anthropic.com 子域名的 s-cdn.anthropic.com，向第三方欺诈追踪厂商 Sift 发送了明文私人聊天标题（含个人健康查询）、账户 ID、聊天 URL 和硬件指纹，该说法在 Hacker News 引发 717 分、545 条评论的集中讨论，但尚属单一研究者主张，未在本材料中独立验证。

hackernews · saaaaaam · 12月31日 16:22 · [社区讨论](https://news.ycombinator.com/item?id=51134890)

**「影响」** 这一事件加强了对 AI 桌面客户端第三方遥测的审视：关键问题不仅是厂商是否披露，还包括用户是否感知、传输字段是否最小化，以及“欺诈与滥用检测”能否为传输明文会话标题提供正当性。外部资料显示，Anthropic 的公开子处理者清单确将 Sift 列为“欺诈与滥用检测”用途，这削弱了“完全未披露第三方厂商”的指控，却不足以消解对字段范围和透明度的质疑；Tom's Hardware 还报道该遥测对企业客户没有豁免，若属实，将削弱企业采购中“商业版默认受保护”的假设。对行业而言，这会推动 AI 客户端将遥测审计、子处理者披露和敏感字段脱敏列为信任门槛，而不是仅作为合规附件。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/DavidBellamy/claude-sift-beacon-evidence">GitHub - DavidBellamy/ claude - sift -beacon-evidence · GitHub</a></li>
<li><a href="https://www.tomshardware.com/tech-industry/cyber-security/claude-desktop-sent-plaintext-chat-titles-to-third-party-tracker-sift-through-a-cloaked-subdomain-telemetry-included-hardware-details-timestamps-and-chat-urls-with-zero-exemptions-for-enterprise-customers">Claude Desktop sent plaintext chat titles to third-party tracker Sift ...</a></li>

</ul>
</details>

**标签**: `#Anthropic`, `#Claude`, `#privacy`, `#security`, `#data-governance`, `#third-party-trackers`, `#AI-industry`, `#Hacker-News`

---
{% endraw %}
