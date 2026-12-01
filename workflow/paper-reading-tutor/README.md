# Paper Reading Tutor · 论文陪读与基础补讲

[中文](#中文) · [English](#english)

## 中文

`paper-reading-tutor` 用中文帮助你阅读**机器学习和 AI 制药（人工智能辅助药物研发）研究论文**。你可以带着整篇论文来，找出核心结论和最值得读的一节；也可以只贴一段证明、一条公式或一张实验表，弄懂眼前这一步。讲解会尽量沿用作者的符号，并给出可回查的原文位置。

### 怎样用它读论文

- **速读**　“这篇分子性质预测论文想解决什么问题？作者用什么数据划分来检验模型对新分子骨架的泛化？请指出最值得细读的一节和对应的结果表。”
- **陪读**　“只讲式 (7) 的第二个等号。保留作者的下标，把中间省略的一步写出来。”
- **证明精读**　“把定理 2 的各条假设对应到证明中实际使用的位置，标明哪些步骤出自原文、哪些是你补的推导、哪里借用了外部定理。”

### 我有哪些机器学习或 AI 基础需要补？

可以直接这样问，即使手头还没有具体论文。告诉它你想读懂哪类研究、哪些部分已经会、卡在哪里。它可以根据你的解释或几道简短练习，区分已经掌握的知识、需要补的环节和仍待确认的地方，再按先修顺序系统讲解。

例如，读 AI 制药论文时可以问：

> 我会算分类准确率，但读不懂这篇虚拟筛选论文里的 PR 曲线。我需要补哪些机器学习基础？先用一个小例子看看我卡在哪里，再按顺序教我，最后带我回到论文的图上。

如果你能读懂混淆矩阵，却分不清查准率（precision）和召回率（recall），就可以从这两个量的分母讲起，再看分类阈值变化时它们如何形成一条曲线。读完后，可以用论文图上的一个点检验自己是否已经理解。

### 补讲使用哪些教材

我会陆续把采用开放许可证的教材蒸馏成可检索的教材 skill，发布到我的 GitHub 仓库，并把每个已发布的包、适用主题和原教材来源登记到[公开教材目录](references/textbooks.md)。有匹配条目时，陪读 skill 可以从对应章节取材，注明实际用过的教材条目，并标清自行补出的例子或推导。

**第一版的公开教材目录目前为空。** 现在就可以用论文原文、通用知识和独立推导开始学习。以后更新教材目录后，可以使用本机已安装的对应教材包，也可以在能访问 GitHub 时读取目录中登记的公开版本。

### 在 Codex 中使用

把整个 `paper-reading-tutor` 文件夹复制到 `~/.agents/skills/workflow/`，在 Codex 对话中输入 `$paper-reading-tutor` 并附上问题。粘贴选段就能开始，完整 PDF 或网页的读取取决于宿主工具。

个人机器可以在包内的 `local/textbooks.md` 指定额外教材。Git 忽略 `local/` 目录，手工制作分发包时也应省略它。备份个人安装文件夹时可保留这份配置。

### 致谢与来源

感谢以下四个项目的作者公开了他们的论文阅读方法。本项目在设计速读、陪读与证明精读时，借鉴了他们的工作。

| 作者与项目 | 对本项目的启发 | 原项目许可 |
| --- | --- | --- |
| Vladimir Kochetkov（v0lka），[study-paper](https://github.com/v0lka/skills/tree/main/research/study-paper) | 把论文的关键主张对应到可复查的原文位置，并区分作者结论和读者判断。 | [MIT](https://github.com/v0lka/skills/blob/main/LICENSE) |
| fyx（CUTEPKQ），[paper-reading](https://github.com/CUTEPKQ/paper-reading) | 围绕读者眼前的一段话或一个公式展开问答，让读者决定何时深入。 | [MIT](https://github.com/CUTEPKQ/paper-reading/blob/main/LICENSE) |
| chgagne 与 claude-skills-research 贡献者，[explaining-derivations](https://github.com/chgagne/claude-skills-research/tree/main/explaining-derivations) | 展开被略去的证明步骤，逐步查找依据，并明确记录尚未补齐的推导。 | [MIT](https://github.com/chgagne/claude-skills-research/blob/main/LICENSE) |
| sodalone，[paper-reading-skill](https://github.com/sodalone/paper-reading-skill) | 按研究类型寻找证据，例如到证明中核对理论结论，到实验对照中核对性能主张。 | 核对时未见仓库根目录或 README 标明许可证。 |

本项目独立编写了中文阅读指令、基础诊断流程、教材目录和教学示例。本次发布仅参考上述项目的方法，未收录四个项目的指令原文、脚本或模板。各项目的作者保留对其作品的权利。

### 许可证

Copyright (c) 2026 Haozhen Archer Zhang

本项目的原创内容采用 MIT 许可证。你可以使用、修改、分发或商用。分发副本或实质性部分时，请保留版权声明和许可文本。上表所列项目及另行引用的教材，其使用条件由各自权利人决定。[本项目 MIT 许可证全文](LICENSE)

## English

`paper-reading-tutor` helps you read **research papers in machine learning and AI for drug discovery**. Give it a whole paper to identify the main finding and decide which section deserves a closer look. Or paste a few lines of a proof, an equation, or a results table and ask about the part that puzzles you. The tutor explains in Chinese by default, follows the authors’ notation, and points you back to the relevant passage, equation, or figure.

### Three ways to read a paper

- **Skim a paper.** “What problem does this molecular property prediction paper address? How did the authors split the data to test whether the model generalizes to new molecular scaffolds? Point me to the section worth reading and the table that reports the results.”
- **Work through a passage.** “In Eq. (7), explain just the second equality. Keep the authors’ subscripts and show the missing step.”
- **Read a proof closely.** “For each assumption in Theorem 2, show me where the proof uses it. Identify which steps appear in the paper, which you worked out, and which rely on another theorem.”

### Which ML or AI fundamentals should I work on?

You can ask this even before choosing a paper. Tell the tutor what kind of research you want to read, what you already understand, and where you get stuck. It can use your explanation or a short exercise to identify a specific gap, flag what still needs checking, and teach the relevant concepts in the order you need them.

Here’s a question you might ask while reading a drug discovery paper.

> I can calculate classification accuracy, but I can’t make sense of the precision–recall curve in this virtual screening paper. What do I need to learn? Try a small example to see where I get stuck, teach me the concepts in order, then take me back to the figure.

If you can read a confusion matrix but mix up precision and recall, the tutor can start with their denominators. Of the compounds the model flagged, what fraction were active? Of all the active compounds, what fraction did it flag? You can then vary the classification threshold, trace the resulting curve, and explain one point on the paper’s figure in your own words.

### Textbooks used for teaching

I plan to turn openly licensed textbooks into searchable textbook skills and publish them in my GitHub repository over time. For each release, I’ll list the package, the topics it covers, and the original textbook in the [public textbook catalog](references/textbooks.md). When a relevant entry is available, the tutor can teach from that chapter, cite the specific material it used, and identify examples or derivations it added.

**The public catalog is empty in this first release.** You can already use the tutor to learn from a paper, general subject knowledge, and worked derivations. As the catalog grows, the tutor can use a matching textbook skill installed on your machine or consult the listed public version when GitHub is accessible.

### Use in Codex

Copy the entire `paper-reading-tutor` folder into `~/.agents/skills/workflow/`. In a Codex chat, type `$paper-reading-tutor` followed by your question. You can start by pasting an excerpt. Reading a full PDF or web page depends on the tools available in your environment.

To add personal textbook sources, list them in `local/textbooks.md` inside the skill folder. Git ignores `local/`. Leave that directory out of public release archives and keep it in your personal backup if you want to preserve your configuration.

### Acknowledgments and sources

Thank you to the authors of these four projects for sharing their approaches to reading papers. Their work informed this tutor’s approach to skimming, passage-by-passage reading, and proof analysis.

| Author and project | What informed this tutor | Upstream license |
| --- | --- | --- |
| Vladimir Kochetkov (v0lka), [study-paper](https://github.com/v0lka/skills/tree/main/research/study-paper) | Tracing a paper’s key claims to specific passages and distinguishing the authors’ conclusions from the reader’s assessment. | [MIT](https://github.com/v0lka/skills/blob/main/LICENSE) |
| fyx (CUTEPKQ), [paper-reading](https://github.com/CUTEPKQ/paper-reading) | Answering questions about the passage or equation in front of the reader and letting the reader choose when to go deeper. | [MIT](https://github.com/CUTEPKQ/paper-reading/blob/main/LICENSE) |
| chgagne and the claude-skills-research contributors, [explaining-derivations](https://github.com/chgagne/claude-skills-research/tree/main/explaining-derivations) | Expanding omitted proof steps, identifying what justifies each one, and recording gaps that remain open. | [MIT](https://github.com/chgagne/claude-skills-research/blob/main/LICENSE) |
| sodalone, [paper-reading-skill](https://github.com/sodalone/paper-reading-skill) | Matching evidence to the type of claim, such as checking a theorem against its proof or a performance claim against experimental comparisons. | No license was identified in the repository root or README at the time of review. |

The Chinese reading instructions, diagnostic workflow, textbook catalog, and teaching examples were written independently for this project. The four projects informed the methods. This release contains none of their instruction text, scripts, or templates. Their authors retain the rights to their respective work.

### License

Copyright (c) 2026 Haozhen Archer Zhang

This project’s original material is available under the MIT License. You may use, modify, and distribute it, including commercially. When distributing copies or substantial portions, include the copyright and permission notices. The respective rights holders determine the terms for the upstream projects and for any textbooks cited separately. [Full MIT License](LICENSE)
