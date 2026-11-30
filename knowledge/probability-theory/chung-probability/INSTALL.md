# v1.0 使用与安装指南

## 普通 ChatGPT 项目（无需 Codex）
1. 解压 ZIP。保留原 PDF，上传 `SKILL.md`、`routing/INDEX.md`、`references/00-index.md`，再按需要添加章节、推导、定理、方法、纠错文件。文件数量以实际界面限制为准。普通项目上传 ZIP 并不等于原生安装。若项目中没有完整目录，使用文件名与路径说明消除歧义。
2. 项目指令（可复制）：

> 概率论、随机过程与教材数学金融问题使用 Chung Probability Skill v1.0。先读 SKILL.md 与 routing/INDEX.md；选择主题和 quick/standard/deep/source 深度；证明题保留假设和关键推导，精确引用回查原书页图。按需读取定理、方法、纠错规则，资料缺失时如实说明。不要在正常解题中默认读取测试答案。区分教材内容与数学补充。

3. 可显式请求：“使用 Chung Probability Skill v1.0，按 deep 模式从指示变量推导多项分布协方差。”若脚本不可运行，手动按索引查找即可。不要将多个版本同时作为激活指令。

## 支持 Agent Skills 的环境 / Codex
完整保留 `chung-probability/` 目录（目录名与 SKILL.md 的 name 一致），按客户端当前文档指定的 Skill 目录放置；先备份旧版，仅启用一个版本。使用客户端的 Skill 列表确认能发现 `chung-probability`，再显式请求使用它。不同客户端版本的目录与发现方式可能变化，不在本机擅自安装。官方资料：https://developers.openai.com/plugins/concepts/skills 和 https://developers.openai.com/api/docs/guides/tools-skills 。本轮仅本地静态格式检查，不是原生客户端安装或官方平台验证。

## Mac 本地检索（Python 3）
进入解压后的 chung-probability 目录：

```bash
python3 scripts/route.py --list-topics
python3 scripts/route.py --query "推导多项分布协方差" --mode deep --bundle
python3 scripts/release_verify.py
python3 scripts/release_verify.py --regression --source "/path/to/01 Kailai Chung.pdf"
```

检索只需标准库；全量回归需 SymPy（测试版本 1.14.0），可在独立 Conda 环境中自行安装。验收不需要 API 密钥、网络或 GPU；没有 SymPy 时全回归会明确失败而非假报通过。原 PDF 单独保留，source 模式的索引不能替代实际阅读。

## 迁移测试
先问简单概念，再问完整推导和原书引用，核对是否实际读取文件。脚本通过不代表 AI 一定调用成功。正式独立评估应另设环境并隔离题库答案；本版没有实测原生触发。
