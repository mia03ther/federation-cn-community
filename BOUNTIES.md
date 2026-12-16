# 社区内容悬赏（Bounties）

> 仅征集协议机制、代码实现、学术精读与工程实操内容，不涉及代币交易、投资建议或收益测算。

所有悬赏与 [HackQuest Bittensor 中文社区](https://www.hackquest.io/zh-cn/my-community/Bittensor/Bittensor-%E4%B8%AD%E6%96%87%E7%A4%BE%E5%8C%BA) XP 积分体系打通（累计 `500+ XP` 解锁 `BT Explorer` 定制周边礼包，累计 `3000+ XP` 解锁 `BT Pioneer` 与子网实习/就业推荐，月度增量前 3 获「星级贡献者」曝光）。

同题首篇高质量合入 `main` 给顶格分；后续补充不同视角按常规档给分。

## 积分档位

| 投稿类型 | 目标目录 | 常规档 XP | 急缺首篇 XP | 对应 HackQuest 任务 | 验收要求 |
| :--- | :--- | :---: | :---: | :--- | :--- |
| 单期子网机制拆解 | [bittensor/subnets/](./bittensor/subnets/README.md) | `200` | **`300`** | `#7 撰写研报` | 套用 [subnets/TEMPLATE.md](./bittensor/subnets/TEMPLATE.md) 6 维度，标出核心评分源码路径、版本/Commit 与核验日期 |
| 专题机制研报 | [bittensor/reports/](./bittensor/reports/README.md) | `200–250` | **`300`** | `#7 撰写研报` | 原创 ≥1500 字，含链上数据或一手出处与合规边界声明 |
| 101 实操教程 / 机制图解 | [bittensor/101/](./bittensor/101/README.md) | `150–250` | **`250–300`** | `#9 原创实操教程` | 含实操截图或清晰机制图解；附公开录屏视频可评 `300` |
| 核心论文单篇精读 | [literature/notes/](./literature/README.md) | `150–200` | **`250`** | `#7 撰写研报` / `#4 学习笔记` | 按 [literature/TEMPLATE.md](./literature/TEMPLATE.md) 写全 5 段，含实验数据与对 Bittensor 启发（轻量笔记 `80–100`） |
| 矿工 / 开发者排障 FAQ | [bittensor/101/](./bittensor/101/README.md) 或 [camp/](./bittensor/camp/README.md) | `50–80` | **`100`** | `#15 矿工排障 FAQ` | 真实报错日志 + 原因定位 + 已验证的解决命令 |
| 子网监控脚本 / 开源工具 | 外链 Repo + 本仓收录 | `150–250` | **`300`** | `#16 开源工具 / PR` | 可运行开源仓库与清晰 README |

## 急缺选题榜单

### 单子网机制拆解（首篇 `300 XP`）

当前仅收录 `SN116 Carbon`，优先补齐头部代表子网：

| 编号 | 选题 | 拆解重点 | 命名建议 | 状态 |
| :--- | :--- | :--- | :--- | :---: |
| `B-01` | `SN64 Chutes` | 无服务器推理调度、吞吐计量与输出抽检防作弊 | `bittensor/subnets/sn64-chutes.md` | 待认领 |
| `B-02` | `SN3 Templar` 或 `SN9 Macrocosmos (IOTA)` | 广域网分布式预训练的通信、验证与激励设计 | `bittensor/subnets/sn3-templar.md` / `sn9-iota.md` | 待认领 |
| `B-03` | `SN50 Synth` | CRPS 严格恰当评分规则如何评估多路径概率预测 | `bittensor/subnets/sn50-synth.md` | 待认领 |
| `B-04` | `SN13 Data Universe` | 去中心化数据采集的稀缺性加权与防刷机制 | `bittensor/subnets/sn13-data-universe.md` | 待认领 |
| `B-05` | `SN34 BitMind` 或 `SN56 Gradients` | 判别类 / 模型微调类子网的评分机制与商业化边界 | `bittensor/subnets/sn34-bitmind.md` / `sn56-gradients.md` | 待认领 |

### 核心论文单篇精读（首篇 `250 XP`）

[literature/README.md](./literature/README.md) 收录的 65 篇论文尚无中文单篇精读，优先拆解以下 4 篇（其余任意收录论文同样开放投稿）：

| 编号 | 对应文献 | 精读重点 | 命名建议 | 状态 |
| :--- | :--- | :--- | :--- | :---: |
| `B-06` | `P5-02` Lui & Sun (2025) — Bittensor Protocol Empirical Analysis | 链上质押集中度、奖励分布与权重复制博弈实证 | `literature/notes/2025-lui-bittensor-empirical.md` | 待认领 |
| `B-07` | `P1-01` / `P1-02` DiLoCo & OpenDiLoCo | 局部更新 + 外层 Nesterov 动量的低通信预训练原理与实测 | `literature/notes/2024-diloco-opendiloco.md` | 待认领 |
| `B-08` | `P5-09` TOPLOC | 局部敏感哈希在无信任大模型推理验证中的原理与开销 | `literature/notes/2025-toploc-verifiable-inference.md` | 待认领 |
| `B-09` | `P2-08` Verde & RepOps | 跨 GPU 浮点非确定性问题与逐比特二分委托验证 | `literature/notes/2025-verde-repops.md` | 待认领 |

### 101 原理图解与排障（首篇 `100–300 XP`）

| 编号 | 选题 | 内容重点 | 悬赏 XP | 命名建议 | 状态 |
| :--- | :--- | :--- | :---: | :--- | :---: |
| `B-10` | 白话 dTAO 机制 | 子网流动性池、Alpha 价格形成与排放分配算例 | `250–300` | `bittensor/101/dtao-plain-guide.md` | 待认领 |
| `B-11` | Commit-Reveal 与 Liquid Alpha 图解 | 验证者防抄权重原理、解密延迟与机制边界 | `250` | `bittensor/101/commit-reveal-and-liquid-alpha.md` | 待认领 |
| `B-12` | `btcli` 11.x 与矿工常见报错排障合集 | `InvalidIpAddress`、`SlippageTooHigh`、端口与代理、WSL 2 常见问题 | `100` | `bittensor/101/btcli-and-miner-faq.md` | 待认领 |

## 认领与领分流程

1. 避免撞车可先开一个标题为 `[Claim] B-XX 题目` 的简短 Issue；7 天无 PR 进展自动释放给其他贡献者。也可以直接 Fork 提 PR。
2. 按 [CONTRIBUTING.md](./CONTRIBUTING.md) 完成命名与来源核验，同步在对应目录的 `README.md` 表格挂上链接，通过自动检查后等待合入 `main`。
3. PR 合入后，凭已合并的 PR 链接到 [HackQuest Bittensor 中文社区](https://www.hackquest.io/zh-cn/my-community/Bittensor/Bittensor-%E4%B8%AD%E6%96%87%E7%A4%BE%E5%8C%BA) 对应任务栏提交，核验后计入当月 XP。
