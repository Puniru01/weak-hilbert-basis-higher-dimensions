# The weak Hilbert basis conjecture in higher dimensions

Puniru · 仓库 v1.1 · 2026-12-27 · 两篇研究预印稿，论文版本均为 v1.0

[新稿](papers/dimension-six/paper.pdf) · [前稿](papers/dimension-five/paper.pdf) · [版本记录](CHANGELOG.md)

## A finite reduction for the weak Hilbert basis conjecture in dimension six

[英文主稿 PDF](papers/dimension-six/paper.pdf) · [LaTeX](papers/dimension-six/paper.tex) · [中文证明附件](papers/dimension-six/proofs/README.md) · [核验与编译](verification/README.md) · [引用](CITATIONS.md)

设 U 是有六列的满列秩整矩阵，h 是锥 Ux ≥ 0 中不可分解的非零整点。弱猜想要求任意实行 c 的 |ch| 不超过 c 与 U 的五行所成行列式的最大绝对值。

> **定理 1**　若存在六维严格反例，就能选到一个反例，满足行数至多 38，h = e₆，末列元素介于 1 和 1999，前五列元素的绝对值至多 1002。

可以更换矩阵、原子和测试行。对选出的代表，可令测试行最后一个分量为 1，其余分量绝对值至多 1/2。对给定矩阵，原子条件可用有限枚举判定，测试条件可用有理线性规划判定。**尚未穷举这批矩阵，六维猜想仍未解决。** 五维的全范围结果见下方前稿。

### 与已有工作的关系

[Henk、Kuhlmann 和 Weismantel](https://arxiv.org/pdf/2110.02893#page=12) 的弱猜想表述使用在锥上非负的整数测试。在固定维数、行数不限时可以追加一行并取极限。此操作会改变行数，主稿单独证明 38 行的上界。[Kuhlmann 和 Xu 附录 A](https://arxiv.org/pdf/2611.14052) 中的反例针对更强的共形表示。这里使用[五维定理](https://github.com/Puniru01/weak-hilbert-basis-higher-dimensions/tree/v1.0/papers/dimension-five)降维，并用 [F49](papers/dimension-six/proofs/F49.md) 和 [F50](papers/dimension-six/proofs/F50.md) 给出容量上界。

### English summary

Any failure in dimension six admits a representative with at most 38 rows, atom e₆, last column in [1, 1999] and first five columns bounded in absolute value by 1002. This gives a finite decision problem. The resulting family has not been enumerated.

本稿的完整证明包括英文 PDF 和中文附件。推导、文献核对、内部复核与写作使用了 AI 辅助。尚未经过外部同行评审或形式化验证，文献比对不构成首创性认定。

---

## The weak Hilbert basis conjecture in dimension five

**五维弱 Hilbert 基猜想** · Puniru · 研究预印稿 v1.0 · 2026-12-27

[英文论文 PDF](papers/dimension-five/paper.pdf) · [LaTeX 源码](papers/dimension-five/paper.tex) · [取等例核验与编译](verification/README.md) · [引用](CITATIONS.md)

### 五维的行列式界

设 U 是有五列的满列秩整矩阵，行向量记为 u₁, …, uₘ。设 h 是锥 Ux ≥ 0 中不能写成两个非零整点之和的非零整点。定理 1 证明，对任意实数行向量 c 都有

> **|ch| ≤ M(U, c)**，其中 M(U, c) 是由 c 和 U 的任意四个不同行号的行组成的五阶行列式的绝对值最大值。

行数没有上限，允许有冗余约束，锥可以低维，列格可以不饱和。取五阶单位矩阵、第一坐标向量及其转置即可达到等号。

证明用删行后出现的整点拆分 h，再通过同时取整消去违反约束的情形。附录 A 证明拆分所需的几何估计。低维步骤使用[三维与四维论文 v1.0](https://github.com/Puniru01/weak-hilbert-basis-3d-4d/tree/v1.0)。

### 取等时，测试行必须是整数行吗？

定理 2 中，M(U, c) 在 d 维用 c 与 d−1 行定义。另要求 Uh 的每个分量都严格为正，并归一化到 ch = M(U, c) = 1。此时在一至四维，c 一定是整数行。五维出现了例外。

若五维的 c 含有非整数分量，则 3c 是本原整数行。经过行重排和整幺模换元，系统一定含有论文公式 (1) 的前九行，连同指定的 h 和 c。这个核心来自行和、列和都相等的三阶方阵。

| 公式 (1) 的系统 | 列格在其饱和格中的指数 | ch | M(U, c) |
|---|---:|---:|---:|
| 前九行 | 3 | 1 | 1 |
| 全部十行 | 1 | 1 | 1 |

所以即使列格饱和，归一化取等也允许非整数测试行。两个例子都满足主不等式。[精确检查程序](checks/check_E5.py)可独立核验表中实例。

### 与已有工作的关系

[Henk、Kuhlmann 和 Weismantel，第 4、12 页](https://arxiv.org/pdf/2110.02893v1#page=12)记载了约束条数至多比维数多一等情形，并对在锥上非负的整数测试提出弱猜想。在固定维数、允许任意行数时，可通过追加测试行、缩放和取极限得到本文表述。追加行会改变约束条数。

[Kuhlmann 和 Xu，第 4 页及附录 A](https://arxiv.org/pdf/2611.14052v1#page=4)给出强版本的反例。本文使用带正负号的余子式向量，其方向可以位于锥外。本文没有解决任意维数的一般猜想。

推导、文献核对、内部复核与写作使用了 AI 辅助。本文尚未经过外部同行评审或形式化验证，不主张已确认全球首创。

### English summary

In dimension five, every indecomposable integer point of a pointed rational cone lies in the convex hull of the signed cofactor vectors of its defining integral rows. There is no bound on the number of rows. When all inequalities are strict at the atom, a nonintegral test giving normalized equality forces a nine-row configuration from equal-line-sum tables. The ten-row example has saturated column lattice. Both proofs are analytic. The optional Python check concerns the examples. This AI-assisted preprint has not undergone external peer review or formal verification.
