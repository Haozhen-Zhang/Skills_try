# 根据题意选入口

- 给了题号或题目片段，先查[题号 → 题干起页](../references/problems.md)。问某个表值或分位点，查[附录 A–H](../references/tables.md)。
- “两个样本有差异吗”先区分配对、独立、区组及比较目标。“下一次是多少”先区分平均响应、新个体和未来计数。[研究设计与解法](../methods/design.md)
- 均值精度、正态精度、区间尾概率、非同分布 CLT、秩检验题号和双因素表格均有原页复核记录。[已知更正](../references/corrections.md)
- 短答用表内的目标条目。完整解题同时读同章变式，遇到跨章任务串联相关条目，例如“后验下明天零故障”串联计数模型、共轭更新和后验预测。[Gamma 推导](../methods/gamma-update.md)

深入推导可直接查[正态样本的正交分解](../methods/derivations.md#normal)、[零成功时的比例区间](../methods/derivations.md#score)、[回归预测方差](../methods/derivations.md#prediction)和[含并列的秩检验枚举](../methods/derivations.md#ranks)。

| 问题信号（中英文） | 解题目标 | 教材印刷页 |
|---|---|---|
| 样本点 / 等可能 / 排列组合 / 至少一次 / inclusion–exclusion | [样本空间、事件与计数](../chapters/ch01.md#events) | 3–7、8–10 |
| 已知 / 检出 / 来源 / 全概率 / Bayes / 独立 | [条件化、独立与反向推断](../chapters/ch01.md#conditioning) | 7–8、14–17 |
| pmf / pdf / CDF / 原子 / 分布函数 / 边缘 | [质量、密度与累积分布](../chapters/ch02.md#cdf) | 34–41 |
| 平方 / 比值 / Jacobian / 卷积 / 面积 / 多对一 | [函数变换、卷积与几何概率](../chapters/ch02.md#transform) | 41–44、51–58、60–65 |
| 条件密度 / conditional distribution / 切片 | [给定观测的条件分布](../chapters/ch02.md#conditional-density) | 43–44、58–59 |
| 指示变量 / covariance / total variance / 条件期望 | [期望、协方差与条件矩](../chapters/ch03.md#moments) | 75–82、91–93 |
| mgf / characteristic function / 偏度 / 峰度 / 分位数 | [生成函数与描述量](../chapters/ch03.md#mgf) | 78–84、88–91 |
| Chebyshev / 切比雪夫 / 误差上界 / LLN / 依概率收敛 | [尾界与大数律](../chapters/ch03.md#bounds) | 83、93–94 |
| 二项 / Poisson / hypergeometric / multinomial / geometric / 连续性校正 | [选择计数模型与近似](../chapters/ch04.md#counts) | 108–113、117–118 |
| CLT / 正态近似 / 同方差 / 大样本 / Lindeberg | [正态化与中心极限定理](../chapters/ch04.md#clt) | 109–112、126–130 |
| uniform / Cauchy / gamma / beta / Weibull / 二元正态 | [连续模型、形状与尺度](../chapters/ch04.md#continuous) | 109–110、113–118、132–134、140–141 |
| 自由度 / 枢轴 / Student / Fisher / 尾分位数 | [卡方、t 与 F 的构造](../chapters/ch04.md#pivots) | 115–117、134–140 |
| 无放回 / finite population correction / 样本比例 / 标准误 | [抽样设计、标准误与有限总体修正](../chapters/ch05.md#sampling) | 153–157、163–170 |
| 分母 n / n−1 / S² / 样本方差 / t 分布 | [两种样本方差与抽样枢轴](../chapters/ch05.md#sample-var) | 157–160、171–175 |
| 组中值 / grouped data / frequency / 直方图 | [频数表、直方图与分组矩](../chapters/ch05.md#grouped) | 160–162、175–181 |
| MLE / 极大似然 / 无偏 / 有效 / 点估计 | [似然、偏差与效率](../chapters/ch06.md#mle) | 195、198–200、206–207 |
| 置信区间 / 覆盖率 / margin of error / proportion / 配对 | [均值、比例与两个样本的区间](../chapters/ch06.md#interval) | 195–197、200–204、207 |
| 方差置信限 / variance ratio / 倒置分位数 | [正态方差与方差比区间](../chapters/ch06.md#var-ci) | 197–198、204–206 |
| 显著性 / 一类错误 / power / OC 曲线 / 控制图 | [拒绝域、p 值、功效与控制图](../chapters/ch07.md#test) | 213–219、222–225、234–239 |
| pooled t / Welch / 两样本 / 同一对象前后 / 比例差 | [比较均值、比例与方差](../chapters/ch07.md#two-means) | 216–219、227–234 |
| goodness of fit / contingency table / Pearson / Yates / 期望频数 | [拟合优度、列联表与稀疏频数](../chapters/ch07.md#chisq) | 219–222、239–250 |
| least squares / 斜率 / 多元回归 / 正规方程 / 抛物线 | [直线、曲线与多元最小二乘](../chapters/ch08.md#fit) | 265–270、275–276、282–287 |
| prediction interval / 平均响应 / 新个体 / 斜率检验 | [斜率、平均响应与新个体预测](../chapters/ch08.md#reg-ci) | 269、273–274、297–298 |
| Pearson / R² / Fisher z / 相关和独立 / correlation | [相关、决定系数与条件均值](../chapters/ch08.md#association) | 270–274、289–299 |
| ANOVA / 多组均值 / within / between / 方差分析 | [单因素、组内误差与不等组大小](../chapters/ch09.md#anova) | 314–318、324–329 |
| randomized block / 双因素 / interaction / 拉丁方 / 每格一次 | [区组、重复与交互作用](../chapters/ch09.md#factorial) | 318–323、330–336 |
| sign test / 同一人前后 / 配对中位数 / 正差个数 | [配对差与符号检验](../chapters/ch10.md#sign) | 348–349、352–354 |
| Mann–Whitney U / Wilcoxon rank sum / Kruskal–Wallis H / 并列秩 | [独立样本秩和与多组秩检验](../chapters/ch10.md#rank) | 349–350、354–361 |
| runs test / 次序随机 / Spearman / 单调关系 / 游程 | [游程与秩相关](../chapters/ch10.md#runs) | 350–352、361–366 |
| prior / posterior / 共轭 / Gamma / Beta / 正态精度 / 11.17 | [先验、似然、共轭与非正规先验](../chapters/ch11.md#posterior) | 372–380、388–394 |
| loss / posterior odds / credible interval / Bayes factor / 风险 | [损失、可信区间、贝叶斯检验与因子](../chapters/ch11.md#bayes-action) | 380–385、394–401 |
| posterior predictive / beta-binomial / 下一批 / 预测分布 | [下一次观测与多次预测](../chapters/ch11.md#predict) | 386–388、401–405 |

按章节浏览、核对出版信息及查当前复核深度，请见[来源台账](../references/source-map.md)。若检索不到，查原书主题索引（印刷页 420–422）及已解题索引（423–424）。仍无相应章节时说明书外范围或补充所需的题设。软件使用者可读同目录的 [JSON 主题表](topics.json)，其中深度层级按需累加。
