# Bittensor 101 中文学习路径

本路径面向希望系统理解 Bittensor 协议规则并动手跑通开发闭环的开发者与研究者，按「概念与协议 → 链上观察 → 动手实操 → 机制深挖」四个阶段组织，直接衔接社区已公开的课程与实操代码包。

> 链接核验日期：`2026-12-15`。

---

## 阶段一：协议概念与核心机制

先建立对协议层与子网层分工的基本认知，重点理解「子网定义任务 → 矿工交付产出 → 验证者打分提交权重 → 协议汇总并分配激励」的核心闭环。

- **协议基础资料**
  - [Bittensor 白皮书](https://bittensor.com/whitepaper)（历史设计背景，现行机制以官方文档与链上规则为准）
  - [Learn Bittensor](https://learnbittensor.org/) 与 [Yuma 共识概念文档](https://learnbittensor.org/concepts/scoring-rewards/yuma-consensus)
  - [OpenTensor BITs 协议改进提案仓库](https://github.com/opentensor/bits)（包含 Dynamic TAO 等协议规范）
- **社区中文核心解读**
  - [白话 Yuma 共识：去中心化 AI 网络的博弈与分钱法则](./yuma-consensus-plain-guide.md)（图文结合拆解中位数截断与 Bonds 机制）
  - [Yuma 共识官方文档中文版](./yuma-consensus-docs-zh.md)（协议公式与机制完整对照译文）
- **高频术语速查**

| 术语 | 含义说明 |
| :--- | :--- |
| `netuid` | 子网编号（Network UID），用于在链上唯一标识一个子网 |
| `UID` | 节点在特定子网内的槽位编号 |
| `coldkey` | 主资产与质押管理密钥，建议离线或安全保管 |
| `hotkey` | 矿工与验证者日常运行和签名交互使用的操作密钥 |
| `Miner` | 子网内的生产者角色，接入模型、算法或算力并响应任务请求 |
| `Validator` | 子网内的评估者角色，向矿工发题、评估产出质量并将权重提交上链 |
| `Subnet Owner` | 子网创建与机制设计方，定义任务接口、评分逻辑与激励规则 |
| `dTAO` | Dynamic TAO 机制，引入子网独立定价池以按市场需求分配网络排放 |

---

## 阶段二：链上数据与生态观察

动手写代码前，先通过链上浏览器熟悉真实子网的活跃度、验证者分布与矿工状态。

- [Taostats 区块浏览器](https://taostats.io)：查看全网状态、账户与交易记录
- [Taostats 子网列表](https://taostats.io/subnets)：对比不同子网的排放占比、注册门槛与活跃度
- [Taostats 验证者视图](https://taostats.io/validators)：观察质押分布与验证者权重表现
- [TaoMarketCap](https://taomarketcap.com/)：子网生态信息检索入口
- [Bittensor 官方开发者文档](https://www.bittensor.com/docs)：查阅最新 CLI、SDK 与子网机制说明

---

## 阶段三：从零动手实操

结合互动课程、视频讲解与本地教学链脚手架，从读懂底层规则到跑通矿工与验证者完整闭环。

- **在线互动课程**
  - [HackQuest Bittensor Learning Track](https://www.hackquest.io/zh-cn/learning-track/Bittensor)：面向零基础学习者的交互式入门课程
- **Bittensor 101 中文视频课**

| 课节 | 链接 | 建议关注主题 |
| :--- | :--- | :--- |
| 第 01 课 | [BITTENSOR_101_COURSE 01](https://www.bilibili.com/video/BV1dPh76HE7c/) | Bittensor 网络定位与基础架构 |
| 第 02 课 | [BITTENSOR_101_COURSE 02](https://www.bilibili.com/video/BV1nHpq6AESn/) | 钱包体系与密钥安全概念 |
| 第 03 课 | [BITTENSOR_101_COURSE 03](https://www.bilibili.com/video/BV1sKWt6jESr/) | 子网生态与链上数据解读 |
| 第 06 课 | [BITTENSOR_101_COURSE 06](https://www.bilibili.com/video/BV14MWu6wErj/) | 典型 AI 子网运行方式 |
| 第 08 课 | [BITTENSOR_101_COURSE 08](https://www.bilibili.com/video/BV1x3Wu6FE8j/) | 验证者评估与评分逻辑 |

- **本地链与子网实操代码**
  - [moonshotcommons/bittensor-camp-kit](https://github.com/moonshotcommons/bittensor-camp-kit)：中文社区实战代码包与实操手册
  - [官方本地开发指南](https://www.bittensor.com/docs/guides/local-development) · [官方矿工指南](https://www.bittensor.com/docs/guides/mining)
  - [RaoFoundation/bittensor](https://github.com/RaoFoundation/bittensor) · [RaoFoundation/bittensor-subnet-template](https://github.com/RaoFoundation/bittensor-subnet-template)

---

## 阶段四：进阶机制研究与源码阅读

跑通最小闭环后，建议从具体子网源码与学术实证研究切入，深入理解激励错配、反串谋与可验证计算问题：

- 阅读并参与共建 [Bittensor 子网机制拆解案例库](../subnets/README.md)
- 查阅 [去中心化 AI 学术文献库](../../literature/README.md)，重点关注 Bittensor 协议实证（`P5-01`–`P5-08`）及 Pillar 2 / Pillar 3 相关论文

---

## 补充与勘误

欢迎直接 Fork 仓库向 `bittensor/101/` 提交单篇概念笔记、矿工排障 FAQ 或文档链接勘误 PR，并在本页合适阶段挂出入口。协作规范见 [CONTRIBUTING.md](../../CONTRIBUTING.md)。
