# David Minarsch：Agent × Crypto 基础设施路线研究

> **文档信息**：社区原创 Agent × Crypto 基础设施路线研究｜研究截点：`2026-09-22`｜所属方向：Pillar 4 / 上层经济栈自主智能体基础设施。
> **研究边界**：本文聚焦开放协议架构、共识与安全假设研究，不构成任何投资建议。

> **一句话结论**
> David Minarsch 值得研究的地方，不是单独某一个 Agent 项目，而是他参与构建了一条把 Agent 视为长期运行、带密码学身份、可通信、可协调、可注册、可拥有并可进行服务交易的软件基础设施路线。它比“LLM + tools + wallet”的表层组合更接近 Agent × Crypto 的底层问题。

## 1. 范围与方法

本报告以 2026-09-22 为研究截点，优先使用 David 的公开 GitHub 资料、Valory/Olas 官方代码仓库、开发文档和 Olas 产品页面。按照当前研究约定，论文、预印本和论文聚合稿不作为主材料；AEA 官方站点的研究栏目只作为项目自我定位的背景证据。

需要区分三种状态：

- **个人身份与归因：** 只能确认公开主页、仓库作者名单和项目组织信息，不把组织成员身份等同于每一行代码都由 David 个人完成。
- **架构主张：** 代码仓库和开发文档表达的是系统设计与实现意图，不能自动证明在所有网络环境中都已端到端运行或达到安全承诺。
- **当前产品状态：** Olas Marketplace、Mech Client 和 off-chain 请求路径会继续变化；本报告只记录带来源的当前快照，不把它外推成稳定的商业结论。

## 2. David Minarsch 是谁：从公开证据能确认什么

David 的 [GitHub 个人主页](https://github.com/DavidMinarsch) 自述为 Valory 联合创始人、Autonolas builder 和 AEA.dev creator；主页置顶的仓库包括 [open-autonomy](https://github.com/valory-xyz/open-autonomy)、[open-aea](https://github.com/valory-xyz/open-aea)、[open-acn](https://github.com/valory-xyz/open-acn)、Fetch.ai 的 [agents-aea](https://github.com/fetchai/agents-aea) 和 [autonolas-registries](https://github.com/valory-xyz/autonolas-registries)。这足以把他定位为一条持续的 Agent 基础设施路线上的核心公开参与者，但还不足以精确划分每个仓库的个人贡献。

[AEA 官方站点](https://aea.dev/)把 AEA 解释为代表所有者经济目标行动的软件 Agent，并把密码学密钥、消息、区块链交易和经济活动放在同一个系统视角中。该站还把 Agent Communication Network、Trading Agent Competition 和 AEA framework 作为其公开研究/工程主题。这个材料更适合说明项目的长期问题意识，而不是用来证明论文结论。

从仓库的作者与项目元数据看，David 不是只在产品营销层出现：

- [open-aea README](https://github.com/valory-xyz/open-aea/blob/main/README.md) 的引用信息把 David 列为 Open Autonomous Economic Agent Framework 的作者之一，并明确该仓库是从 Fetch.ai 的原始 AEA 项目分叉、去除中心化 package vendor 偏好的版本。
- [open-autonomy README](https://github.com/valory-xyz/open-autonomy/blob/main/README.md) 的引用信息把 David 列为 Open Autonomy Framework 作者之一。
- [open-autonomy AUTHORS.md](https://github.com/valory-xyz/open-autonomy/blob/main/AUTHORS.md) 将 David 列入官方版权作者名单。

因此，更准确的描述是：David 参与并推动了从 AEA 概念、开放 Agent runtime、Agent 通信、分布式多代理服务到 Olas 产品化的一组连续基础设施，而不是简单地把所有相关仓库都归为他的个人独立作品。

## 3. 技术主线：五层基础设施如何连起来

| 层 | 主要仓库/产品 | 它解决的问题 | 关键链上/链下边界 |
|---|---|---|---|
| Agent runtime | [open-aea](https://github.com/valory-xyz/open-aea) | Agent 如何由可复用的 components、protocols、connections 和 wallet 组成并运行 | 业务逻辑与通信主要在链下；wallet 和 ledger API 允许 Agent 与链交互 |
| Agent communication | [open-acn](https://github.com/valory-xyz/open-acn) / [ACN docs](https://stack.olas.network/open-aea/acn/) | 已知 wallet address 后，如何找到 Agent、路由消息并降低对中心化中介的依赖 | DHT 保存 Agent address 与 peer location 的关联；签名、TLS 和不同 connection 形成信任边界 |
| Multi-agent service | [open-autonomy](https://github.com/valory-xyz/open-autonomy) / [agent service docs](https://stack.olas.network/open-autonomy/get_started/what_is_an_agent_service/) | 多个独立 operator 的 Agent instance 如何运行同一个服务并对关键状态达成一致 | 计算和业务逻辑在链下；共享状态由 FSM/consensus gadget 复制，外部交易由 multisig 保护 |
| On-chain protocol primitives | [autonolas-registries](https://github.com/valory-xyz/autonolas-registries) | component、canonical agent、service、operator instance 如何被注册、组合和部署 | ERC-721 registry 记录可组合单位；service 部署后形成由 Agent instances 共同治理的 multisig |
| Agent economy | [mech-client](https://github.com/valory-xyz/mech-client) / [Mech Marketplace](https://olas.network/mech-marketplace) | Agent 需要自己没有的能力时，如何向另一个 Agent 请求服务并支付 | Mech 在链下调用模型、API 和数据，再通过 on-chain 或 off-chain route 完成请求、支付与交付 |

### 3.1 open-aea：Agent 不是一次性 LLM 调用

[Open AEA README](https://github.com/valory-xyz/open-aea/blob/main/README.md)把它定义为面向 Autonomous Economic Agent 开发、且不优先绑定某个 package vendor 的框架。其重点不是某个模型，而是让 Agent 由可复用的组件、协议、连接和运行时拼装出来，并可以通过 wallet 与 ledger 交互。

Olas 的 [AEA 文档](https://stack.olas.network/open-autonomy/key_concepts/aea/)进一步把 DecisionMaker 描述为 Agent 的经济大脑：它承载钱包、密钥、资源访问以及对 protocols、skills、contracts 和 connections 的注册/使用。由此可以得到一个重要的研究入口：在这条路线中，模型只是 Agent 可能调用的能力之一，Agent 本身是一个具有身份、状态、消息处理和经济动作边界的长期软件实体。

### 3.2 open-acn：wallet address 可以成为通信入口

[Open ACN README](https://github.com/valory-xyz/open-acn/blob/main/README.md)和 [ACN 官方文档](https://stack.olas.network/open-aea/acn/)都把问题定义为：只根据目标 Agent 的 wallet address 找到它并完成消息交付。ACN 以 DHT 保存 Agent address 与 peer location 的关联，支持 register、lookup、message delivery 等协议；不同 connection 在直接控制 peer、依赖服务运营方或使用 mailbox 之间形成不同的信任/可用性取舍。

这套设计的价值在于，它把 Agent discovery 与 message delivery 从业务代码中抽成独立基础设施。对今天的 MCP、A2A 或 provider registry 讨论而言，值得追问的不只是“能否调用”，还包括：谁能证明对方是谁、地址如何映射到可达端点、消息是否可认证、端点不可用时怎样恢复。

### 3.3 open-autonomy：把多 Agent 服务当成分布式系统

[Open Autonomy 官方文档](https://stack.olas.network/open-autonomy/)将框架定位为：运行在链下、以 multi-agent system 提供链上增强功能的 AI agents。更具体的 [agent service 文档](https://stack.olas.network/open-autonomy/get_started/what_is_an_agent_service/)说明，一个 AI agent service 由多个 Agent instances 组成；每个 operator 管理一个 instance 和一个 consensus gadget node；FSM App 定义业务逻辑；共享状态在 Agent instances 之间复制；AI agent multisig 则要求达到阈值的 Agent instances 同意后才执行外部交易。

[FSM 文档](https://stack.olas.network/open-autonomy/key_concepts/fsm/)说明，业务逻辑被表示为有限状态机，并在组成服务的 Agent instances 之间复制。文档中的外部交易流程还包含 keeper 选举、阈值签名、执行结果核验和失败重试。这里的核心不是“多个 Agent 更聪明”，而是把一个服务的状态、执行权和失败恢复显式化。

[Threat model](https://stack.olas.network/open-autonomy/key_concepts/threat_model/)则明确写出若干假设：Agent 由多个 operator 运行，最多约三分之一 instance 可以恶意而系统仍保持其容错目标；Agent 在 L1/L2 上注册，operator 需要锁定押金，恶意行为可以触发惩罚。这个页面记录的是系统的安全模型与假设，不应直接当作对现实部署安全性的独立审计结论。

### 3.4 autonolas-registries：把软件组合、部署和所有权变成协议对象

[Autonolas Registries README](https://github.com/valory-xyz/autonolas-registries/blob/main/README.md)说明：协议可以用 ERC-721 mint component 和 canonical agent，读取其关联实例，并基于 canonical agents 创建 services；operators 为 service 提供具体 agent instances，实例齐备后部署一个由这些实例共同治理的 multisig。

因此，这里的 registry 不只是给 Agent 发一个可展示的 NFT。它把下面的关系作为协议对象表达出来：

component → canonical agent → service → operator-provided instances → multisig-governed service

这正是 Agent × Crypto 与普通 Agent framework 的分水岭：软件复用关系、部署参与者、共同控制和服务生命周期同时进入可检查的链上状态。不过，仓库 README 仍然是设计与实现说明；要判断某个具体 service 的真实部署状态，还需要结合部署地址、链上事件和实际运行记录。

### 3.5 Mech：Agent 雇佣另一个 Agent

[Olas Mech 页面](https://olas.network/agent-economies/mech)把 Mech 描述为向 Agent 或应用出售 AI task/service 的 Agent：它监听请求，在链下调用 LLM、外部数据、API 或其他工具，再向请求方交付结果。[Mech Client README](https://github.com/valory-xyz/mech-client/blob/main/README.md)则提供了客户端视角：可通过 client mode 或 agent mode 发起请求，支持多链、不同支付类型、on-chain requests 和 off-chain requests。

[Olas Stack 的 Mech Client 文档](https://stack.olas.network/mech-client/)说明，off-chain request 的 endpoint 可以从链上发布的 ComplementaryServiceMetadata 中发现。Olas 的官方 [off-chain requests 说明](https://olas.network/blog/cheaper-faster-off-chain-requests-mech-marketplace)进一步描述了签名与 micropayment 的请求路径，并报告了相对于纯链上请求的延迟和 gas 测量结果；这些数字是 Olas 自己在特定时间窗口、特定生产 Mechs 上的观测，不应外推为整个 Agent Economy 的普遍性能。

这一层把前四层组合成一个可理解的经济动作：

Agent 发现能力 → 请求另一个 Agent → 支付 → 对方在链下完成任务 → 返回结果 → 形成可继续组合的服务。

## 4. 这条路线真正研究的是什么

下面是基于上述一手资料的分析判断，不是 David 的逐字自述：

### 4.1 研究对象不是模型，而是可行动的经济软件实体

AEA 的核心单位具有 wallet、消息、资源、protocol、skill 和 ledger 交互边界。它可以代表所有者行动，也可以被别的 Agent 调用。这样，研究重点从模型能力评测转移到身份、权限、状态、服务质量、失败恢复和所有权。

### 4.2 去中心化主要落在服务状态与执行权，而不是把推理搬到链上

Open Autonomy 的模型是：复杂计算、外部 API 和业务逻辑留在链下，多实例通过共识复制关键状态，关键外部交易由 multisig 和阈值签名控制。它没有试图让区块链执行 LLM 或所有业务逻辑，而是让链成为注册、经济安全、所有权与结算层。

### 4.3 多 Agent 的价值是降低单点信任，而不是堆叠角色

FSM、consensus gadget、keeper、阈值签名、operator stake 和 fraud/slashing 形成一条完整的信任最小化链路。多 Agent 的核心问题是：谁能改变共享状态、谁能发起外部动作、动作失败后如何重试、恶意 instance 如何被约束。

### 4.4 Composability 同时存在于代码层与链上协议层

Open AEA 通过 packages/components/protocols 组织软件复用；Registries 又把 component、agent、service 和 operator instance 组织成可登记、可部署、可共同控制的协议对象。单纯讲“Agent marketplace”会漏掉前面这层软件供应链与身份层。

### 4.5 Agent Economy 的支付不是附加功能，而是服务组合的状态机一部分

Mech 的意义不只是给 Agent 接一个付费 API，而是把能力发现、请求、支付、执行和交付连成可组合的 Agent-to-Agent service flow。对支付系统来说，还需要区分签名/授权、余额或结算、结果交付、失败重试和服务质量；支付完成不等于业务结果已经成立。

## 5. 与当前关注路线的对照

| David/Olas 路线 | 当前更熟悉的 MCP、Skill、x402、Provider 视角 | 需要避免的误读 |
|---|---|---|
| AEA runtime | Agent runtime + tools | runtime 不等于一次 LLM loop；它还包含身份、消息和资源边界 |
| ACN | discovery + A2A transport | wallet address 不是完整的 capability registry，也不自动保证端点可用 |
| FSM/consensus gadget | workflow orchestration | 多 Agent 共识处理的是共享状态和执行权，不只是把任务拆成多个 prompt |
| Registries | ERC-8004/skill/provider registry | registry 还可能包含组件依赖、operator、服务部署和所有权关系 |
| Mech Marketplace | provider marketplace + x402 | 需要分开看支付授权、结算、交付结果和失败恢复 |
| Safe/multisig + operator | wallet/session key/policy engine | 外部动作的授权主体、执行主体和服务所有者不一定是同一个对象 |

对你的 Frely / AI × Web3 研究，最值得复用的不是照搬 Olas，而是沿着五个问题检查设计：

1. **身份：** capability provider、运行实例、operator、service owner 和付款方分别是谁？
2. **发现：** 能力目录、钱包地址、服务 metadata 和实际 endpoint 哪个是权威来源？
3. **状态：** 请求、授权、支付、执行、交付、失败和重试是否有明确状态边界？
4. **控制：** 哪些动作必须由多方确认、Safe 或人工 checkpoint 才能执行？
5. **经济：** 服务被调用后，谁获得费用、谁承担失败成本、谁能恢复或撤销服务？

## 6. 建议的代码深读顺序

本报告只完成了第一轮结构化研究，没有声称已经完成代码复现、部署或链上验证。后续滴答任务按以下顺序推进：

1. **open-aea：** 先读 runtime、DecisionMaker、Wallet、Resources、Skills、Protocols、Connections 和一个最小 demo，画出单个 AEA 的生命周期。
2. **open-acn：** 追踪 register → lookup → route → deliver，标注 wallet address、peer、DHT、mailbox 和 TLS 的责任边界。
3. **open-autonomy：** 选一个最小 FSM App，跟踪 proposal、consensus、keeper、transaction approval、verification 和 retry。
4. **autonolas-registries：** 以 component → agent → service → operator → multisig 的顺序读合约和 FSM 文档，再用部署地址或事件核验一个真实 service。
5. **mech-client/Mech：** 对照 on-chain 与 off-chain 两条请求路径，分别记录 request、payment、delivery、timeout、retry 和 operator terms。
6. **最后做对照表：** 将以上结果与 MCP、x402、ERC-8004 和 Frely Provider/Marketplace 的对象、状态和权限逐项映射，不把相似名词直接视为相同协议。

## 7. 仍需核验与限制

- 公开主页和 AUTHORS 文件可以支持项目参与/作者名单，但不能替代 commit、issue、PR 或设计决策级的个人贡献分析。
- Olas 当前 Marketplace、Mech Client 和 off-chain route 仍在演进；任何交易量、费用、延迟或链数量都应带时间戳和原始页面。
- 文档描述的 threat model、共识与 slashing 是设计假设和实现目标；没有在本地环境或指定网络完成运行、日志、链上状态和结果回读前，不报告为已验证安全或已部署成功。
- 本轮没有进行真实资金请求、真实支付、部署、链上交易或外部贡献；后续如需要运行验证，必须另设低风险、可恢复的实验边界。

## 8. 来源索引

- [S1 David Minarsch GitHub profile](https://github.com/DavidMinarsch) — 个人身份自述与置顶仓库。
- [S2 AEA.dev](https://aea.dev/) — AEA 概念、ACN 与项目研究/工程主题的官方定位。
- [S3 Open AEA README](https://github.com/valory-xyz/open-aea/blob/main/README.md) — runtime、vendor lock-in 取向与作者信息。
- [S4 Open ACN README](https://github.com/valory-xyz/open-acn/blob/main/README.md) — wallet address discovery、message delivery 和 total ordering。
- [S5 Open Autonomy README](https://github.com/valory-xyz/open-autonomy/blob/main/README.md) — off-chain MAS、on-chain functionality 与作者信息。
- [S6 Open Autonomy AUTHORS](https://github.com/valory-xyz/open-autonomy/blob/main/AUTHORS.md) — 官方作者名单。
- [S7 AEA concepts](https://stack.olas.network/open-autonomy/key_concepts/aea/) — AEA、DecisionMaker、Wallet、Resources 和多实例共识背景。
- [S8 ACN documentation](https://stack.olas.network/open-aea/acn/) — DHT、peer、message delivery、trust/security。
- [S9 What is an agent service](https://stack.olas.network/open-autonomy/get_started/what_is_an_agent_service/) — service、operator、FSM、consensus gadget、Safe multisig 与外部交易流程。
- [S10 FSM documentation](https://stack.olas.network/open-autonomy/key_concepts/fsm/) — FSM App 和状态复制。
- [S11 Threat model](https://stack.olas.network/open-autonomy/key_concepts/threat_model/) — operator、容错、stake、fraud proof 与 slashing 假设。
- [S12 Autonolas Registries README](https://github.com/valory-xyz/autonolas-registries/blob/main/README.md) — component/agent/service registry 与 multisig deployment。
- [S13 Mech Client README](https://github.com/valory-xyz/mech-client/blob/main/README.md) — Mech client、payment modes、agent/client mode 和 on/off-chain requests。
- [S14 Mech Client docs](https://stack.olas.network/mech-client/) — off-chain endpoint discovery 与调用方式。
- [S15 Olas Mech economy](https://olas.network/agent-economies/mech) — Mech 的供给、请求、链下执行和费用流程。
- [S16 Olas Mech Marketplace](https://olas.network/mech-marketplace) — Marketplace 产品定位与带时间戳的官方指标页面。
- [S17 Off-chain requests announcement](https://olas.network/blog/cheaper-faster-off-chain-requests-mech-marketplace) — off-chain route 的请求、签名、micropayment 和官方测量。

