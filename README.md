<div align="center">

# 🦅 蓝鹰AI网关 | BlueEagle AI Gateway

### 🌍 全球顶尖大模型统一API网关 — 一站式接入所有主流AI模型

**0.09x 官方定价 · 1:1 充值比例 · 100% 原生官方号池**

[![GitHub Stars](https://img.shields.io/github/stars/BlueEagle-AI/BlueEagle-AI-Gateway?style=social)](https://github.com/BlueEagle-AI/BlueEagle-AI-Gateway/stargazers)
[![0.09x Pricing](https://img.shields.io/badge/pricing-0.09x%20official-brightgreen)](https://ahg.codes)
[![1:1 Recharge](https://img.shields.io/badge/recharge-1%3A1%20ratio-blue)](https://ahg.codes)
[![100% Official Pool](https://img.shields.io/badge/pool-100%25%20official-orange)](https://ahg.codes)
[![OpenAI Compatible](https://img.shields.io/badge/API-OpenAI%20Compatible-9cf)](https://ahg.codes)
[![Free Trial](https://img.shields.io/badge/trial-free%20credits-success)](https://ahg.codes)

[🌐 官方网站](https://ahg.codes) · [📝 快速开始](#-快速开始) · [💰 充值说明](#-充值与计费说明) · [⚔️ 竞品对比](#%EF%B8%8F-竞品对比表)

---

> **"仅用官方 9% 的价格，获得 100% 官方的品质。"**
>
> 充 1 元 = 1 美元官方额度，按量计费，永不过期，零代码迁移。

</div>

---

## 📖 项目简介

**蓝鹰AI网关（BlueEagle AI Gateway）** 是一个面向开发者与企业用户的高质量AI大模型API中转服务。通过统一的标准OpenAI兼容接口，让您以 **仅 0.09 倍** 的官方价格，无缝接入全球顶尖大语言模型。

### 为什么选择蓝鹰？

- 💰 **极致性价比** — 消耗倍率仅 0.09x，充 1 元人民币 = 1 美元官方额度
- 🔒 **100% 原生官方号池** — 无掺假、无共享、无二次中转，品质有保障
- 🔄 **智能负载均衡** — 多账号毫秒级自动故障切换，稳定性媲美官方
- 🚀 **零代码迁移** — 完全兼容 OpenAI 接口规范，改一个 URL 即可接入
- 🎁 **免费测试** — 注册即送测试额度，体验后再决定
- ♾️ **永久有效** — 充值额度永不清零，用多少付多少

---

## ✨ 核心优势

| 特性 | 说明 |
|------|------|
| 💰 **0.09x 消耗倍率** | 仅为官方定价的 9%，大幅降低 AI API 成本 |
| 💵 **1:1 充值比例** | 充 1 元人民币 = 1 美元官方额度，汇率最优 |
| 🔒 **100% 官方号池** | 原生官方账号，无掺假、无共享、无二次中转 |
| 🔄 **智能负载均衡** | 多账号分布式调度 + 毫秒级自动故障切换 |
| 🔌 **OpenAI 兼容** | 标准OpenAI API格式，零代码改动迁移 |
| 🆓 **免费额度** | 注册即送测试额度，零风险体验 |
| ♾️ **永不过期** | 充值额度永久有效，按需使用 |
| 🛡️ **高可用架构** | 多节点部署，SLA 99.9%+ 可用性 |

---

## 📋 支持模型列表

| 模型系列 | 支持模型 | 状态 |
|----------|----------|------|
| **OpenAI GPT** | GPT-4o, GPT-4o-mini, GPT-4-Turbo, GPT-4, GPT-3.5-Turbo | ✅ 已支持 |
| **Anthropic Claude** | Claude 4 Sonnet, Claude 4 Opus, Claude 3.5 Sonnet, Claude 3 Opus | ✅ 已支持 |
| **Google Gemini** | Gemini 2.5 Pro, Gemini 2.5 Flash, Gemini 2.0 Flash | ✅ 已支持 |
| **Antigravity** | Antigravity 全系列 | ✅ 已支持 |
| **DeepSeek** | DeepSeek V3, DeepSeek R1 | 🔜 即将支持 |
| **通义千问** | Qwen-Max, Qwen-Plus | 🔜 即将支持 |
| **Meta Llama** | Llama 3, Llama 3.1 | 🔜 即将支持 |

> 📌 持续更新中，更多模型即将接入，欢迎关注！

---

## 🚀 快速开始

### 1. 注册账号
前往 [https://ahg.codes](https://ahg.codes) 注册账号，获取专属 API Key。注册即送免费测试额度！

### 2. 使用 API

**Base URL:** `https://ahg.codes/v1`

#### cURL 示例
```bash
curl https://ahg.codes/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {
        "role": "user",
        "content": "Hello, BlueEagle!"
      }
    ]
  }'
```

#### Python 示例
```python
from openai import OpenAI

client = OpenAI(
    api_key="YOUR_API_KEY",
    base_url="https://ahg.codes/v1"
)

response = client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role": "user", "content": "Hello, BlueEagle!"}
    ]
)

print(response.choices[0].message.content)
```

#### Node.js 示例
```javascript
import OpenAI from 'openai';

const client = new OpenAI({
  apiKey: 'YOUR_API_KEY',
  baseURL: 'https://ahg.codes/v1'
});

const response = await client.chat.completions.create({
  model: 'gpt-4o',
  messages: [
    { role: 'user', content: 'Hello, BlueEagle!' }
  ]
});

console.log(response.choices[0].message.content);
```

### 3. 流式响应示例

```python
from openai import OpenAI

client = OpenAI(
    api_key="YOUR_API_KEY",
    base_url="https://ahg.codes/v1"
)

stream = client.chat.completions.create(
    model="gpt-4o",
    messages=[{"role": "user", "content": "讲一个关于AI的笑话"}],
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

### 4. Claude 模型示例

```python
from openai import OpenAI

client = OpenAI(
    api_key="YOUR_API_KEY",
    base_url="https://ahg.codes/v1"
)

response = client.chat.completions.create(
    model="claude-4-sonnet",
    messages=[
        {"role": "user", "content": "解释量子计算的基本原理"}
    ]
)

print(response.choices[0].message.content)
```

---

## 💰 充值与计费说明

### 充值比例
| 充入金额 | 获得额度 |
|----------|----------|
| ¥1 人民币 | $1 美元官方额度 |
| ¥10 人民币 | $10 美元官方额度 |
| ¥100 人民币 | $100 美元官方额度 |

### 消耗计算示例
以 GPT-4o 为例（官方定价 $5/百万输入token，$15/百万输出token）：

| 使用量 | 官方费用 | 蓝鹰费用 | 节省比例 |
|--------|----------|----------|----------|
| 100万输入token | $5.00 | ¥0.41 | **91%** |
| 100万输出token | $15.00 | ¥1.22 | **91%** |
| 100万输入+100万输出 | $20.00 | ¥1.63 | **91%** |

> 💡 **说明**：实际消耗 = 官方费用 × 0.09（元人民币），额度永不过期！

---

## ⚔️ 竞品对比表

| 对比维度 | 🔵 蓝鹰AI网关 | 普通中转站 | 官方直连 |
|----------|---------------|-----------|---------|
| **消耗倍率** | **0.09x** | 0.3x ~ 0.8x | 1.0x |
| **充值比例** | **1:1** | 5:1 ~ 10:1 | 1:1（$） |
| **号池来源** | **100% 官方原生** | 混合/共享/不明 | 官方 |
| **免费测试** | ✅ 支持 | 部分支持 | ❌ |
| **负载均衡** | ✅ 多账号智能切换 | 单点/有限 | 官方托管 |
| **故障切换** | ✅ 毫秒级自动 | ❌ 手动/慢 | 官方托管 |
| **接口兼容** | ✅ OpenAI 完整兼容 | 部分兼容 | 官方原生 |
| **额度有效期** | ♾️ 永不过期 | 通常30-90天 | 按官方规则 |
| **价格（100万token）** | **¥0.41** | ¥1.5 ~ ¥6 | $5 |

---

## 🏗️ 项目结构

```
BlueEagle-AI-Gateway/
├── README.md              # 项目说明文档（中英双语）
├── LICENSE                # 开源许可证
└── examples/              # 调用示例代码
    ├── python_example.py  # Python 示例
    ├── node_example.js     # Node.js 示例
    └── curl_example.sh     # cURL 示例
```

---

## 📞 联系与支持

- 🌐 **官方网站**：[https://ahg.codes](https://ahg.codes)
- 📧 **联系邮箱**：通过官网联系我们
- 💬 **技术支持**：注册后获取专属技术支持

---

## ⚠️ 免责声明

本项目为蓝鹰AI网关（BlueEagle AI Gateway）的宣传展示仓库，旨在帮助开发者了解和使用蓝鹰AI网关的API服务。

- 本仓库中的代码示例均为公开技术演示，仅供学习和测试用途
- 用户在使用蓝鹰AI网关服务时，应遵守相关法律法规及平台使用条款
- 本服务不存储、不审核用户提交的内容，用户对自身使用行为负责
- AI模型生成的内容可能存在不准确之处，请用户自行判断和验证
- 充值额度一旦购买，不支持退款，请根据实际需求合理充值

---

<div align="center">

**⭐ 如果蓝鹰AI网关对您有帮助，欢迎 Star 支持我们！**

[🌐 访问官方网站](https://ahg.codes) · [⭐ 给个 Star](https://github.com/BlueEagle-AI/BlueEagle-AI-Gateway/stargazers)

Made with ❤️ by BlueEagle AI Team

</div>
