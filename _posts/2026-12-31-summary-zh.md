---
layout: default
title: "Horizon Summary: 2026-12-31 (ZH)"
date: 2026-12-31
lang: zh
---

{% raw %}
> 从 35 条内容中筛选出 2 条重要资讯。

---

**AI 工具与 Agent**
1. [Qwen 发布 Qwen-Image-3.5：支持 100+ 轮编辑与 RGBA 透明输出](#item-ai-agent-tools-1) ⭐️ 7.0/10

**AGI 经济与职业影响**
1. [三星据报向苹果提出移动 DRAM 涨价 30%，Q1 移动 DRAM 合约价或环比最高涨 21%](#item-agi-economics-1) ⭐️ 7.0/10

---

## AI 工具与 Agent

<a id="item-ai-agent-tools-1"></a>
### [Qwen 发布 Qwen-Image-3.5：支持 100+ 轮编辑与 RGBA 透明输出](https://x.com/Alibaba_Qwen/status/2138184689110405281) ⭐️ 7.0/10

Qwen 于 12 月 30 日发布图像生成与编辑模型 Qwen-Image-3.5，支持文生图、图生图和图像编辑。官方称，该模型经过 100 轮以上编辑仍能保持像素级一致；可参考最多 10 张图片，原生输出 RGBA 透明图像，并支持数十种语言的渲染。价格按张计费：输入每张 0.008 美元，1K 与 2K 同价；输出 1K 每张 0.012 美元，2K 每张 0.024 美元。

telegram · zaihuapd · 12月30日 09:56

**「影响」** 按张计费的定价可以直接用于估算多模态应用的图像处理成本：以 2K 输出为例，每张 0.024 美元，而且 1K 与 2K 的输入同价。多轮编辑在 100 轮后仍保持像素级一致，这一点目前只是官方说法；如果要把它用于实际工作流，建议自行测试验证。RGBA 透明输出和最多 10 张参考图对素材合成、角色一致性等场景更有用。该模型与 AI 编程、Agent 编排类工具的直接关联较弱，更值得图像生成与编辑类开发者关注。

**标签**: `#Qwen`, `#图像生成`, `#图像编辑`, `#多模态`, `#模型发布`, `#API定价`

---

## AGI 经济与职业影响

<a id="item-agi-economics-1"></a>
### [三星据报向苹果提出移动 DRAM 涨价 30%，Q1 移动 DRAM 合约价或环比最高涨 21%](https://en.sedaily.com/article/20132686) ⭐️ 7.0/10

据《首尔经济日报》报道，2027 年第一季度移动 DRAM 合约价环比最高上涨 21%，其中 LPDDR4X 4GB 上涨 21%、LPDDR5X 12GB 上涨 13%；同期 UFS 3.1 256GB 下跌 8%、eMMC 5.1 16GB 下跌 16%、消费级 512GB SSD 下跌 4%。报道并称，三星向苹果提出约 30% 的移动 DRAM 涨价，苹果据悉已接受，SK 海力士客户也倾向接受；产能向 HBM 与服务器 DDR5 倾斜导致移动 DRAM 供应趋紧，而通用 NAND 出现供应过剩迹象，内存与闪存价格分化成为明年存储市场的显著特征。

telegram · zaihuapd · 12月31日 00:47

**「影响与格局」** 若上述涨价落地，意味着 AI 基础设施对 HBM 与服务器 DDR5 的产能占用正把成本压力传导至手机等移动终端，存储供应商在移动 DRAM 上的定价权增强，而 NAND 端仍受过剩压制，行业“DRAM 紧、NAND 松”的分化进一步固化。苹果据悉接受约 30% 涨幅，显示头部手机厂商在移动 DRAM 供应趋紧下议价空间受限；这一判断获外部报道佐证：Sigmaintell 称苹果已同意三星 Q1 2027 移动 DRAM 涨价 30%，即便 UFS 与 SSD 价格下行（tool-1-1、tool-1-2）；此前亦有报道指苹果因零部件价格飙升而提高对三星 iPhone 内存的依赖（tool-1-3）。需注意，当前信息主要基于《首尔经济日报》单一来源及“据报/据悉”表述，苹果接受涨价尚未获双方确认，实际合约价与执行幅度仍存不确定性。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.androidheadlines.com/2026/12/apple-samsung-30-percent-mobile-dram-price-hike.html">Apple Agrees to 30% Samsung Mobile DRAM Hike - Android Headlines</a></li>
<li><a href="https://finance.yahoo.com/technology/articles/apple-pay-samsung-30-more-092432762.html?fr=sycsrp_catchall">Apple to pay Samsung about 30% more for mobile DRAM as supply ...</a></li>
<li><a href="https://www.macrumors.com/2025/12/22/apple-clings-to-samsung-as-ram-prices-soar/">Apple Clings to Samsung as RAM Prices Soar - MacRumors</a></li>

</ul>
</details>

**标签**: `#存储价格`, `#DRAM`, `#HBM`, `#NAND`, `#供应链`, `#三星`, `#苹果`, `#AI基础设施成本`, `#行业经济`

---
{% endraw %}
