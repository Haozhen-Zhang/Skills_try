# Chung Probability Skill · v1.0

以 Kai Lai Chung & Farid AitSahlia, *Elementary Probability Theory* 第四版为基础的概率论建模、推导和验算工作流。本版为综合验收后的工程稳定发布，不重新压缩数学知识。历史说明保存在 `routing/legacy-readme-v04.md`；所有原有数学内容、审计和测试记录保留。原教材 PDF 需另行提供。

## 1. 使用入口
- `SKILL.md`：数学执行规范与来源优先级。
- `routing/INDEX.md`：24 个主题的统一索引，含章节、定理 T、方法 M、推导文件、诊断 E、纠错 F 的关联。
- `routing/topics.json`：离线路由的机器可读映射；不等同于语义搜索或数学判断。
- `scripts/route.py`：输出检索计划（默认）或提取资料段落（`--bundle`）。原有分章文档是知识的唯一正文，不维护第二份独立公式库。

## 2. 在 ChatGPT 项目中使用（无需 Codex）
解压后上传原 PDF、SKILL.md、routing/INDEX.md、references/00-index.md、所需章节及相关方法/推导/定理/更正文件。按账户实际文件数量限制分批提供，保留文件名称；ZIP 本身并不等于安装 Skill，也不保证普通聊天能读取全部内部文件。若文件夹路径无法保留，按文件名定位；同名 index.md 等需带上相应路径说明。若暂时未提供某文件，应明确告知，不假装已经查阅。无需脚本即可按索引手动定位。

项目指令建议：
> 概率论问题优先读取 SKILL.md 和 routing/INDEX.md，按题意选择主题与深度，只检索相应章节、定理、方法和纠错规则。证明题必须保留关键推导与适用条件，资料冲突或精确引用时回查原书。区分原书、独立推导与拓展。不把数值检查当成证明或模型能力验证。

## 3. 本地或支持 Agent Skills 的环境
保留完整目录，按客户端的 Skill 安装文档配置，不直接覆盖未经备份的原 Skill。未实际测试原生安装、自动触发、工具权限。以下脚本仅需 Python 3 标准库：

```bash
python scripts/route.py --list-topics
python scripts/route.py --query "泊松过程的定义"
python scripts/route.py --query "推导多项分布协方差" --mode deep --bundle
python scripts/route.py --topic markov --mode source --bundle
python scripts/route.py --topic variance --topic multinomial --mode deep --bundle
```

模式 quick（简单概念）、standard（一般问题）、deep（证明与复杂建模）、source（精确来源）；auto 自动选择。匹配不充分时改用显式主题，缺少必要知识时追加主题或原文。source 只定位原书，不自动核验 PDF。可手动读取 `methods/v03/worked-transfer.md` 的相关案例及 `methods/dependencies.md` 的先修。生成资料包并不自动执行模型推理。

## 4. 本地测试
```bash
python scripts/release_verify.py --regression
python scripts/verify.py
python scripts/audit_verify.py
python scripts/v03_verify.py
python scripts/v04_verify.py
```
旧版符号测试需要 SymPy（测试环境 1.14.0），其他脚本只用标准库。统一验收器在临时目录运行历史测试，避免覆盖历史指标。`tests/v05-routing-metrics.csv` 是导航测试的 UTF-8 字节数对比，非模型 token、时延或解题正确率。实际记录见 `AUDIT-v05.md`。

## 5. 维护与限制
新增知识应修改原始分章/定理/推导文件，更新主题映射及测试；不要在导航文件中复制公式导致两处不一致。主题映射和人工索引需同步。原书 410 页的逐页公式证明审计仍未完成，保留 v0.2–v0.4 的报告。用户选择跳过 v0.4.1 独立模型对照实验与 v0.4.2 真实错误修复；本轮不声称完成它们。独立 Benchmark 仍另行保管；不得向被测模型泄漏评分答案。正式测试需另设环境。本版达到本地工程验收标准，不表示全书已逐页核验或模型能力已实证提升。参见 `RELEASE.md` 和 `AUDIT-v10.md`。

## 6. 发布完整性
`python scripts/release_verify.py` 校验清单、结构及路由；加 `--regression` 运行旧版数学与路由回归；加 `--source "/path/to/01 Kailai Chung.pdf"` 校验原书 SHA-256。不要直接修改正式版后继续使用旧清单；修改请另存版本。`INSTALL.md` 提供不同环境的操作说明。
