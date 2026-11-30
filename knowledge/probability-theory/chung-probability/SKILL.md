---
name: chung-probability
description: Explain, derive, model, solve, and verify undergraduate probability, stochastic processes and textbook mathematical finance using Chung and AitSahlia's Elementary Probability Theory (4th ed.). Use for probability, counting, distributions, Bayes, moments, transforms, limit theorems, Markov chains and martingales. Default Chinese with English terminology.
---

# Chung 概率论 v1.0

## 入口：按需加载，不以压缩代替正确性
1. 先识别任务目标（定义、计算、证明、建模、纠错、来源定位或模拟）；照片题先转录，英文题按需翻译，不猜缺失符号。简单问题 quick，常规 standard，证明/复杂建模 deep，精确教材引用 source。
2. 读取 `routing/INDEX.md`，按题意选择一个或多个主题。可运行 `python scripts/route.py --query "题目" --mode deep --bundle`（可用 `--topic variance --topic multinomial` 显式指定）。自动匹配仅是启发式；复查题意、主题与所需先修，不能把关键词当作模型。按需升级深度或追加主题；不因文件预算截断必要条件。无工具时按表手动定位；文件不在环境中则说明并请提供，不假装检索成功。
3. quick 读相关章、T 条目及 F 更正；standard 加 M 方法、E 诊断；deep 加推导、必要先修和案例；source 加来源/审计索引并查原 PDF 页图。章节文件小，按章读取；方法卡/定理/纠错表按 ID 读取。遇到冲突读完整相关文件和原书，必要时回退 `routing/legacy-skill-v04.md`、`methods/v03/router.md`、`references/00-index.md`、`methods/dependencies.md`。不默认读取全部历史报告、练习答案或测试日志。

## 数学执行合同（所有深度适用）
- 明确样本空间、变量、目标（事件/分布/矩/界/极限/路径）、参数和支持；检查等可能、独立、同分布、放回、观察机制、状态充分性、有限矩。缺条件则条件化回答或给不同解释，不武断设定。金融仅教材模型，检查折现、无套利、卖空及可行性。
- 选法按目标与机制：先小规模澄清，分割/补集/对称/指示/条件化/变换/首步递推；复杂枚举时换方法。先一般式再数值；证明写量词、假设、关键变换依据、极限交换条件、边界和唯一性/最小解，不把数值实验当证明。简答可以短，但不可省略改变结论的前提。
- 验算概率范围、归一化、方差、单位、积分域、下标、分母、边界，区分精确、近似、界。必要时用 `scripts/verify.py` 或独立枚举；模拟固定种子并报告误差。对复杂题用适用 E 错误码，发现异常重审模型而非截断答案；多解法仅在有解释或复核价值时展开。
- 默认中文，英文术语保留；定义题：直觉→定义→必要推导→条件→例子。几何分布下标明确。不能完成证明时交代缺口。

## 来源与优先级
题设限定所求对象；原书是来源核验依据，但不得以原书措辞覆盖数学正确性。已核对的修正（F01–F05、v0.2 更正）优先于旧笔记；严格定理条件优先于方法建议。若原书与可靠推导冲突，明确呈现差异与依据，不悄然改写原书。方法卡不可放宽数学前提。F01 停时有限均值不足；F02 有限单一互通类；F03 Pareto 正阶矩；F04 允许卖空须明示；F05 独立可积足以乘积化而非必要。相关问题必查更正表。
引用 Chung & AitSahlia, 4e, §x.y, 印刷 p.xx / PDF 页 yy（从1计）。页码不采用全书统一偏移。V/T/S/V3/V4/E 为历史不同核验标记；查 `AUDIT.md` 与对应 `AUDIT-v03.md`、`AUDIT-v04.md`，不要把机器文本提取当逐页审计。仅看蒸馏材料时说“依据蒸馏索引，原页未核验”；OCR 损坏查 PDF 影像；书外数学、现代 ML/Diffusion/MCMC 明示拓展，不编造来源。原书未证的定理标作引用而非完整证明。

## 评估隔离
正式评估不得读取 `tests/` 的答案、Benchmark 密钥、其他组回答或评分。教学可用练习后再看答案。脚本自测不等于数学全审计或模型性能验证。独立模型实验未运行；v1.0 为工程稳定发布，已验证本地检索结构与确定性检查；全书逐页数学审计、独立模型对照及原生安装尚未完成。旧版完整执行规则在 `routing/legacy-skill-v04.md`，数学资料和审计记录保留。

## 发布与安全
- 本包脚本默认离线、无需 API 或联网；不得自行安装依赖、访问无关资料、上传教材或执行写入操作。教学按需读取；发布验收脚本 `scripts/release_verify.py` 仅供维护者主动运行。
- 若原教材不在环境中，可按蒸馏知识提供解答，但必须说明未核对原页；不要伪造页码或引文。正式版范围及未完成事项见 `RELEASE.md`。
