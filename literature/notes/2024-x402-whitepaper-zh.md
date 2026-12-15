# x402：面向互联网原生支付的开放标准

> **译文信息**：协议白皮书中文精翻｜原文：x402 Foundation / Coinbase *x402: An Open Standard for Internet-Native Payments*（2025-05）｜仅供社区技术学习参考。

> **原文标题**：x402: An open standard for internet-native payments
>
> **副标题**：An HTTP based protocol for agents, context retrieval, APIs, and more
>
> **作者**：Erik Reppel、Ronnie Caspers、Kevin Leffew、Danny Organ、Dan Kim、Nemil Dalal
>
> **出品方**：Coinbase Developer Platform / x402
>
> **日期**：2025 年 5 月 6 日
>
> **说明**：本文档为逐句中英对照翻译，英文原文在前、中文译文在后；代码、JSON、合约地址等技术内容保留原文，仅对注释做翻译。

---

## 摘要（Abstract）

**英文原文：**

x402 is an open payment standard that enables AI agents and web services to autonomously pay for API access, data, and digital services. By leveraging the long-reserved HTTP 402 "Payment Required" status code, x402 eliminates the need for API keys, subscriptions, and manual payment processing, allowing real-time, machine-native transactions using stablecoins like USDC.

With one line of code, developers can integrate pay-per-use monetization, unlocking frictionless payments for context retrieval and third-party APIs for AI-driven applications. x402 offers instant settlement, near-zero fees, and chain-agnostic flexibility, making it the ideal solution for AI-first commerce and machine-to-machine payments.

**中文译文：**

x402 是一项开放支付标准，它让 AI 智能体（AI agents）和 Web 服务能够自主地为 API 访问、数据和数字服务付费。通过利用长期预留的 HTTP 402 "Payment Required"（需要付费）状态码，x402 不再需要 API 密钥、订阅制和人工支付处理，从而可以使用 USDC 等稳定币进行实时的、机器原生的交易。

开发者只需一行代码，即可接入按用量付费（pay-per-use）的商业化模式，为 AI 驱动的应用解锁上下文检索和第三方 API 的无摩擦支付。x402 提供即时结算、近乎为零的手续费以及与链无关（chain-agnostic）的灵活性，使其成为 AI 优先（AI-first）商业与机器对机器支付的理想解决方案。

---

## 1. 动机（Motivation）

**英文原文：**

The rapid growth of AI and autonomous systems is reshaping the internet economy, but one of the major roadblocks to achieving fully autonomous AI systems is the lack of a payment system that empowers AI Agents to function without human intervention.

Legacy payment systems are designed primarily for human interactions. As such, web services are: not able to be used autonomously by AI agents, stuck using inefficient business models like subscriptions, and hindered by operational complexities such as delayed settlement times, high transaction fees, manual invoicing, and susceptibility to fraud and chargebacks.

These challenges create significant friction for AI-driven applications and machine-to-machine (M2M) transactions, preventing the full realization of autonomous digital economies. AI agents require instant, frictionless access to real-time contextual data, API services, and distributed computing resources to function independently. They need the ability to execute microtransactions dynamically and autonomously, without the human-in-the-loop intervention or delays associated with legacy payment setups.

Browser Usage APIs have attempted to address certain requirements of agentic payments, they continue to leverage systems originally designed for human users rather than machines. Consequently, they remain burdened by manual user experience (UX) navigation, reliance on credit cards, account verification processes, and the overall human-oriented friction that impedes true automation for agentic interactions.

Ultimately, the motivation behind x402 is to unlock the full potential of autonomous AI systems and agentic commerce, fostering a more efficient, frictionless, and scalable digital economy for tool use.

By enabling machine-native payments, x402 enables AI agents to autonomously discover and procure third-party cloud resources, contextual data, and API tools—making it easier for them to achieve their targeted optimization goals without human-in-the-loop intervention. This empowers developers, businesses, and consumers to innovate freely without payment friction, accelerating the adoption and evolution of AI-driven commerce.

**中文译文：**

AI 与自主系统的快速增长正在重塑互联网经济，但要实现完全自主的 AI 系统，最大的障碍之一就是缺乏一套能让 AI 智能体在没有人类干预的情况下自行运转的支付系统。

传统支付系统主要是为人类交互而设计的。因此，Web 服务存在以下问题：无法被 AI 智能体自主调用、**被订阅制等低效商业模式所束缚、并且受制于运营上的种种复杂性——例如结算延迟、高昂的交易手续费、人工开票，以及容易遭受欺诈和退款拒付（chargeback）**。

这些挑战给 AI 驱动的应用和机器对机器（M2M）交易带来了显著摩擦，阻碍了自主数字经济的全面实现。AI 智能体要想独立运转，就需要即时、无摩擦地访问实时上下文数据、API 服务和分布式计算资源。它们需要能够动态、自主地执行微交易，而不需要"人在回路中"（human-in-the-loop）干预，也不会因传统支付方案而产生延迟。

浏览器使用类 API（Browser Usage APIs）虽然试图满足智能体支付的某些需求，但它们仍然沿用原本为人类用户而非机器设计的系统。因此，它们仍然背负着人工用户体验（UX）操作、依赖信用卡、账户验证流程，以及所有面向人类的摩擦——这些都阻碍了智能体交互实现真正的自动化。

归根结底，x402 背后的动机就是释放自主 AI 系统与智能体商业（agentic commerce）的全部潜力，为工具使用培育一个更高效、更无摩擦、更可扩展的数字经济。

通过实现机器原生支付，x402 让 AI 智能体能够自主地发现并采购第三方云资源、上下文数据和 API 工具——使它们更容易在没有人类干预的情况下达成既定的优化目标。这让开发者、企业和消费者能够在没有支付摩擦的情况下自由创新，从而加速 AI 驱动商业的采用与演进。

---

## 2. 链上支付：自主数字经济的基石（Onchain Payments: The Foundation of Autonomous Digital Economies）

### 2.1 传统支付轨道为何失灵（Where Traditional Payment Rails Fail）

**英文原文：**

Legacy payment systems incur high costs, slow settlement times, chargeback risks, and require layers of manual setup and authorization making them impractical for AI-driven commerce.

For example, ACH bank transfers take 1–3 days to settle, while even credit card payments—despite instant authorization—can take days to finalize and remain subject to reversal for months. Additionally, traditional systems present significant barriers to financial inclusion, leaving approximately 1.4 billion people unbanked and without access (source).

x402 bridges the gap, allowing AI agents and API providers to interact seamlessly with real-time, trustless payments—eliminating friction from legacy billing systems and unlocking new pay-per-use revenue models.

**中文译文：**

传统支付系统成本高、结算慢、存在拒付风险，并且需要多层人工配置与授权，这使得它们在 AI 驱动的商业场景中并不实用。

例如，ACH 银行转账需要 1–3 天才能完成结算；即便是信用卡支付——尽管授权是即时的——也可能需要数天才能最终到账，并且在数月内仍可能被撤销。此外，传统系统在金融普惠方面存在巨大障碍，导致全球约有 14 亿人没有银行账户、无法获得金融服务（来源）。

x402 弥合了这一鸿沟，让 AI 智能体与 API 提供商能够以实时、无需信任（trustless）的支付方式无缝交互——消除传统计费系统带来的摩擦，并解锁全新的按用量付费收入模式。

### 2.2 用区块链与数字资产扩展支付（Scaling Payments with Blockchain and Digital Assets）

**英文原文：**

Compared to legacy payment rails, onchain transactions via x402 settle in ∼200ms, providing instant payment finality for API providers. No rolling chargeback windows, no settlement delays—just real-time access and revenue collection. Built on permissionless blockchain infrastructure, x402 is available worldwide without requiring costly conversions or access to traditional financial rails. For a broader discussion on how onchain payments are transforming digital commerce (Base.org, 2025).

x402 eliminates these inefficiencies by leveraging stablecoins and Layer-2 scaling for low-cost, instant, and automated transactions. The table below compares x402 with traditional payment methods, demonstrating why it is optimal for AI-first, pay-per-use models.

**中文译文：**

与传统支付轨道相比，通过 x402 进行的链上交易约在 200 毫秒内完成结算，为 API 提供商提供即时的支付最终性（payment finality）。没有滚动的拒付窗口期，没有结算延迟——只有实时的访问与收款。x402 构建于无需许可（permissionless）的区块链基础设施之上，在全球范围内均可使用，无需昂贵的货币兑换，也无需接入传统金融轨道。关于链上支付如何变革数字商业的更广泛讨论，参见（Base.org, 2025）。

x402 通过利用稳定币和 Layer-2 扩容方案来实现低成本、即时、自动化的交易，从而消除这些低效之处。下表将 x402 与传统支付方式进行对比，说明为什么它是 AI 优先、按用量付费模式的最佳选择。

**支付方式对比表：**

| 支付轨道（Payment Rail） | 典型手续费（Typical Fees） | 结算最终性（Settlement Finality） | 拒付风险（Chargeback Risk） | 可扩展性（Scalability） |
|---|---|---|---|---|
| 信用卡（Credit Card） | $0.30 + 2.9% | 数天（批量结算 batch） | 有，最长可达 120 天 | 6.5 万 TPS*（*理论最大值） |
| PayPal | 约 3% + 加价 | 授权即时，结算需数天 | 有 | 未知 |
| Stripe（加密货币支付 Pay with Crypto） | 1.5% 起 | 取决于具体区块链 | 无——不可逆 | 取决于具体区块链 |
| 以太坊 L1（Ethereum L1） | $1–$5 + Gas 费 | 1–2 分钟确认 | 无——不可逆 | 15–20 TPS |
| x402（基于 Base） | 免费*（*名义上的 Gas 费，约 $0.0001） | 200 毫秒 | 无——不可逆 | 数百至数千 TPS |

---

## 3. x402 如何工作（How x402 Works）

**英文原文：**

x402 is an open payments protocol developed by Coinbase that enables AI agents to complete transactions autonomously. It is powered by onchain technology and digital currencies (primarily stablecoins like USDC) and provides a lightweight, secure, and instantaneous payment system that we hope can help accelerate the adoption of M2M payments and agentic commerce.

The x402 protocol utilizes the long-reserved HTTP 402 "Payment Required" status code to require a payment to complete an API request or load a webpage. If an API request lacks payment, x402 responds with an HTTP 402 Payment Required status, prompting the client to pay and retry.

With this simple protocol, x402 removes the need for API keys, accounts, and subscriptions. x402 enables any API or content provider to accept pay-per-use payments through a lightweight middleware that integrates seamlessly into existing infrastructures.

**中文译文：**

x402 是由 Coinbase 开发的一项开放支付协议，它让 AI 智能体能够自主完成交易。它以链上技术和数字货币（主要是 USDC 等稳定币）为驱动，提供一个轻量、安全、即时的支付系统，我们希望它能帮助加速 M2M 支付与智能体商业的普及。

x402 协议利用长期预留的 HTTP 402 "Payment Required" 状态码，在完成一个 API 请求或加载一个网页时要求支付。如果一个 API 请求没有附带支付，x402 会返回 HTTP 402 Payment Required 状态，提示客户端进行支付并重试。

通过这个简单的协议，x402 不再需要 API 密钥、账户和订阅。x402 让任何 API 或内容提供商都能通过一个轻量级中间件接受按用量付费，该中间件可以无缝集成到现有基础设施中。

### 3.1 集成示例（Example Integration）

**英文原文：**

With one line of code, companies can monetize APIs, content, and services:

**中文译文：**

只需一行代码，企业即可将 API、内容和服务变现：

```javascript
paymentMiddleware(amount: "0.10", address: "0x...")
```

### 3.2 核心支付流程（Core Payment Flow）

**英文原文：**

1. Client Request – AI agent or app requests access to an API or digital resource.
2. Payment Required (402) – If no valid payment is attached, the server responds with HTTP 402, providing pricing and payment details.
3. Agent Retries Request with Signed Payment – The agent submits a signed payment authorization as part of the retried request.
4. Web Service Verifies & Broadcasts Payment – The server validates the payment, broadcasts it, and returns a response to the API request.

*Figure 1: x402 Payment Flow: AI Agent ↔ API Server ↔ Blockchain*

**中文译文：**

1. **客户端请求（Client Request）**——AI 智能体或应用请求访问某个 API 或数字资源。
2. **需要付费（402）**——如果请求中未附带有效支付，服务器返回 HTTP 402，并提供价格与支付详情。
3. **智能体携带签名支付重试请求**——智能体在重试请求中提交一份经过签名的支付授权。
4. **Web 服务验证并广播支付**——服务器验证支付、广播交易，并返回 API 请求的响应。

*图 1：x402 支付流程：AI 智能体 ↔ API 服务器 ↔ 区块链*

---

## 4. x402 实现无摩擦支付（x402 Enables Frictionless Payments）

**英文原文：**

x402 removes account and billing friction from payments, enabling true pay-per-use access without subscriptions, prepaid credits, or manual invoicing. Here's how both AI agents and humans can use x402 to access digital services instantly:

**中文译文：**

x402 消除了支付中的账户与计费摩擦，实现真正的按用量访问，无需订阅、预充值或人工开票。下面展示 AI 智能体和人类用户分别如何使用 x402 即时访问数字服务：

*图 2：对比——现有智能体支付流程 vs. x402 按用量付费的简洁性*

**场景对比表：**

| 场景（Scenario）                                     | 传统流程（Traditional Process）                                                  | 使用 x402 后（With x402）                                                                                                          |
| ------------------------------------------------ | -------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| **AI 智能体：自主研究助手（Autonomous Research Assistant）** | • 推理和数据访问需要多个账户订阅。<br>• 为人类设计，需人工创建账户并设置 API 密钥。<br>• 使用前可能还需要 API 白名单或审批。 | 1. AI 智能体请求市场数据 API。<br>2. API 返回 HTTP 402 Payment Required 以及费用详情。<br>3. AI 智能体附上 USDC 支付并重试。<br>4. 即时授予 API 访问权限，立即进行上下文检索。 |
| **人类用户：按篇付费的新闻阅读（Pay-Per-Article News Access）**  | • 需要注册账户并填写支付信息。<br>• 即使用户只想看一篇文章，也被迫接受订阅模式。<br>• 用户必须手动取消，否则会被持续扣费。       | 1. 用户点击付费文章。<br>2. HTTP 402 Payment Required 显示 USDC 费用。<br>3. 用户在加密货币钱包中确认支付。<br>4. 文章即时解锁，无需存储信用卡信息。                        |

### 访问控制（Access Control）

**英文原文：**

To further enhance content security and access control after payment, x402 can be combined with decentralized authorization solutions, enabling content providers to enforce granular access rules (e.g., single-use URLs, IP-restricted content streams) without centralized authorization servers.

**中文译文：**

为了在支付后进一步增强内容安全与访问控制，x402 可以与去中心化授权方案结合使用，让内容提供商能够执行细粒度的访问规则（例如一次性 URL、IP 受限的内容流），而无需中心化的授权服务器。

---

## 5. 为智能体商业构建支付层（Creating a Payment Layer for Agentic Commerce）

**英文原文：**

Today's legacy payment systems were built for humans—requiring credit cards, subscriptions, and manual invoicing—making them incompatible with autonomous AI agents, APIs, and machine-to-machine transactions.

As AI systems take on more automated, decision-making roles, they need a payment infrastructure that is seamless and frictionless, enabling autonomous agents to rapidly access context, retrieve real-time data, and execute actions on third-party systems without delay or human intervention.

**中文译文：**

当今的传统支付系统是为人类构建的——需要信用卡、订阅和人工开票——这使得它们与自主 AI 智能体、API 和机器对机器交易并不兼容。

随着 AI 系统承担越来越多自动化、决策性的角色，它们需要一套无缝、无摩擦的支付基础设施，使自主智能体能够快速访问上下文、检索实时数据，并在第三方系统上执行操作，而无需延迟或人类干预。

### 5.1 赋能智能体自主交易（Empowering Agents to Transact Autonomously）

**英文原文：**

AI models can now operate autonomously—but payments remain a bottleneck. Without a machine-native solution, language models still largely depend on human intervention to access context and actions external to the agent model.

x402 eliminates this need for human intervention, providing a crypto-native payment standard that allows AI systems to:

- Pay per API request, data query, or AI model inference without pre-registering an account.
- Fetch real-time information dynamically (e.g., financial market data, cloud resources).
- Seamlessly interact with onchain and offchain services, triggering payments autonomously.

This enables fully autonomous, AI-driven commerce—allowing goal-oriented agents to operate independently in an on-demand, permissionless economy.

**中文译文：**

AI 模型如今已经能够自主运转——但支付仍然是一个瓶颈。如果没有机器原生的解决方案，语言模型在访问智能体模型外部的上下文和执行操作时，仍然很大程度上依赖人类干预。

x402 消除了这种对人类干预的需求，提供了一套加密原生的支付标准，让 AI 系统能够：

- 按 API 请求、按数据查询、按 AI 模型推理次数付费，而无需预先注册账户。
- 动态获取实时信息（例如金融市场数据、云资源）。
- 与链上和链下服务无缝交互，自主触发支付。

这使得完全自主的、AI 驱动的商业成为可能——让目标导向的智能体能够在一个按需、无需许可的经济中独立运转。

---

## 6. 催生新的商业模式（Enabling New Business Models）

### 6.1 务实的微支付（Pragmatic Micropayments）

**英文原文：**

Legacy payment rails operate on an account-based model and generally require some degree of trust/credit risk among counterparties.

These rails were designed for humans, and don't work for small, high-frequency transactional services like API requests. With fees as high as $0.30 per transaction, microtransactions become impractical—forcing businesses to rely on subscriptions and bundled pricing, causing many potential consumers to abstain from use.

As a payment protocol, x402 makes it possible to charge per request, per service, or per second of usage with:

- Near-zero transaction costs that enable payments as low as $0.001 cents per request.
- True pay-per-use pricing for APIs, AI inference, and on-demand content.
- Machine-to-machine transactions that allow IoT devices and AI agents to autonomously pay for resources.

For the first time, businesses can profitably support micropayments at scale, creating new monetization opportunities for AI-driven platforms. This is made possible because of low cost and high speed of transactions on rollups like Base, and trustworthy stablecoins like USDC that are pegged to the USD.

**中文译文：**

传统支付轨道基于账户模式运作，通常要求交易对手之间存在某种程度的信任/信用风险。

这些轨道是为人类设计的，并不适用于 API 请求这类小额、高频的交易型服务。当每笔交易手续费高达 $0.30 时，微交易就变得不切实际——迫使企业依赖订阅制和捆绑定价，导致许多潜在用户选择放弃使用。

作为一种支付协议，x402 使得按请求、按服务或按使用秒数收费成为可能，并且具备：

- 近乎为零的交易成本，使每笔请求低至 $0.001 分（$0.001 cents）的支付成为可能。
- 为 API、AI 推理和按需内容提供真正的按用量定价。
- 机器对机器交易，让 IoT 设备和 AI 智能体能够自主为资源付费。

企业第一次能够大规模、盈利地支持微支付，为 AI 驱动的平台创造新的变现机会。这之所以成为可能，要归功于 Base 等 rollup 上交易的低成本与高速度，以及 USDC 这种与美元锚定、值得信赖的稳定币。

### 6.2 无缝的按用量变现（Seamless Pay-Per-Use Monetization）

**英文原文：**

Accepting payments online has traditionally meant forcing users into accounts, managing API keys, and handling manual billing cycles. x402 removes these barriers by offering:

- Seamless per-request payments—No subscriptions, no prepayments, no lock-in.
- Instant, finalized transactions—No chargebacks, no fraud risks, no intermediaries.
- AI-native monetization—Let AI agents and human users pay dynamically without pre-approvals or API keys.

For developers and businesses, this means higher revenue, lower costs, and a seamless payment experience.

**中文译文：**

传统上，在线接受付款意味着强迫用户注册账户、管理 API 密钥，并处理人工账单周期。x402 通过以下方式消除这些障碍：

- **无缝的按请求支付**——没有订阅、没有预付款、没有锁定。
- **即时、最终完成的交易**——没有拒付、没有欺诈风险、没有中介。
- **AI 原生变现**——让 AI 智能体和人类用户动态支付，无需预先审批或 API 密钥。

对开发者和企业而言，这意味着更高的收入、更低的成本，以及无缝的支付体验。

---

## 7. 简化支付运营（Simplifying Payments Operations）

### 7.1 缓解欺诈、拒付与合规负担（Mitigating Fraud, Chargebacks, and Compliance Overhead）

**英文原文：**

Beyond transaction fees, legacy payment systems expose businesses to risks of chargebacks, fraud, operational losses, and compliance overhead. With x402:

- Payments settle instantly onchain, eliminating chargebacks and disputes.
- No PCI compliance required for developers, unless a facilitator chooses to accept card payments directly
- No reliance on banks or third-party approvals, ensuring global, permissionless access.

By removing these roadblocks, x402 allows businesses to focus on growth, not payment complexities.

**中文译文：**

除了交易手续费之外，传统支付系统还让企业暴露在拒付、欺诈、运营损失和合规负担等风险之下。使用 x402：

- 支付在链上即时结算，消除了拒付和争议。
- 开发者无需满足 PCI 合规要求，除非某个 facilitator（支付协调方）选择直接接受银行卡支付。
- 不依赖银行或第三方审批，确保全球范围、无需许可的访问。

通过移除这些障碍，x402 让企业能够专注于增长，而不是支付的复杂性。

### 7.2 面向未来、与链和代币无关的支付（Future-Proof, Chain- and Token-Agnostic Payments）

**英文原文：**

x402 is built to support any stablecoin, digital asset, or blockchain—unlocking flexibility beyond traditional payment providers.

- While USDC is one of the first supported assets, x402 is designed to support stablecoins, digital assets, and multiple blockchain networks.
- Businesses and developers can choose the best cryptocurrency for their use case, ensuring maximum flexibility.

This future-ready design ensures that x402 will continue evolving as AI-driven commerce scales.

**中文译文：**

x402 在设计上支持任何稳定币、数字资产或区块链——释放出超越传统支付提供商的灵活性。

- 虽然 USDC 是最早被支持的资产之一，但 x402 的设计目标是支持多种稳定币、数字资产和多条区块链网络。
- 企业和开发者可以为自己的用例选择最合适的加密货币，确保最大的灵活性。

这种面向未来的设计确保 x402 能够随着 AI 驱动商业的规模扩大而持续演进。

---

## 8. x402 规范：灵活的 HTTP 支付标准（The x402 Spec: A Flexible HTTP Standard for Payments）

**英文原文：**

The x402 middleware is a lightweight integration that enables pay-per-request API payments. The following section details how developers can configure x402 and how AI agents handle payment-required responses in real time.

**中文译文：**

x402 中间件是一种轻量级集成，可实现按请求付费的 API 支付。下一节详细说明开发者如何配置 x402，以及 AI 智能体如何实时处理"需要付费"的响应。

### 8.1 中间件配置（Middleware Configuration）

```javascript
paymentMiddleware(amount: "0.10", address: "0x...")
```

| 参数（Parameter） | 描述（Description） |
|---|---|
| `amount` | 每次请求的费用（例如 "$0.10"） |
| `address` | 接收支付的钱包地址 |

### 8.2 处理未携带支付的请求（Handling Requests Without Payment）

**英文原文：**

If a request is submitted without payment, the server responds with HTTP 402 (Payment Required). The response provides structured feedback for AI agents and humans, including:

**中文译文：**

如果请求在提交时未携带支付，服务器会返回 HTTP 402（Payment Required）。该响应为 AI 智能体和人类提供结构化的反馈，包括：

```json
{
  "maxAmountRequired": "0.10",
  "resource": "/api/market-data",
  "description": "Access to real-time market data requires payment.",
  "payTo": "0xABCDEF1234567890ABCDEF1234567890ABCDEF12",
  "asset": "0xA0b86991C6218b36c1d19D4a2e9Eb0cE3606EB48",
  "network": "ethereum-mainnet"
}
```

| 字段（Field） | 描述（Description） |
|---|---|
| `maxAmountRequired` | 访问所需的支付金额（例如 $0.10） |
| `resource` | 被请求的 API 端点或服务 |
| `description`（可选） | 描述支付详情的自定义消息 |
| `payTo` | 开发者的钱包地址（接收支付方） |
| `asset` | 交易所用资产的合约地址 |
| `network` | 区块链网络标识符 |

---

## 9. 技术规格（Technical Specifications）

**英文原文：**

x402 implements a standardized approach to HTTP 402 responses with precise specifications for payment requests and verification.

**中文译文：**

x402 对 HTTP 402 响应实现了一套标准化方案，并对支付请求与验证给出了精确的规格说明。

### 9.1 支付请求格式（Payment Request Format）

**英文原文：**

When an API returns a 402 response, it includes a structured JSON payload with the following fields:

**中文译文：**

当一个 API 返回 402 响应时，它会附带一个结构化的 JSON 载荷，包含以下字段：

| 字段（Field） | 描述（Description） |
|---|---|
| `maxAmountRequired` | 所需的最大支付金额（例如 "0.10"） |
| `assetType` | 代币标准（例如 "ERC20"） |
| `assetAddress` | 支付代币的合约地址 |
| `paymentAddress` | 收款方的钱包地址 |
| `network` | 区块链网络标识符（例如 "base-mainnet"） |
| `expiresAt` | 时间戳，超过该时间后此支付请求不再有效 |
| `nonce` | 唯一标识符，用于防止重放攻击（replay attacks） |
| `paymentId` | 此支付请求的唯一标识符 |

### 9.2 支付授权（Payment Authorization）

**英文原文：**

When submitting payment, clients include a cryptographically signed message containing:

- All fields from the payment request
- The actual payment amount (must be ≤ maxAmountRequired)
- Timestamp of the authorization
- Cryptographic signature from the paying wallet

The signature follows the EIP-712 standard, enabling clear and secure presentation in wallet interfaces when users authorize transactions.

**中文译文：**

在提交支付时，客户端会附带一条经过密码学签名的消息，其中包含：

- 支付请求中的所有字段
- 实际支付金额（必须 ≤ maxAmountRequired）
- 授权的时间戳
- 来自付款方钱包的密码学签名

该签名遵循 EIP-712 标准，使用户在钱包界面中授权交易时，能够清晰、安全地展示交易详情。

### 9.3 交易结算（Transaction Settlement）

**英文原文：**

x402 implementations can handle settlement through various methods:

- On-chain settlement: Direct blockchain transactions
- Layer-2 settlement: Using optimistic or ZK rollups for lower fees
- Payment channels: For high-frequency micropayments between trusted parties
- Batched settlements: Combining multiple micropayments into a single transaction

This flexibility allows developers to choose the most efficient settlement mechanism for their specific use case and transaction volume.

**中文译文：**

x402 的实现可以通过多种方式处理结算：

- **链上结算**：直接的区块链交易。
- **Layer-2 结算**：使用 Optimistic Rollup 或 ZK Rollup 以降低手续费。
- **支付通道（Payment channels）**：适用于相互信任的双方之间的高频微支付。
- **批量结算**：将多笔微支付合并为单笔交易。

这种灵活性让开发者能够根据自己的具体用例和交易量，选择最高效的结算机制。

---

## 10. 集成示例（Integration Examples）

**英文原文：**

x402 is designed for straightforward integration across various programming languages and frameworks.

**中文译文：**

x402 在设计上即可在各种编程语言和框架中直接集成。

### 10.1 服务端实现（Server-Side Implementation）

**英文原文：**

For NodeJS applications using Express:

**中文译文：**

对于使用 Express 的 NodeJS 应用：

```javascript
// 安装命令：npm install @x402/express-middleware

const express = require('express');
const { x402PaymentRequired } = require('@x402/express-middleware');

const app = express();

app.get('/premium-data', x402PaymentRequired({
  amount: "0.10",
  address: "0x1234...",
  assetAddress: "0x2345...", // USDC 合约
  network: "base-mainnet"
}), (req, res) => {
  // 以下代码仅在支付验证通过后才会执行
  res.json({ premiumData: "Valuable information" });
});

app.listen(3000);
```

### 10.2 客户端实现（Client-Side Implementation）

**英文原文：**

For web applications using the x402 client library:

**中文译文：**

对于使用 x402 客户端库的 Web 应用：

```javascript
// 安装命令：npm install @x402/client

import { x402Client } from '@x402/client';
import { connectWallet } from 'your-wallet-connector';

const client = new x402Client();
const wallet = await connectWallet();

// 用用户的钱包配置客户端
client.setWallet(wallet);

// 发起 API 请求，自动处理支付
try {
  const data = await client.fetch('https://api.example.com/premium-data');
  console.log(data); // 返回的 premium 数据
} catch (error) {
  console.error('Payment failed:', error);
}
```

### 10.3 钱包集成（Wallet Integration）

**英文原文：**

x402 is designed to work with any cryptocurrency wallet that supports standard signing methods. When a payment is required, the wallet interface displays a confirmation screen showing:

- The request domain (e.g., api.example.com)
- The requested payment amount
- The payment token (e.g., USDC)
- The specific resource being accessed

This transparency ensures users always know exactly what they're paying for, maintaining trust between service providers and users.

**中文译文：**

x402 在设计上可与任何支持标准签名方法的加密货币钱包配合使用。当需要支付时，钱包界面会显示一个确认页面，展示：

- 请求来源域名（例如 api.example.com）
- 被请求的支付金额
- 支付所用代币（例如 USDC）
- 正在访问的具体资源

这种透明度确保用户始终清楚自己正在为什么付费，从而维护服务提供商与用户之间的信任。

### 10.4 测试与开发（Testing and Development）

**英文原文：**

The x402 toolkit includes a local development environment with:

- Test wallets pre-loaded with test tokens
- Mock API servers implementing the x402 protocol
- Tooling for simulating various payment scenarios
- Detailed logging for debugging payment flows

These tools allow developers to build and test x402 integrations without connecting to production blockchains or spending real tokens.

**中文译文：**

x402 工具包提供了一个本地开发环境，包含：

- 预先装入测试代币的测试钱包
- 实现了 x402 协议的 Mock API 服务器
- 用于模拟各种支付场景的工具
- 用于调试支付流程的详细日志

这些工具让开发者无需连接生产区块链、也无需花费真实代币，就能构建并测试 x402 集成。

---

## 11. 用例：x402 的真实世界应用（Use Cases: Real World Applications of x402）

**英文原文：**

Here's how AI agents and humans are using x402 in various contexts:

**中文译文：**

以下是 AI 智能体和人类在不同场景中使用 x402 的方式：

### 智能体按需访问 API（Agents Accessing APIs for On Demand Requests）

**英文原文：**

- A research platform enables pay-per-article access, eliminating bundled paywalls and allowing AI-driven tools to pay only for relevant content.
- A video streaming service leverages x402 to charge per second of content watched, replacing traditional subscription-based monetization.
- A trading AI retrieves real-time stock market data for $0.02 per request, paying only when needed.

**中文译文：**

- 某研究平台支持按篇付费访问，取消了捆绑式付费墙，让 AI 驱动的工具只为相关内容付费。
- 某视频流媒体服务利用 x402 按观看秒数收费，取代传统的订阅制变现。
- 某交易 AI 以每次请求 $0.02 的价格获取实时股市数据，只在需要时付费。

### 按用量付费的 AI 模型推理变现（Pay-Per-Use AI Model Inference Monetization）

**英文原文：**

- A computer vision API charges $0.005 per image classification instead of a fixed enterprise fee.
- A synthetic voice AI charges $0.10 per audio clip, enabling flexible monetization.

**中文译文：**

- 某计算机视觉 API 按每次图像分类 $0.005 收费，而不是收取固定的企业费用。
- 某合成语音 AI 按每条音频片段 $0.10 收费，实现灵活变现。

### 智能体支付云算力与存储费用（Agents Paying for Cloud Compute & Storage）

**英文原文：**

- An autonomous agent purchases GPU resources for $0.50 per GPU-minute, paying per compute cycle.
- A goal-driven AI model expands cloud storage as needed for context and reinforcement learning, paying per GB stored.

**中文译文：**

- 某自主智能体以每 GPU 分钟 $0.50 的价格购买 GPU 资源，按计算周期付费。
- 某目标驱动的 AI 模型根据上下文与强化学习的需要动态扩展云存储，按存储的 GB 数付费。

### 为智能体提供上下文检索（Context Retrieval for Agents）

**英文原文：**

- A financial AI assistant pays $0.25 per premium news article for research.
- A legal research agent accesses court rulings at $0.10 per document, avoiding full database subscriptions.

**中文译文：**

- 某金融 AI 助手为每篇高级新闻文章支付 $0.25 用于研究。
- 某法律研究智能体以每份法律文书 $0.10 的价格访问法院判例，避免订阅整个数据库。

### 人类访问内容的微支付（Micropayments for Human Access to Content）

**英文原文：**

- A Substack writer charges $0.25 per article for casual readers, allowing pay-as-you-go access instead of full subscriptions.
- A premium research journal uses x402 to let readers pay per whitepaper download instead of requiring an annual membership.
- A high-quality podcast enables per-episode payments instead of forcing a monthly subscription.
- A game charges a user per-play instead of requiring a large purchase or relying on advertising revenue.

With x402, providers of contextual data can now seamlessly monetize using existing frameworks like the Model Context Payment (MCP) protocol.

**中文译文：**

- 某 Substack 作者向散客读者每篇文章收取 $0.25，实现随用随付，而不必购买完整订阅。
- 某高级研究期刊使用 x402，让读者按白皮书下载次数付费，而不是要求年度会员资格。
- 某高质量播客支持按单集付费，而不是强制月度订阅。
- 某游戏按次向玩家收费，而不是要求大额购买或依赖广告收入。

有了 x402，上下文数据提供商现在可以利用像"模型上下文支付"（Model Context Payment, MCP）协议这样的现有框架，无缝地将数据变现。

---

## 12. 关键要点（Key Takeaways）

**英文原文：**

The evolution of AI-driven systems demands a payment infrastructure that is as seamless and autonomous as the agents using it. x402 removes the friction of traditional payment rails, enabling real-time, pay-per-use transactions without accounts, subscriptions, or manual billing.

- Instant, low-cost transactions.
- No API keys, no subscriptions, no middlemen.
- AI-first, developer-friendly, and blockchain-agnostic.

By standardizing payments at the protocol level, x402 paves the way for a more open, efficient, and scalable digital economy—one where AI agents, developers, and service providers can interact natively and autonomously.

**中文译文：**

AI 驱动系统的演进，要求支付基础设施本身也要像使用它的智能体一样无缝、自主。x402 消除了传统支付轨道的摩擦，实现实时、按用量的交易，无需账户、订阅或人工账单。

- 即时、低成本的交易。
- 没有 API 密钥、没有订阅、没有中间人。
- AI 优先、对开发者友好、与区块链无关。

通过在协议层面对支付进行标准化，x402 为一个更开放、更高效、更可扩展的数字经济铺平了道路——在这个经济中，AI 智能体、开发者和服务提供商能够以原生、自主的方式进行交互。

---

## 13. 参考实现（Reference Implementation）

**英文原文：**

The evolution of AI-driven systems demands a payment infrastructure that is as seamless and autonomous as the agents using it. x402 removes the friction of traditional payment rails, enabling real-time, pay-per-use transactions without accounts, subscriptions, or manual billing.

By standardizing payments at the protocol level, x402 paves the way for a more open, efficient, and scalable digital economy—one where AI agents, developers, and service providers can interact natively and autonomously. Reference Implementation

The x402 protocol has a full reference implementation available as an open-source project. It includes core protocol libraries that handle the HTTP 402 response flow, server-side middleware for frameworks like Express.js and Next.js, and client libraries for both browser and Node.js environments. It also provides cryptographic utilities for signing and verifying payments, along with services for broadcasting transactions to various blockchain networks.

Developers can use these components as building blocks or examples when integrating x402 into their own services. This helps ensure they follow the protocol correctly while reducing the amount of work needed to implement it.

For those building the next generation of AI-powered applications, x402 provides a foundation for frictionless, machine-native transactions.

Learn more at: x402.org

**中文译文：**

AI 驱动系统的演进，要求支付基础设施本身也要像使用它的智能体一样无缝、自主。x402 消除了传统支付轨道的摩擦，实现实时、按用量的交易，无需账户、订阅或人工账单。

通过在协议层面对支付进行标准化，x402 为一个更开放、更高效、更可扩展的数字经济铺平了道路——在这个经济中，AI 智能体、开发者和服务提供商能够以原生、自主的方式进行交互。**参考实现**

x402 协议拥有一套完整的参考实现，并作为开源项目对外发布。它包括处理 HTTP 402 响应流程的核心协议库、面向 Express.js 和 Next.js 等框架的服务端中间件，以及面向浏览器和 Node.js 环境的客户端库。它还提供用于签名和验证支付的密码学工具，以及用于向各区块链网络广播交易的服务。

开发者在将 x402 集成到自己的服务中时，可以把这些组件当作构建块或示例来使用。这有助于确保他们正确遵循协议，同时减少实现所需的工作量。

对于那些正在构建下一代 AI 驱动应用的人来说，x402 为无摩擦、机器原生的交易提供了坚实基础。

了解更多请访问：**x402.org**

---

*— 全文完 —*
