# Bittensor 子网机制拆解

> **研究边界声明**：本栏目以具体子网为研究案例，聚焦博弈逻辑、激励机制、行为分析与竞争规则研究；**不涉及代币交易指导、投资推荐或投资收益测算**。

## 栏目定位

用清晰准确的工程与机制语言拆解 Bittensor 具体子网背后的激励设计，帮助社区成员理解去中心化 AI 网络如何通过经济规则组织生产、验证与协作，为开发者和研究者积累可复用的机制设计案例库。

以具体案例为主线，在真实子网场景中引入相关概念，不重复 [Bittensor 101](../101/README.md) 已覆盖的基础入门内容。

## 单期拆解框架

每篇子网拆解文章遵循「6 维度主干 + 扩展资料」结构，完整写作模板见 [TEMPLATE.md](./TEMPLATE.md)：

| 编号 | 拆解维度 | 核心问题 |
| :---: | :--- | :--- |
| 01 | 业务场景 | 这个子网在做什么？试图解决什么问题，任务的输入和产出是什么？ |
| 02 | 参与主体 | 有哪些参与者？Miner、Validator、Subnet Owner 各自的角色、利益诉求、资源与约束是什么？ |
| 03 | 激励规则 | Miner 如何竞争，Validator 如何评价产出？子网评分规则与协议层奖励分配机制如何衔接？ |
| 04 | 行为分析 | 激励规则如何影响参与者行为？从 Miner、Validator 等主体视角分析不同激励条件下的策略选择。 |
| 05 | 机制检验 | 参与者利益是否与系统目标一致？可能出现哪些激励错配、刷分、权重复制或串谋问题？现有机制如何应对？（区分已观察到的问题与潜在风险） |
| 06 | 商业价值 | 子网产出具有哪些实际应用价值？潜在用户和需求是什么？目前有哪些商业化探索与经济可持续性边界？ |

**扩展资料**（面向技术与科研读者）：列出官方文档、GitHub 仓库、核心评分及激励逻辑的源码文件路径、对应代码版本或 Commit、相关理论论文及研究核验日期。

## 优先选题方向

优先选择机制有代表性、源码与公开文档相对完整的子网，逐步覆盖以下场景与机制类型：

- **业务场景**：模型训练、算力与推理、数据生产、预测决策、Agent 与具身智能、DeSci 科学计算
- **机制重点**：竞赛奖励、概率评分（如 CRPS）、稀缺性激励、抽样验证、信息隐藏、反串谋与抗女巫设计

## 已收录子网案例

> 欢迎继续提交子网机制拆解 PR：复制 [TEMPLATE.md](./TEMPLATE.md) 到 `bittensor/subnets/sn<编号>-<子网名>.md`（例如 `sn64-chutes.md`），撰写完成后在下表新增一行即可。协作规范见 [CONTRIBUTING.md](../../CONTRIBUTING.md)。

| NetUID | 子网名称 | 场景分类 | 关键机制特征 | 拆解文章 | 研究日期 |
| :---: | :--- | :--- | :--- | :--- | :--- |
| `SN116` | Carbon | DeSci / 物理 AI | 物理实验证据层、外推可信边界评估与七步验证闭环 | [sn116-carbon.md](./sn116-carbon.md) | `2026-10-13` |

### 跨子网与跨平台微观对比研究

- [DeAI 平台与子网微观研究全景：Bittensor 六大子网赛道 vs 非 Bittensor 十大平台](./platform-and-subnets-landscape.md)（横向对比 Bittensor 核心子网与独立 DeAI 平台的激励机制、验证算法与实测指标）
- [有实际产出的 Bittensor 子网清单](./subnets-with-live-products.md)（按可访问产品、API 与文档证据筛选的 15 个子网排查对照表）

## 研究参考资料

以下公开资料可供拆解时参考，具体案例分析仍须以对应子网的官方文档与实际源码版本为第一手依据（链接核验日期：`2026-12-15`）：

| 编号 | 资料名称 | 说明 | 链接 |
| :---: | :--- | :--- | :--- |
| 01 | Learn Bittensor — Yuma Consensus | 官方概念文档，讲解权重剪裁、验证者信任度与共识奖励分配 | [learnbittensor.org](https://learnbittensor.org/concepts/scoring-rewards/yuma-consensus) |
| 02 | Bittensor Developer Docs | 官方开发者文档，覆盖子网激励机制、矿工与验证者开发规范 | [bittensor.com/docs](https://www.bittensor.com/docs) |
| 03 | OpenTensor BITs | Bittensor 协议改进提案库，含 Dynamic TAO 等底层经济机制规范 | [github.com/opentensor/bits](https://github.com/opentensor/bits) |
| 04 | Bittensor Subnet Template | 官方子网参考实现模板，对照理解 Axon/Synapse 与评分设权流程 | [github.com/RaoFoundation/bittensor-subnet-template](https://github.com/RaoFoundation/bittensor-subnet-template) |
| 05 | Lui & Sun (2025) — Bittensor Protocol Empirical Analysis | MARBLE 2025 学术论文，基于链上数据实证分析奖励集中度、质押分布与权重复制问题 | [arXiv:2507.02951](https://arxiv.org/abs/2507.02951) |
| 06 | 社区去中心化 AI 学术文献库 | 同行预测、博弈论机制设计与子网专题论文汇总 | [literature/README.md](../../literature/README.md) |
