# v1.0 单一检索入口（人工/AI 路由）

这是现有知识的导航层，不是新数学知识。根据题目目标和生成机制选主题；别用关键词替代建模。多主题取并集；仅用需要的章节、方法卡和定理条目。无法分类则查原始 `references/00-index.md`、`methods/v03/router.md`，不要猜。

编号：T 在 `theorems/registry.md`；M 在 `methods/v03/playbook.md`；E 在 `methods/v03/diagnostics.md`；F 在 `benchmark/v04/known-issues.md`。数字章对应 `references/chNN.md`，A1–A4 对应 `references/appendices.md` 的对应节（亦读末尾 v0.2 更正）。推导在 `derivations/<文件>.md`。所有路径以 Skill 根目录为基准。

| 主题 ID | 主题 | 章节 | 方法 | 定理 | 推导文件 | 错误码 | 更正 |
|---|---|---|---|---|---|---|---|
| sets | 集合与指示 | 01 | M01 | T01, T02 | foundations | E01, E02 | — |
| events | 事件概率与独立 | 01, 02 | M01, M02 | T01, T02 | foundations | E01, E02, E04 | — |
| count | 计数与分配 | 03 | M02, M03 | T03 | foundations | E01, E02 | — |
| distribution | 随机变量与分布 | 04 | M08 | T04 | distributions | E05, E06, E08 | — |
| transform | 随机变量函数变换 | 04, 05 | M08, M09 | T04 | distributions | E05, E06 | — |
| binomial | Bernoulli、二项与抽样 | 02, 03, 04, 05 | M02, M05 | T03, T06 | foundations, distributions | E01, E02, E04 | — |
| bayes | 条件化与 Bayes | 05 | M04 | T05 | distributions | E03, E04 | — |
| polya | Pólya 与可交换性 | 05 | M05 | T06, T07 | distributions | E04 | — |
| expectation | 期望与指示变量 | 06 | M06, M07 | T08, T09 | moments | E07, E15 | F05 |
| variance | 方差与协方差 | 06 | M10 | T09, T10, T11 | moments | E04, E07, E15 | F05 |
| multinomial | 多项分布 | 06 | M06, M10 | T12 | moments | E04, E07 | — |
| generating | 概率变换 PGF/MGF/CF | 06 | M09 | T13 | moments | E08, E11, E15 | — |
| poisson | Poisson 分布与过程 | 07 | M07, M09, M11 | T14, T15 | limits | E09, E10 | — |
| normal | 正态分布与近似 | 07, A2 | M09, M11 | T16, T17 | limits | E09, E10 | — |
| lln | 大数定律与概率界 | 06, 07 | M10, M11, M12 | T19, T20, T21 | limits, moments | E10, E11, E15 | — |
| clt | 中心极限定理 | 06, 07 | M09, M12 | T13, T18 | limits, moments | E10, E11, E15 | — |
| walk | 随机游走与首达 | 08 | M07, M13, M14 | T22, T26 | processes | E13, E18 | — |
| markov | Markov 链与平稳 | 08 | M13, M14 | T22, T23, T24, T25, T26 | processes | E12, E13, E18 | F02 |
| martingale | 鞅与停止时刻 | 08, A3 | M15 | T23, T27 | appendices | E11, E14, E15 | F01 |
| measure | 可测性与 Borel 域 | 01, 02, 04, A1 | M01, M08 | T01, T04 | appendices, foundations | E05, E11, E17 | — |
| tails | Pareto 与稳定律 | 09, A4 | M11, M12 | T31 | appendices | E15 | F03 |
| portfolio | 组合优化 | 09 | M16 | T28 | finance | E15, E16 | F04 |
| option | 期权定价 | 10 | M16 | T29, T30 | finance | E16 | — |
| waiting | 等待时间与收集问题 | 04, 06, 07 | M07, M13 | T08, T14 | moments, limits, processes | E09, E13 | — |

## 深度选择
- quick：定义、直观、简单计算；章 + 定理条件 + 相关更正；若需推导立刻升级。
- standard（默认）：章 + 定理 + 方法卡 + 诊断；若数学中间步骤不足，追加推导。
- deep：standard + 推导、依赖图（按需）、必要时迁移案例；证明、跨章节、反例、严格极限优先。
- source：deep + 原书定位/审计记录；必须另行核验原 PDF 原页，脚本不读取 PDF。
- 不明确主题/超范围：返回导航而非伪造知识；例如 DDPM、score matching 仅能提供概率基础，明确原书未直接涵盖。

必要补充：检查任务的目标量、条件与支持集；有歧义则声明或分情况；不得为了缩短上下文省略关键条件。无脚本环境时直接按表打开资料，按 ID 或标题定位。脚本只辅助选择，不判断数学正确性。
