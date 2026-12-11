---
title: 'Pomraning随机混合物输运理论（五）：非马尔可夫混合——交错更新与修正马尔可夫模型'
date: 2026-12-06
permalink: /posts/2026/06/pomraning-stochastic-mixtures-5/
categories: [随机介质与输运理论]
tags: [Pomraning, 更新过程, 非马尔可夫统计, 弦长分布]
series: Pomraning 随机混合物输运理论
series_no: 5
short: 非马尔可夫混合——交错更新与修正马尔可夫模型
---

# Pomraning随机混合物输运理论（五）：非马尔可夫混合——交错更新与修正马尔可夫模型

这是随机混合物输运理论系列的第五篇，进入原书第 5 章 Non-Markovian Mixtures。前四篇的全部推导站在同一条假定上，混合统计是马尔可夫的，弦长服从指数分布。本篇撤掉这条假定，把弦长分布从指数形状推广到一般形状，看前四篇的结论有多少能跟着走出来。原书 5.1 节是全章自带的摘要，内容并入本篇开头的导览。这一章在方法论上换血，两点都由放弃马尔可夫引起，底层方程从积分微分方程换成积分方程，随机框架从马尔可夫过程换成交错更新过程（alternating renewal process），场景回到时间无关、无散射、两种互不相溶流体（immiscible fluids）随机交错的二元混合。全章三条路线按节分配，5.2 节立更新方程（renewal equations），5.3 节给一类特殊统计，5.4 节提出修正马尔可夫模型；本篇覆盖原书第 5 章 5.1 至 5.4 全部四节。文中公式编号从 Eq. (5.1) 起保留原书编号，引用前几篇的公式按篇次随文注明，两相仍以 0 与 1 标记，系综平均记作 $$\langle \cdot \rangle$$。

## 一、本章的任务：指数弦长之外

马尔可夫统计的全部身份在第二篇已经压缩成一条，弦长服从指数分布，即 Eq. (2.61)（第二篇），指数的无记忆性撑起了后面两篇的全部推导。第三篇的主方程要求材料序列在给定转移概率下无记忆，联合马尔可夫过程的结构由此成立；第四篇的 LP 模型把两相耦合写成转移率语言下的得失项，渐近极限与重整化全部沿转移率展开。指数分布一旦换成别的形状，这些推导便失去合法性的源头。这样的替换有充分的物理理由，真实颗粒介质的弦长有天然的限制，颗粒尺寸有界，弦长不能超过颗粒直径；颗粒有典型尺度，弦长分布在零附近缺质量，第二篇篇末称之为硬核与上限。球系介质的例子在第二篇给过，单球弦长上限 2R，分布形状绝非指数，均值相同的分布可以形状各异，输运行为随之可辨。第 5 章的任务由此定下，为一般的弦长分布重做随机输运的闭合，检验前四篇的结论哪些能带出来、哪些带不出来。

方法论的两处更换都由放弃马尔可夫引起。头一处是底层方程从积分微分方程换成积分方程。马尔可夫世界里输运沿射线是初值问题，局域的微分演化配上无记忆转移恰好构成联合马尔可夫过程，第 3、4 章的全部机制都架在这个结构上；一般统计下材料序列可以携带任意长的记忆，局域演化不再闭合，积分方程没有这个包袱，给定段材料与段长就能把解显式写出，任意弦长分布原样进入系数。另一处是随机框架从马尔可夫过程换成交错更新过程，两种材料沿射线交替出现，每越过一个界面按各自的分布重新抽取下一段的长度，更新的动作在界面处发生，随机机制的名字由此而来。全章的主体分析在时间无关、无散射、二元混合的最简设定下进行，时间依赖与散射的推广随后补回。

三条路线的分工如下。5.2 节对无散射、定常问题立起四个耦合的积分更新方程，给出系综平均强度的描述；方法由 Vanderhaegen (1988) 引入输运理论，Levermore、Pomraning 与 Wong (1988) 随后讨论，两文都把方程直接写下而未附推导，Sanchez (1989) 与 Pomraning、Sanchez (1990) 后来补出推导，并澄清这组方程的严格地位，它只对无记忆统计（no-memory statistics）精确，对更一般的统计必须当作模型。5.3 节圈出一类特殊统计，更新方程在其中可以改写成与非随机输运方程同型的积分微分方程，非马尔可夫世界里可解的对照样板由此出现，含时间与散射的推广也在这条线上提出。5.4 节走另一条思路，不动更新框架，直接修改马尔可夫混合的输运描述，让马尔可夫方程组的形式继续运转，近似地覆盖非马尔可夫介质。第四篇篇末预告的三项议程与这三节一一对应，本篇按节依次兑现。

与前四篇的接口在第二节里全是现成的。点概率 $$p_i$$、界面条件概率 $$Q_i$$、体点条件概率 $$R_i$$ 在第二篇已经定义，即 Eqs. (2.25) 至 (2.29)（第二篇），它们与基本统计量 $$T_i (x, y)$$ 的关系也已建立，即 Eqs. (2.30)、(2.36) 与 (2.47)（第二篇），本章原样取用，弦长分布的一般形状经由 $$T_i$$ 一处进入方程。第三篇的精确解 Eq. (3.201)（第三篇）与第四篇 LP 模型的无散射形态充当马尔可夫对照的标尺，第二节末尾把指数分布代回更新方程，看它退化成什么。

## 二、交错更新方程

设定取沿 $$x$$ 方向的时间无关无散射输运，方程即第一篇的 Eq. (2.1)，原书写作

$$
\frac{d \psi (x)}{d x} + \sigma (x) \psi (x) = S (x) ,
\tag{5.1}
$$

$$\psi (x)$$ 是粒子密度的分布函数，即辐射的强度（specific intensity），$$\sigma (x)$$ 是碰撞吸收截面，$$S (x)$$ 是内部源。想象整条直线 $$- \infty < x < \infty$$ 统计地填充着材料 0 与 1 的交错段。每种材料指定截面 $$\sigma_i (x)$$ 与源 $$S_i (x)$$，二者非随机、空间依赖任意；Eq. (5.1) 中的 $$\sigma (x)$$ 与 $$S (x)$$ 因此是两态离散随机变量，在任一位置 $$x$$ 取两组值中的一组，$$\sigma_0 (x)$$、$$S_0 (x)$$ 或 $$\sigma_1 (x)$$、$$S_1 (x)$$。描述这条线的统计，全部信息挂在一个基本量上，第二篇的 Eq. (2.29) 在此重录为

$$
T_i (x, y) = \operatorname{Prob} \left\{ [x, y] \text{ in } i \right\} , \quad i = 0, 1 ,
\tag{5.2}
$$

闭区间 $$[x, y]$$ 完全由材料 $$i$$ 构成的概率。弦长分布偏离指数的全部形状信息，经由这一个函数进入下面的分析。

问题取在区间 $$0 \leq x \leq y$$ 上，边界条件随实现（realization）而定，

$$
\psi (0) = \left\{ \begin{array}{ll} \hat{\psi}_0 , & x = 0 \text{ is in material } 0 \\ \hat{\psi}_1 , & x = 0 \text{ is in material } 1 \end{array} \right. ,
\tag{5.3}
$$

$$\hat{\psi}_0$$ 与 $$\hat{\psi}_1$$ 是给定的非随机值。$$\psi (x)$$ 显然是随机变量，目标是它在 $$x = y$$ 处的系综平均（ensemble average）。这条更新理论的进路由 Vanderhaegen (1988) 首先建议，Levermore、Pomraning 与 Wong (1988) 随后讨论；两文的结果都是四个耦合的积分方程，后者还给出齐次统计下的简化形式，但方程都只是写下，没有给出推导。Sanchez (1989) 与 Pomraning、Sanchez (1990) 后来指出一个关键事实，这组方程一般只是一个模型，仅对某类受限的统计严格。本节按 Pomraning (1989) 的处理把推导补齐，严格性的条件在推导走完之后自然浮出。

推导需要三个概率。点概率

$$
p_i (y) = \operatorname{Prob} \left\{ y \text{ in } i \right\} ,
\tag{5.4}
$$

是线上位置 $$y$$ 处于材料 $$i$$ 的概率。界面条件的区间概率

$$
Q_i (x, y) = \operatorname{Prob} \left\{ [x, y] \text{ in } i \mid y \text{ in } i \text{ and } y + dy \text{ not in } i \right\} ,
\tag{5.5}
$$

是给定 $$y$$ 恰为材料 $$i$$ 段的右端点、整个区间 $$[x, y]$$ 仍全在 $$i$$ 中的概率。体点条件的区间概率

$$
R_i (x, y) = \operatorname{Prob} \left\{ [x, y] \text{ in } i \mid y \text{ in } i \right\} ,
\tag{5.6}
$$

是给定 $$y$$ 随机地落在材料 $$i$$ 内、整个区间全在 $$i$$ 中的概率。三个函数与 Eq. (5.2) 的关系第二篇已经建立，$$p_i (y) = T_i (y, y)$$ 即 Eq. (2.30)（第二篇），$$R_i$$ 由 $$T_i$$ 与端点概率之比表出即 Eq. (2.36)（第二篇），$$Q_i$$ 由 $$T_i$$ 的导数表出即 Eq. (2.47)（第二篇）。第二篇当时提醒过 $$Q_i$$ 与 $$R_i$$ 貌合神离，条件事件一个是界面、一个是段内体点，这个区分在下面第二对方程里显出分量。

再备一件非随机的工具。$$G_i [x, y; b]$$ 定义为 Eq. (5.1) 在整段 $$[x, y]$$ 为材料 $$i$$、$$x$$ 处取值 $$b$$ 的条件下 $$y$$ 处的解，由 Eq. (5.1) 直接积分得到

$$
G_i [x, y; b] = b \, e^{- \tau_i (x, y)} + \int_x^y d x' \, S_i (x') \, e^{- \tau_i (x', y)} ,
\tag{5.7}
$$

其中光学深度（optical depth）

$$
\tau_i (x, y) = \int_x^y d \xi \, \sigma_i (\xi) , \quad y \geq x ,
\tag{5.8}
$$

是材料 $$i$$ 的截面从 $$x$$ 到 $$y$$ 的线积分。逐项看 Eq. (5.7)，第一项是边界值 $$b$$ 经光学深度指数衰减后的直达部分，第二项把 $$[x, y]$$ 内每点 $$x'$$ 的源贡献各自衰减后累加。$$G_i$$ 是更新方程的传播核，给定段材料与段的长度，它把段头的强度沿段搬运到段尾。

推导从条件系综平均入手。定义 $$\bar{\psi}_i (x)$$ 为限制在 $$x$$ 是界面的实现子集上的平均强度，界面左侧是材料 $$i$$，右侧是另一种材料。现在考虑 $$y$$ 是界面的实现子集，材料 0 在左、材料 1 在右，求这个子集上的平均强度。子集内的全部实现按区间 $$0 \leq x \leq y$$ 的构成分成两类，A 类是整段区间全由材料 0 构成，B 类是区间内存在至少一个界面。两类互斥且穷尽，平均强度是两类贡献之和。

A 类的实现里解完全确定，为 $$G_0 [0, y; \hat{\psi}_0]$$，不含任何随机量，平均即自身；这类实现的概率按 Eq. (5.5) 的定义正是 $$Q_0 (0, y)$$。以 $$I_{0A} (y)$$ 记 A 类对子集平均的贡献，

$$
I_{0 A} (y) = G_0 [0, y; \hat{\psi}_0] \, Q_0 (0, y) ,
\tag{5.9}
$$

B 类的实现里取 $$y$$ 左侧第一个界面在位置 $$x$$，此时 $$y$$ 处的解由段 $$[x, y]$$ 决定，为 $$G_0 [x, y; \psi (x)]$$。要对所有第一界面在 $$x$$ 的实现平均这个解，$$\psi (x)$$ 是其中唯一的随机量，且由 Eq. (5.7) 线性进入，平均似乎就是 $$G_0 [x, y; \bar{\psi}_1 (x)]$$，因为 $$x$$ 处的界面左侧是材料 1、右侧是材料 0，那里的平均强度按定义正是 $$\bar{\psi}_1 (x)$$。这一步是全节的关键接点，Sanchez (1989) 指出它只对无记忆统计严格，推导走完后再回来清算。接着要第一界面在 $$x$$ 的概率，由 Eq. (5.5) 读出，

$$
\operatorname{Prob} \left\{ [x, y] \text{ in } 0 \text{ and } x - dx \text{ not in } 0 \mid y \text{ in } 0 \text{ and } y + dy \text{ not in } 0 \right\} = \left[ \frac{\partial Q_0 (x, y)}{\partial x} \right] d x ,
\tag{5.10}
$$

以 $$d I_{0B} (x, y)$$ 记 B 类中这部分实现的贡献，

$$
d I_{0 B} (x, y) = G_0 [x, y; \bar{\psi}_1 (x)] \left[ \frac{\partial Q_0 (x, y)}{\partial x} \right] d x .
\tag{5.11}
$$

两类相加，对 $$x$$ 的求和化为积分，再并入 Eq. (5.9)，得第一条更新方程，

$$
\bar{\psi}_0 (y) = G_0 [0, y; \hat{\psi}_0] \, Q_0 (0, y) + \int_0^y d x \, G_0 [x, y; \bar{\psi}_1 (x)] \left[ \frac{\partial Q_0 (x, y)}{\partial x} \right] ,
\tag{5.12}
$$

指标对调，考虑 $$y$$ 是界面、材料 1 在左的子集，得与 Eq. (5.12) 互补的一条，

$$
\bar{\psi}_1 (y) = G_1 [0, y; \hat{\psi}_1] \, Q_1 (0, y) + \int_0^y d x \, G_1 [x, y; \bar{\psi}_0 (x)] \left[ \frac{\partial Q_1 (x, y)}{\partial x} \right] ,
\tag{5.13}
$$

方程的物理结构值得逐项读。积分号里的 $$\partial Q_0 / \partial x$$ 是 $$y$$ 左侧最后一段材料 0 恰好始于 $$x$$ 的概率密度，$$Q_0 (x, y)$$ 随 $$x$$ 增大、在 $$x = y$$ 处到达 1，它是给定右端点后该段至少延伸到 $$x$$ 的概率，对 $$x$$ 求导就把段的长度分布读了出来，弦长分布的一般形状全部折在这个导数因子里。$$G_0 [x, y; \bar{\psi}_1 (x)]$$ 把交接处的平均强度沿材料 0 传播过最后一段，粒子在 $$x$$ 处从材料 1 进入材料 0，带来的是界面条件下的平均强度，随后在 0 内经受吸收与源。整个积分是把交接位置 $$x$$ 从 0 扫到 $$y$$，对一切可能的最后一段长度加权求和；第一项对应 A 类，区间内没有交接，入射强度直透全程。Eqs. (5.12) 与 (5.13) 构成两个未知量 $$\bar{\psi}_0$$ 与 $$\bar{\psi}_1$$ 的闭合方程组，统计给定后原则上可解。

$$\bar{\psi}_i$$ 只在 $$y$$ 是材料 $$i$$ 段右端的实现子集上平均，覆盖全体实现还需要第二对量。定义 $$\psi_i (y)$$ 为 $$y$$ 随机地处于材料 $$i$$ 的全部实现上的平均强度，分类与推导逐字重走，统计量从 $$Q_i$$ 换成 $$R_i$$，因为此时的条件只是 $$y$$ 处于材料 $$i$$，没有界面要求。A 类的贡献为

$$
J_{0 A} (y) = G_0 [0, y; \hat{\psi}_0] \, R_0 (0, y) ,
\tag{5.14}
$$

第一界面在 $$x$$ 的概率由 Eq. (5.6) 读出，

$$
\operatorname{Prob} \left\{ [x, y] \text{ in } 0 \text{ and } x - dx \text{ not in } 0 \mid y \text{ in } 0 \right\} = \left[ \frac{\partial R_0 (x, y)}{\partial x} \right] d x ,
\tag{5.15}
$$

B 类的贡献为

$$
d J_{0 B} (x, y) = G_0 [x, y; \bar{\psi}_1 (x)] \left[ \frac{\partial R_0 (x, y)}{\partial x} \right] d x ,
\tag{5.16}
$$

两类相加得

$$
\psi_0 (y) = G_0 [0, y; \hat{\psi}_0] \, R_0 (0, y) + \int_0^y d x \, G_0 [x, y; \bar{\psi}_1 (x)] \left[ \frac{\partial R_0 (x, y)}{\partial x} \right] ,
\tag{5.17}
$$

$$
\psi_1 (y) = G_1 [0, y; \hat{\psi}_1] \, R_1 (0, y) + \int_0^y d x \, G_1 [x, y; \bar{\psi}_0 (x)] \left[ \frac{\partial R_1 (x, y)}{\partial x} \right] .
\tag{5.18}
$$

注意 Eq. (5.17) 的积分里出现的仍是界面平均 $$\bar{\psi}_1 (x)$$ 而不是 $$\psi_1 (x)$$，最后一段的起点 $$x$$ 是一个界面，交接强度按定义属于界面子集的平均，第二对方程因此不自成体系，它的输入由第一对方程供给。

组装次序是先解后算。Eqs. (5.12) 与 (5.13) 闭合，解出 $$\bar{\psi}_0$$ 与 $$\bar{\psi}_1$$；代入 Eqs. (5.17) 与 (5.18) 的右端，$$\psi_0$$ 与 $$\psi_1$$ 直接算出，不必解新的方程；最后按态概率加权合成总平均，

$$
\langle \psi (y) \rangle = p_0 (y) \, \psi_0 (y) + p_1 (y) \, \psi_1 (y) ,
\tag{5.19}
$$

$$p_i (y)$$ 由 Eq. (5.4) 给出。整套分析消耗的统计输入只有 $$p_i$$、$$Q_i$$、$$R_i$$ 三个函数，而它们全部由 $$T_i (x, y)$$ 生成，出处即第二篇的 Eqs. (2.30)、(2.36) 与 (2.47)。

严格性的清算在推导之后。Eqs. (5.12)、(5.13)、(5.17) 与 (5.18) 由 Levermore、Pomraning 与 Wong (1988) 发表，Vanderhaegen (1988) 给出齐次统计下的简化形式，当时都无推导。Sanchez (1989) 指出这组方程只对无记忆统计严格，这类统计的性质是，一点左侧材料分布的概率与右侧的分布无关。症结在 $$\bar{\psi}_1 (x)$$ 的两个定义上。推导里用到的定义是，$$x$$ 是界面、材料 1 在左 0 在右的全部状态上的平均；而 Eqs. (5.11) 与 (5.12) 的语境严格说要求另一个更窄的平均，只在那些于 $$x$$ 处发生材料 1 到 0 的转移、从 $$x$$ 到 $$y$$ 保持材料 0、再在 $$y$$ 处转回材料 1 的状态上平均。两个平均只在无记忆统计下重合，一般统计下以前者顶替后者，近似就坐落在这里，$$\bar{\psi}_0 (x)$$ 同理。马尔可夫统计是最简单的无记忆统计。归纳成一句，四个耦合的积分更新方程对无记忆统计精确，对更一般的统计必须当作模型看待。

马尔可夫情形的对照可以把这套结构验到底。第二篇的均匀马尔可夫统计给出 $$T_i = p_i e^{- (y - x) / \lambda_i}$$，即 Eq. (2.62)（第二篇），代进第二篇的关系式，得 $$Q_i = R_i = e^{- (y - x) / \lambda_i}$$，即 Eq. (2.63)（第二篇），$$\lambda_i$$ 是材料 $$i$$ 的平均段长。两件事随之发生。头一件，$$Q_i$$ 与 $$R_i$$ 相等，界面条件与体点条件下的同段概率重合，这正是无记忆性在公式层面的样子，条件平均 $$\bar{\psi}_i$$ 与 $$\psi_i$$ 因此不分，模型与精确的区分自动消失，第四篇的迎风闭合 Eq. (4.66)（第四篇）在纯吸收定常马尔可夫问题里变为严格，是同一件事的另一面。另一件，核的导数与自身成比例，$$\partial Q_i / \partial x = Q_i / \lambda_i$$，这是指数无记忆的代数化身。把它代回 Eq. (5.12)，对 $$y$$ 求导，卷积结构被微分消去，积分方程塌缩为局部微分方程组，作为对照验算，两支合写为

$$
\frac{d \bar{\psi}_0}{d y} + \sigma_0 \bar{\psi}_0 = S_0 + \frac{\bar{\psi}_1 - \bar{\psi}_0}{\lambda_0} , \qquad \frac{d \bar{\psi}_1}{d y} + \sigma_1 \bar{\psi}_1 = S_1 + \frac{\bar{\psi}_0 - \bar{\psi}_1}{\lambda_1} ,
$$

各量都在 $$y$$ 处取值。左端是输运与所在材料的吸收，右端是源与两相交换，均匀统计下份额正比于平均段长，$$p_0 / \lambda_0 = p_1 / \lambda_1$$（第二篇的 Eq. (2.57)），方程组与第三篇主方程的一阶矩方程 Eqs. (3.116) 与 (3.117)（第三篇）除以份额后的形式逐字相同，也正是第四篇 LP 模型 Eqs. (4.23) 与 (4.24)（第四篇）去掉散射项的定常无散射形态，两条推导在马尔可夫情形互相印证。指数分布之所以特殊，在于只有它的区间概率与自身导数成比例，卷积才能被一次求导消去；一般分布没有这条性质，积分方程的形式不可回避，这是非马尔可夫问题在数学结构上的第一处分野。

把 Eq. (5.7) 的显式形状代进四条更新方程，右端出现对 $$x$$ 与 $$x'$$ 的双重积分。交换积分次序，先对 $$x$$ 积分，再把剩下的对 $$x'$$ 的积分改记为对 $$x$$ 的积分，四条方程化为等价而更显式的形式，

$$
\bar{\psi}_0 (y) = \hat{\psi}_0 \, Q_0 (0, y) \, e^{- \tau_0 (0, y)} + \int_0^y d x \, \left\{ S_0 (x) \, Q_0 (x, y) + \bar{\psi}_1 (x) \left[ \frac{\partial Q_0 (x, y)}{\partial x} \right] \right\} e^{- \tau_0 (x, y)} ,
\tag{5.20}
$$

$$
\bar{\psi}_1 (y) = \hat{\psi}_1 \, Q_1 (0, y) \, e^{- \tau_1 (0, y)} + \int_0^y d x \, \left\{ S_1 (x) \, Q_1 (x, y) + \bar{\psi}_0 (x) \left[ \frac{\partial Q_1 (x, y)}{\partial x} \right] \right\} e^{- \tau_1 (x, y)} ,
\tag{5.21}
$$

$$
\psi_0 (y) = \hat{\psi}_0 \, R_0 (0, y) \, e^{- \tau_0 (0, y)} + \int_0^y d x \, \left\{ S_0 (x) \, R_0 (x, y) + \bar{\psi}_1 (x) \left[ \frac{\partial R_0 (x, y)}{\partial x} \right] \right\} e^{- \tau_0 (x, y)} ,
\tag{5.22}
$$

$$
\psi_1 (y) = \hat{\psi}_1 \, R_1 (0, y) \, e^{- \tau_1 (0, y)} + \int_0^y d x \, \left\{ S_1 (x) \, R_1 (x, y) + \bar{\psi}_0 (x) \left[ \frac{\partial R_1 (x, y)}{\partial x} \right] \right\} e^{- \tau_1 (x, y)} .
\tag{5.23}
$$

每条的结构一致，边界项带着入射值、全程区间概率与全程光学深度衰减，积分项里源贡献与交接强度并肩出现，区间概率因子 $$Q_i$$ 或 $$R_i$$ 及其对 $$x$$ 的导数把统计信息全部装进来，指数因子把相应段的吸收算清。这四条方程是原书后续讨论的出发点。

本节收尾的原书注记值得一录。Levermore、Pomraning 与 Wong (1988) 用更新理论分析过齐次统计下二元混合的透射问题，显式的统计形式见下一节的 Eq. (5.24)，对几个单峰（unimodal）分布算出数值结果，结论是弦长分布的均值与方差合在一起，足以从统计得到 $$\langle \psi (y) \rangle$$ 的良好近似，均值单独不够用。书内强调这条经验建立在单峰分布的研究上，对形状更复杂的弦长分布未必成立。第二篇篇末预告过，这条经验正是 5.4 节修正马尔可夫模型的引子，均值与方差都相同的分布给出接近的系综平均，用少量参数折算非马尔可夫效应便有了依据。更新方程在一般统计下是模型，下一节转入 5.3 节的特殊统计类，方程在那里改写成与非随机输运方程同型的积分微分形式，非马尔可夫世界里由此有了可解的对照样板。

## 三、一类可解的非马尔可夫统计

第二节的预告在此兑现。5.3 节把统计收窄到一个特殊的类，在类内把四条积分更新方程改写成与输运方程同型的积分微分方程，类的定义从一道均匀化假定开始。

弦长分布 $$f_i (\xi)$$ 在第二篇已经引入，此处重述其含义并立为编号式，

$$
f_i (\xi)\, d\xi = \operatorname{Prob}\{\text{length of a material-} i \text{ segment in } [\xi, \xi + d\xi]\}
\tag{5.24}
$$

本节取 $$f_i (\xi)$$ 与位置 $$x$$ 无关，材料 $$i$$ 的每一段都从同一条密度分布里抽取，线上每一点的统计性质因此处处相同，这样的统计称为齐次统计（homogeneous statistics）。均匀化把第二节更新方程里的双变量函数压成单变量，这一情形即第二篇的 Eq. (2.49)，记法简化为

$$
Q_i (x, y) = Q_i (y - x) = Q_i (z),
\tag{5.25}
$$

$$
R_i (x, y) = R_i (y - x) = R_i (z).
\tag{5.26}
$$

自变量只剩位移 $$z = y - x$$。$$Q_i$$ 与 $$R_i$$ 都由弦长分布生成，关系即第二篇的 Eqs. (2.54) 与 (2.60)，重录为

$$
Q_i (z) = \int_z^{\infty} d \xi \, f_i (\xi),
\tag{5.27}
$$

$$
R_i (z) = \frac{1}{\Lambda_i} \int_z^{\infty} d \xi \, Q_i (\xi).
\tag{5.28}
$$

$$Q_i (z)$$ 读作一段材料 $$i$$ 的长度超过 $$z$$ 的概率，即从界面出发越过厚度 $$z$$ 仍留在同种材料里的机会，第二节界面条件下的同段概率就是它。$$R_i (z)$$ 是体点条件下的同段概率，体点落进长段的机会比落进短段大，落入的机会与段长成比例，Eq. (5.28) 的权重结构由这条偏好而来。式中的平均段长定义为

$$
\Lambda_i = \int_0^{\infty} d \xi \, \xi f_i (\xi) = \int_0^{\infty} d \xi \, Q_i (\xi),
\tag{5.29}
$$

两形由交换积分次序互推。齐次统计下体概率不随位置变化，

$$
p_i = \frac{\Lambda_i}{\Lambda_0 + \Lambda_1},
\tag{5.30}
$$

体积份额由平均段长按比例分配，份额之比等于平均段长之比，与第二节马尔可夫对照里引用过的份额关系一脉相承。

类的定义落在 $$Q_i$$ 上。5.3 节假定 $$Q_i (z)$$ 能写成拉普拉斯变换（Laplace transform）形状的指数混合，

$$
Q_i (z) = \int_0^{\infty} d k \, \omega_i (k) e^{- z / k}.
\tag{5.31}
$$

逐项认一遍。$$k$$ 是指数分量的尺度参数，量纲为长度；对固定的 $$k$$，$$e^{- z / k}$$ 是平均段长为 $$k$$ 的指数分布的超过概率，正是第二节马尔可夫对照里 $$Q_i$$ 的形状；权函数（weight function）$$\omega_i (k)$$ 分配各指数分量所占的份额。Eq. (5.31) 于是说，一般的超过概率可以由一族指数分布按 $$\omega_i$$ 加权混合而成，弦长分布的形状信息全部装在权函数里。由定义，$$Q_i (z)$$ 非负、单调下降、在原点取 1，这些性质反过来对 $$\omega_i (k)$$ 施加何种约束是个有意思的问题，书内声明不作追究，只取出眼下用得上的一条，$$Q_i (0) = 1$$ 要求

$$
\int_0^{\infty} d k \, \omega_i (k) = 1,
\tag{5.32}
$$

权函数自身是归一的密度分布。平均段长在权函数记法下有一个干净的形状，把 Eq. (5.31) 代入 Eq. (5.29)，交换积分次序先算 $$\xi$$ 的积分，$$\int_0^{\infty} e^{- \xi / k} d \xi = k$$，得

$$
\Lambda_i = \int_0^{\infty} d k \, k \omega_i (k),
\tag{5.33}
$$

$$\Lambda_i$$ 是尺度参数在权函数下的平均。体点概率照搬同样的翻译，把 Eq. (5.31) 代入 Eq. (5.28)，

$$
R_i (z) = \frac{1}{\Lambda_i} \int_0^{\infty} d k \, k \omega_i (k) e^{- z / k}.
\tag{5.34}
$$

齐次马尔可夫统计是本类最简单的成员，权函数取 δ 函数，

$$
\omega_i (k) = \delta (k - \Lambda_i).
\tag{5.35}
$$

代回 Eq. (5.31)，积分只剩 $$k = \Lambda_i$$ 一处的贡献，$$Q_i (z) = e^{- z / \Lambda_i}$$，即第二篇 Eq. (2.62) 的指数形状，第二节用过的小写 $$\lambda_i$$ 由大写 $$\Lambda_i$$ 接管。挑这一类的理由随之清楚。可解性摆在明面上，指数分量的超过概率与自身导数成比例，第二节指认的那条积分方程的不可回避性在类内被逐分量化解，方程得以回到微分形式；马尔可夫统计位居类内，两类统计在同一套更新方程之下有了直接的对照；类外的一般分布不在保证之列，结论的适用边界由类划定。

改写的目标按书内的说法立定，对 Eqs. (5.31) 与 (5.34) 给出的统计类，Eqs. (5.20) 至 (5.23) 的更新方程可以改写成输运或动能理论（kinetic theory）形状的积分微分方程。推导只依赖一件事，指数核的导数算得清。$$Q_0 (x, y)$$ 按 Eq. (5.31) 展开后，$$\partial Q_0 (x, y) / \partial x = \int_0^{\infty} d k \, (1/k) \omega_0 (k) e^{- (y - x) / k}$$，核与自身的导数成比例，比例系数逐分量是 $$1/k$$。代回 Eq. (5.20)，源项与交接项合并，

$$
\bar{\psi}_0 (y) = \int_0^{\infty} d k \, \omega_0 (k) \hat{\psi}_0 e^{- \left[ \tau_0 (0, y) + y / k \right]} + \int_0^{\infty} d k \, \omega_0 (k) \int_0^y d x \left[ S_0 (x) + \frac{1}{k} \bar{\psi}_1 (x) \right] e^{- \left[ \tau_0 (x, y) + (y - x) / k \right]} ,
\tag{5.36}
$$

两项对 $$k$$ 的依赖都通过同一个表达式进入，把权重 $$\omega_0 (k)$$ 之下的这个表达式定义为新函数，

$$
\bar{\phi}_0 (y, k) = \hat{\psi}_0 e^{- \left[ \tau_0 (0, y) + y / k \right]} + \int_0^y d x \left[ S_0 (x) + \frac{1}{k} \bar{\psi}_1 (x) \right] e^{- \left[ \tau_0 (x, y) + (y - x) / k \right]} ,
\tag{5.37}
$$

Eq. (5.36) 收缩为恒等式，

$$
\bar{\psi}_0 (y) = \int_0^{\infty} d k \, \omega_0 (k) \bar{\phi}_0 (y, k).
\tag{5.38}
$$

界面条件平均 $$\bar{\psi}_0$$ 是 $$\bar{\phi}_0$$ 沿权函数 $$\omega_0$$ 的平均。Eq. (5.37) 的形状眼熟，线性一阶方程按积分因子写出的标准积分解正是它，边界项乘全程衰减因子，源项沿路径指数加权累积，蒙特卡洛里沿射线逐点累积的做法与之相同。积分解在手上，微分方程反着读出来即可，对 $$y$$ 求导，指数核的导数给出 $$\sigma_0 (y)$$ 与 $$1/k$$ 两个衰减项，积分上限 $$x = y$$ 处的被积函数原样落出成为右端，其余项合并成 $$- \left[ \sigma_0 (y) + 1/k \right]$$ 乘 Eq. (5.37) 自身，

$$
\frac{\partial \bar{\phi}_0 (y, k)}{\partial y} + \left[ \sigma_0 (y) + \frac{1}{k} \right] \bar{\phi}_0 (y, k) = S_0 (y) + \frac{1}{k} \bar{\psi}_1 (y),
\tag{5.39}
$$

边界条件在 $$y = 0$$ 处读出，

$$
\bar{\phi}_0 (0, k) = \hat{\psi}_0.
\tag{5.40}
$$

逐项解释一遍。$$1/k$$ 是 $$k$$ 分量单位长度上的交接率，材料 0 的 $$k$$ 分量平均每走一个长度 $$k$$ 便遇到一次界面，交接出去的损失记在左端的 $$1/k$$ 里，交接进来的一概来自另一材料的全体平均，按 $$1/k$$ 的比率写进右端。这条方程与第二节末尾的马尔可夫对照方程组逐项同型，差别只在交换率按 $$k$$ 逐分量取值。对材料 1 重复同一套操作，Eq. (5.21) 给出对偶的三条，

$$
\bar{\psi}_1 (y) = \int_0^{\infty} d k \, \omega_1 (k) \bar{\phi}_1 (y, k),
\tag{5.41}
$$

$$
\frac{\partial \bar{\phi}_1 (y, k)}{\partial y} + \left[ \sigma_1 (y) + \frac{1}{k} \right] \bar{\phi}_1 (y, k) = S_1 (y) + \frac{1}{k} \bar{\psi}_0 (y),
\tag{5.42}
$$

$$
\bar{\phi}_1 (0, k) = \hat{\psi}_1.
\tag{5.43}
$$

Eqs. (5.39) 与 (5.42) 还差一步闭合，右端的 $$\bar{\psi}_1$$ 与 $$\bar{\psi}_0$$ 是待求量的平均而非独立输入。把 Eq. (5.41) 代入 Eq. (5.39)，把 Eq. (5.38) 代入 Eq. (5.42)，

$$
\frac{\partial \bar{\phi}_0 (y, k)}{\partial y} + \left[ \sigma_0 (y) + \frac{1}{k} \right] \bar{\phi}_0 (y, k) = S_0 (y) + \frac{1}{k} \int_0^{\infty} d k' \, \omega_1 (k') \bar{\phi}_1 (y, k'),
\tag{5.44}
$$

$$
\frac{\partial \bar{\phi}_1 (y, k)}{\partial y} + \left[ \sigma_1 (y) + \frac{1}{k} \right] \bar{\phi}_1 (y, k) = S_1 (y) + \frac{1}{k} \int_0^{\infty} d k' \, \omega_0 (k') \bar{\phi}_0 (y, k'),
\tag{5.45}
$$

边界条件合写为

$$
\bar{\phi}_0 (0, k) = \hat{\psi}_0, \qquad \bar{\phi}_1 (0, k) = \hat{\psi}_1.
\tag{5.46}
$$

Eqs. (5.44) 与 (5.45) 对 $$y$$ 微分、对 $$k$$ 积分，两个未知函数 $$\bar{\phi}_0 (y, k)$$ 与 $$\bar{\phi}_1 (y, k)$$ 的封闭方程组就此成形。解出之后，$$\bar{\psi}_0$$ 与 $$\bar{\psi}_1$$ 按 Eqs. (5.38) 与 (5.41) 各做一次积分即得，书内称求积（quadrature）。

体点方程走完全相同的路。用 Eq. (5.34) 展开 Eq. (5.22)，

$$
\psi_0 (y) = \int_0^{\infty} d k \, \frac{1}{\Lambda_0} k \omega_0 (k) \hat{\psi}_0 e^{- \left[ \tau_0 (0, y) + y / k \right]} + \int_0^{\infty} d k \, \frac{1}{\Lambda_0} k \omega_0 (k) \int_0^y d x \left[ S_0 (x) + \frac{1}{k} \bar{\psi}_1 (x) \right] e^{- \left[ \tau_0 (x, y) + (y - x) / k \right]} ,
\tag{5.47}
$$

权重之下的表达式与 Eq. (5.37) 的右端逐字相同，权重从 $$\omega_0$$ 换成 $$k \omega_0 / \Lambda_0$$。照 Eq. (5.37) 的方式定义

$$
\phi_0 (y, k) = \hat{\psi}_0 e^{- \left[ \tau_0 (0, y) + y / k \right]} + \int_0^y d x \left[ S_0 (x) + \frac{1}{k} \bar{\psi}_1 (x) \right] e^{- \left[ \tau_0 (x, y) + (y - x) / k \right]} ,
\tag{5.48}
$$

便有关系

$$
\psi_0 (y) = \int_0^{\infty} d k \, \frac{1}{\Lambda_0} k \omega_0 (k) \phi_0 (y, k).
\tag{5.49}
$$

比较 Eqs. (5.37) 与 (5.48)，右端逐字相同，两个定义描的是同一个函数，

$$
\phi_0 (y, k) = \bar{\phi}_0 (y, k).
\tag{5.50}
$$

对最后一条更新方程 Eq. (5.23) 用 Eq. (5.34) 展开，得到 0 与 1 对调之后的同一组方程，即 Eqs. (5.47) 至 (5.50) 的对偶形式，重合于是对两种材料一概成立，

$$
\phi_i (y, k) = \bar{\phi}_i (y, k).
\tag{5.51}
$$

这条恒等式是本节收效最大的一步，四条积分更新方程塌缩成两条类输运方程。界面平均与体点平均的差别不在方程，只在收回时的权重，界面条件按 $$\omega_i$$ 加权，体点条件按 $$k \omega_i / \Lambda_i$$ 加权，多出的 $$k$$ 因子把体点偏爱长段的偏好计入，归一化由 Eq. (5.33) 保证。

书内提醒，整套代数处理对 $$\sigma_i$$ 与 $$S_i$$ 的空间依赖未加任何假定，这一点上推导是完全一般的。全部结果随后压缩成一组方程。取 Eqs. (5.24) 至 (5.34) 描述的齐次统计，系综平均强度为

$$
\langle \psi (y) \rangle = p_0 \psi_0 (y) + p_1 \psi_1 (y),
\tag{5.52}
$$

$$
\psi_i (y) = \int_0^{\infty} d k \, \frac{1}{\Lambda_i} k \omega_i (k) \phi_i (y, k),
\tag{5.53}
$$

其中 $$\phi_i (y, k)$$ 满足耦合的积分微分方程，把 Eqs. (5.44) 与 (5.45) 通乘 $$k$$、换用统一的下标写出，$$j$$ 恒指另一材料，

$$
k \frac{\partial \phi_i (y, k)}{\partial y} + \left[ 1 + k \sigma_i (y) \right] \phi_i (y, k) = k S_i (y) + \int_0^{\infty} d k' \, \omega_j (k') \phi_j (y, k'), \qquad j \neq i,
\tag{5.54}
$$

$$
\phi_i (0, k) = \hat{\psi}_i,
\tag{5.55}
$$

$$\hat{\psi}_i$$ 是边界数据，即 $$y = 0$$ 落在材料 $$i$$ 内时强度的给定值。Eq. (5.52) 与第二节的 Eq. (5.19) 同形，差别只在 $$p_i$$ 已成常数。Eq. (5.54) 的各项按输运方程的部件认领，$$k \partial \phi_i / \partial y$$ 是流动项，$$1 + k \sigma_i$$ 扮演总截面，$$k S_i$$ 是源项，右端积分按 $$\omega_j$$ 把另一材料的全体分量混入，充当散射样的项。

书内随后把 Eq. (5.54) 与经典平面几何输运方程对照，形似而细节有三处不同。角变量 $$k$$ 的范围是 $$0 \le k < \infty$$，不是平面输运里 $$-1 \le \mu \le 1$$ 的方向余弦；总截面位置的 $$1 + k \sigma_i$$ 随 $$k$$ 线性变化，截面带上了对角变量的依赖；散射核 $$\omega_j (k')$$ 只依赖出射变量 $$k'$$，不像通常的散射核同时挂入射与出射两个方向。相似的程度足以让经典输运理论里卓有成效的奇异本征函数方法（singular eigenfunction techniques），即 Case 方法，整体搬进来，Case 与 Zweifel (1967) 是这方面的经典引源，Frisch、Pomraning 与 Zweifel (1990) 对 Eqs. (5.52) 至 (5.55) 做了这样的分析，也用了积分方程方法。另有一处观察值得停下，底层物理是纯吸收介质里的粒子输运，散射根本不在 Eq. (5.1) 之内，Eq. (5.54) 却带着散射样积分项，书内的解释是，这一项描述粒子与随机混合物自身空间统计涨落之间的散射。本节书内没有附数值算例，数值证据属于第二节末尾提到的透射问题研究。

马尔可夫极限是检验改写的标尺。书内预告，取 Eq. (5.35) 的权函数时，Eqs. (5.52) 至 (5.55) 退化回第三篇经主方程等多条路线导出的马尔可夫描述。退化可以在纸上走完，δ 权函数把 Eq. (5.53) 的积分塌缩为单点取值 $$\psi_i (y) = \phi_i (y, \Lambda_i)$$，Eq. (5.54) 在 $$k = \Lambda_i$$ 处取值，积分项只剩 $$\phi_j (y, \Lambda_j) = \psi_j (y)$$，除以 $$\Lambda_i$$ 之后正是第二节末尾验算过的马尔可夫对照方程组，也就是第三篇主方程的一阶矩描述与第四篇 LP 模型的无散射定常形态。类内其余成员没有这条退化路径，微分形式是全体成员共有的结构，马尔可夫形状只是它在单点权函数下的特例。

接下来的推广把散射加回底层输运方程，时间依赖仍然不加。取各向同性相干散射（coherent scattering，散射中无能量交换），底层方程即第四篇的 Eq. (4.103)，

$$
\boldsymbol{\Omega} \cdot \nabla \psi (\boldsymbol{\Omega}) + \sigma \psi (\boldsymbol{\Omega}) = \left( \frac{\sigma_s}{4 \pi} \right) \int_{4 \pi} d \boldsymbol{\Omega}' \, \psi (\boldsymbol{\Omega}') + S (\boldsymbol{\Omega}),
\tag{5.56}
$$

$$\sigma$$、$$\sigma_s$$、$$S$$ 与强度一样是两态离散随机变量，空间依赖隐含不写。把右端整体当作与 $$S$$ 同等意义的已知源，$$\boldsymbol{\Omega} \cdot \nabla$$ 当作沿方向的导数 $$d / d x$$，Eq. (5.56) 与 Eq. (5.1) 形式全同，第二节的更新论证原样走通，得到的仍是 Eqs. (5.20) 至 (5.23)，只需把源按下式替换，

$$
S_i (x) \rightarrow S_i (x) + \left[ \frac{\sigma_{s i} (x)}{4 \pi} \right] \int_{4 \pi} d \boldsymbol{\Omega}' \, \langle \psi_i (\boldsymbol{\Omega}') \rangle ,
\tag{5.57}
$$

其中 $$x$$ 是沿 $$\boldsymbol{\Omega}$$ 方向的空间变量。问题出在 $$\langle \psi_i \rangle$$ 的身份上，细查更新方程的推导便见，即便在无记忆统计下，拿 $$\bar{\psi}_i$$ 或 $$\psi_i$$ 充当 $$\langle \psi_i \rangle$$ 都不正确，Eqs. (5.20) 至 (5.23) 里实际进入的是另一层系综平均，为这层平均立更新方程又牵出再下一层，如此往复没有尽头。散射一进底层方程，更新方程失去闭合，给出的是一层嵌一层的无穷方程组，每层挂在更窄的统计子集上，Sanchez (1989) 对此有详细的讨论。书内给出的做法是取近似，令 Eq. (5.57) 中的 $$\langle \psi_i \rangle = \psi_i$$，得到一个启发性的（heuristic）更新模型，预期稳健、有半定量精度；要含时间依赖，把位置变量换成相应的推迟变量（retarded variables），把粒子的有限飞行时间算进去。这个模型是第四篇马尔可夫主方程模型向非马尔可夫统计的延伸。

这个模型在特殊统计类的语境里呈现得最完整。Eqs. (5.52) 与 (5.53) 只需改记自变量，

$$
\langle \psi (\boldsymbol{\Omega}) \rangle = p_0 \psi_0 (\boldsymbol{\Omega}) + p_1 \psi_1 (\boldsymbol{\Omega}),
\tag{5.58}
$$

$$
\psi_i (\boldsymbol{\Omega}) = \int_0^{\infty} d k \, \frac{1}{\Lambda_i} k \omega_i (k) \phi_i (\boldsymbol{\Omega}, k),
\tag{5.59}
$$

Eq. (5.54) 按刚才认定的源解释替换，推广为含时间、含散射、多维的类输运方程，

$$
\frac{1}{v} \frac{\partial \phi_i (\boldsymbol{\Omega}, k)}{\partial t} + \boldsymbol{\Omega} \cdot \nabla \phi_i (\boldsymbol{\Omega}, k) + \left( \sigma_i + \frac{1}{k} \right) \phi_i (\boldsymbol{\Omega}, k) = S_i (\boldsymbol{\Omega}) + \left( \frac{\sigma_{s i}}{4 \pi} \right) \int_{4 \pi} d \boldsymbol{\Omega}' \int_0^{\infty} d k' \, \frac{1}{\Lambda_i} k' \omega_i (k') \phi_i (\boldsymbol{\Omega}', k') + \frac{1}{k} \int_0^{\infty} d k' \, \omega_j (k') \phi_j (\boldsymbol{\Omega}, k'), \qquad j \neq i.
\tag{5.60}
$$

各式对空间与时间的依赖隐含不写。右端三项各就各位，给定源，材料 $$i$$ 自身的散射补给，其权重 $$k' \omega_i / \Lambda_i$$ 正是 Eq. (5.59) 的权重、被积对象换成带方向的 $$\phi_i$$，以及来自另一材料的交接补给。

马尔可夫统计在这套模型里重新声明为

$$
\omega_i (k) = \delta (k - \Lambda_i),
\tag{5.61}
$$

Eq. (5.59) 随之退化为

$$
\psi_i (\boldsymbol{\Omega}) = \phi_i (\boldsymbol{\Omega}, \Lambda_i),
\tag{5.62}
$$

把 Eq. (5.61) 代入 Eq. (5.60)，在 $$k = \Lambda_i$$ 处取值，用 Eq. (5.62) 化简，

$$
\frac{1}{v} \frac{\partial \psi_i (\boldsymbol{\Omega})}{\partial t} + \boldsymbol{\Omega} \cdot \nabla \psi_i (\boldsymbol{\Omega}) + \left( \sigma_i + \frac{1}{\Lambda_i} \right) \psi_i (\boldsymbol{\Omega}) = S_i (\boldsymbol{\Omega}) + \left( \frac{\sigma_{s i}}{4 \pi} \right) \int_{4 \pi} d \boldsymbol{\Omega}' \, \psi_i (\boldsymbol{\Omega}') + \frac{1}{\Lambda_j} \psi_j (\boldsymbol{\Omega}), \qquad j \neq i.
\tag{5.63}
$$

Eq. (5.63) 正是第四篇的马尔可夫模型 Eqs. (4.23) 与 (4.24) 在各向同性相干散射，即 Eq. (4.102)（第四篇），与齐次统计，即 Eq. (2.92)（第二篇），之下的形状。Adams、Larsen 与 Pomraning (1989) 考察过该模型，结论是稳健、有半定量精度但不严格，书内据此预期 Eq. (5.60) 用于非马尔可夫统计时会有相近的表现。

5.3 节到此交出两件东西，特殊统计类让更新方程变回类输运方程，非马尔可夫世界里从此有了可供解析的对照样板；启发性的更新模型把散射与时间依赖装进同一形状，马尔可夫极限下逐字退回第四篇的模型。两者都没有回答最实际的问题，弦长分布只知均值与方差时，非马尔可夫效应如何折算。5.4 节的修正马尔可夫模型（modified Markovian model）接手这一问。

## 四、修正马尔可夫模型：把非马尔可夫折算成等效转移率

第三节末尾留下的问题现在正面处理。更新方程对任意弦长分布都成立，代价是积分方程难以求解；特殊统计类给了能解的模型，代价是统计被收得太窄。工程上常见的情形落在中间，统计的均值已知，形状只知大概，此时需要第三条路，把非马尔可夫效应折算成少数等效参数，让求解框架退回第四篇熟悉的马尔可夫形状。这条路由 Levermore、Pomraning 与 Wong (1988) 提出，书内 5.4 节的修正马尔可夫模型（modified Markovian model）是它的完整展开。被折算的量落实到二元混合上就是等效截面与等效源，双分量模型里再加一个等效关联长度，下面按书内顺序逐一构造。

方案的出发点是第四篇的双分量马尔可夫模型。各向同性相干散射之下，模型写成两个耦合的矩方程，一道走系综平均 $$\langle \psi \rangle$$，一道走两道之差方向的分量 $$\chi$$，

$$
\left( \frac{1}{v} \frac{\partial}{\partial t} + \boldsymbol{\Omega} \cdot \nabla \right) \left[ \begin{array}{c} \langle \psi \rangle \\ \chi \end{array} \right] + \left[ \begin{array}{cc} \langle \sigma \rangle & \nu \\ \nu & \hat{\sigma} \end{array} \right] \left[ \begin{array}{c} \langle \psi \rangle \\ \chi \end{array} \right] = \frac{1}{4 \pi} \left[ \begin{array}{cc} \langle \sigma_s \rangle & \nu_s \\ \nu_s & \hat{\sigma}_s \end{array} \right] \left[ \begin{array}{c} \langle \phi \rangle \\ \eta \end{array} \right] + \left[ \begin{array}{c} \langle S \rangle \\ T \end{array} \right],
\tag{5.64}
$$

其中

$$
\langle \phi \rangle = \int_{4 \pi} d \boldsymbol{\Omega} \, \langle \psi (\boldsymbol{\Omega}) \rangle , \quad \eta = \int_{4 \pi} d \boldsymbol{\Omega} \, \chi (\boldsymbol{\Omega}),
\tag{5.65}
$$

源与截面诸量为

$$
\langle S \rangle = p_0 S_0 + p_1 S_1 , \quad T = \left( p_0 p_1 \right)^{1/2} \left( S_0 - S_1 \right),
\tag{5.66}
$$

$$
\langle \sigma \rangle = p_0 \sigma_0 + p_1 \sigma_1 , \quad \hat{\sigma} = p_1 \sigma_0 + p_0 \sigma_1 + \frac{1}{\lambda_c},
\tag{5.67}
$$

$$
\langle \sigma_s \rangle = p_0 \sigma_{s0} + p_1 \sigma_{s1} , \quad \hat{\sigma}_s = p_1 \sigma_{s0} + p_0 \sigma_{s1},
\tag{5.68}
$$

$$
\nu = \left( p_0 p_1 \right)^{1/2} \left( \sigma_0 - \sigma_1 \right) , \quad \nu_s = \left( p_0 p_1 \right)^{1/2} \left( \sigma_{s0} - \sigma_{s1} \right).
\tag{5.69}
$$

全部系数里只有 $$\hat{\sigma}$$ 中的 $$\lambda_c$$ 一处携带统计信息，它是马尔可夫均匀统计的关联长度。修正方案的落点正在这里，统计形状的信息不经重新求解，而是折算进这一个参数。

折算的标定工具仍是第二节的更新方程。取齐次统计，$$\sigma_i$$ 与位置无关，$$Q_i$$ 与 $$R_i$$ 只依赖位移，即第三节的 Eqs. (5.25) 与 (5.26)，四条更新方程化为

$$
\bar{\psi}_0 (y) = \hat{\psi}_0 Q_0 (y) e^{-\sigma_0 y} + \int_0^y d x \left\{ S_0 (x) Q_0 (y-x) + \bar{\psi}_1 (x) \left[ \frac{\partial Q_0 (y-x)}{\partial x} \right] \right\} e^{-\sigma_0 (y-x)},
\tag{5.70}
$$

$$
\bar{\psi}_1 (y) = \hat{\psi}_1 Q_1 (y) e^{-\sigma_1 y} + \int_0^y d x \left\{ S_1 (x) Q_1 (y-x) + \bar{\psi}_0 (x) \left[ \frac{\partial Q_1 (y-x)}{\partial x} \right] \right\} e^{-\sigma_1 (y-x)},
\tag{5.71}
$$

$$
\psi_0 (y) = \hat{\psi}_0 R_0 (y) e^{-\sigma_0 y} + \int_0^y d x \left\{ S_0 (x) R_0 (y-x) + \bar{\psi}_1 (x) \left[ \frac{\partial R_0 (y-x)}{\partial x} \right] \right\} e^{-\sigma_0 (y-x)},
\tag{5.72}
$$

$$
\psi_1 (y) = \hat{\psi}_1 R_1 (y) e^{-\sigma_1 y} + \int_0^y d x \left\{ S_1 (x) R_1 (y-x) + \bar{\psi}_0 (x) \left[ \frac{\partial R_1 (y-x)}{\partial x} \right] \right\} e^{-\sigma_1 (y-x)}.
\tag{5.73}
$$

式中 $$\bar{\psi}_i$$ 与 $$\psi_i$$ 是第二节的界面与体点两族条件平均。四个方程右端的积分全是卷积形状，对 $$y$$ 作 Laplace 变换即化为线性方程组，变换的定义是

$$
\tilde{h} (r) = \int_0^{\infty} d y \, h (y) e^{-r y},
\tag{5.74}
$$

书内只列出后文标定需要的解。取无源、非随机边界 $$\hat{\psi}_0 = \hat{\psi}_1 = 1$$，系综平均的变换有标量表达式

$$
\langle \tilde{\psi} (r) \rangle = p_0 \tilde{\psi}_0 (r) + p_1 \tilde{\psi}_1 (r) = \frac{r + p_0 \sigma_1 + p_1 \sigma_0}{(r + \sigma_0) (r + \sigma_1)} - \left[ \frac{p_0 p_1 \left( \sigma_0 - \sigma_1 \right)^2}{\left( r + \sigma_0 \right) \left( r + \sigma_1 \right) \lambda_c} \right] \left[ \frac{\tilde{Q}_0 \tilde{Q}_1}{(r + \sigma_0) \tilde{Q}_0 + (r + \sigma_1) \tilde{Q}_1 - (r + \sigma_0) (r + \sigma_1) \tilde{Q}_0 \tilde{Q}_1} \right],
\tag{5.75}
$$

式中 $$\tilde{Q}_i$$ 的自变量是 $$r + \sigma_i$$。$$\lambda_c$$ 的定义是

$$
\frac{1}{\lambda_c} = \frac{1}{\Lambda_0} + \frac{1}{\Lambda_1},
\tag{5.76}
$$

$$\Lambda_i$$ 是材料 $$i$$ 的平均弦长。知道了统计就能算出诸 $$\tilde{Q}_i (r + \sigma_i)$$，对 Eq. (5.75) 作反变换即得 $$\langle \psi (y) \rangle$$，问题于是解出。书内不走这一步，一般统计下这个变换式并不简洁，它把 Eq. (5.75) 用作标定工具。

标定出的第一个量是平均碰撞距离 $$\ell$$，一个粒子进入半空间后走到被吸收处的平均距离，

$$
\ell = \int_0^{\infty} d y \, y \left\lvert \frac{d \langle \psi (y) \rangle}{d y} \right\rvert = \int_0^{\infty} d y \, \langle \psi (y) \rangle = \langle \tilde{\psi} (0) \rangle,
\tag{5.77}
$$

令 Eq. (5.75) 中 $$r = 0$$，得

$$
\ell = \langle \tilde{\psi} (0) \rangle = \frac{1 + \left( p_0 \sigma_1 + p_1 \sigma_0 \right) q \lambda_c}{p_0 \sigma_0 + p_1 \sigma_1 + \sigma_0 \sigma_1 q \lambda_c},
\tag{5.78}
$$

其中定义了

$$
q = \frac{1}{\sigma_0} \left( \frac{1}{\tilde{Q}_0 (\sigma_0)} - \frac{1}{\Lambda_0} \right) + \frac{1}{\sigma_1} \left( \frac{1}{\tilde{Q}_1 (\sigma_1)} - \frac{1}{\Lambda_1} \right) - 1.
\tag{5.79}
$$

$$q$$ 是本节的主角。统计形状的信息经 Eq. (5.79) 压缩成一个数，取样位置取在 $$\sigma_i$$ 处，正是吸收发挥作用的深度尺度。马尔可夫统计的 $$\tilde{Q}_i (\sigma_i) = 1 / (\sigma_i + 1/\Lambda_i)$$，代入后两个括号各给 1，$$q = 1$$，形状信息退化为零，修正只剩均值的内容。

等效截面的定义从 $$\ell$$ 出发。把精确解近似成一条单指数衰减，

$$
\langle \psi_a (y) \rangle = e^{-\sigma_{eff} y},
\tag{5.80}
$$

$$\sigma_{eff}$$ 的要求是让这条指数给出正确的平均碰撞距离。代入 Eq. (5.77) 得 $$\ell = 1/\sigma_{eff}$$，与 Eq. (5.78) 联立，

$$
\sigma_{eff} = \frac{p_0 \sigma_0 + p_1 \sigma_1 + \sigma_0 \sigma_1 q \lambda_c}{1 + \left( p_0 \sigma_1 + p_1 \sigma_0 \right) q \lambda_c}.
\tag{5.81}
$$

从物理上看 $$\ell$$ 对任意统计非负，$$\sigma_{eff}$$ 随之非负，下文还要直接证明 $$q \ge 0$$。Vanderhaegen (1988) 从扩散极限的考虑得到过同一个结果。马尔可夫统计下 $$q = 1$$，Eq. (5.81) 退化为第三与第四篇的马尔可夫等效截面。

等效源按同样的办法标定。取 $$S_i$$ 为常数，求 $$y \to \infty$$ 的深部解，代数细节从略，结果是

$$
\langle \psi (y = \infty) \rangle = \frac{p_0 S_0 + p_1 S_1 + \left( p_0 \sigma_1 S_0 + p_1 \sigma_0 S_1 \right) q \lambda_c}{p_0 \sigma_0 + p_1 \sigma_1 + \sigma_0 \sigma_1 q \lambda_c},
\tag{5.82}
$$

$$q$$ 仍由 Eq. (5.79) 给出。等效源 $$S_{eff}$$ 的定义是

$$
\langle \psi (y = \infty) \rangle = \frac{S_{eff}}{\sigma_{eff}},
\tag{5.83}
$$

由 Eqs. (5.81) 至 (5.83) 得

$$
S_{eff} = \frac{p_0 S_0 + p_1 S_1 + \left( p_0 \sigma_1 S_0 + p_1 \sigma_0 S_1 \right) q \lambda_c}{1 + \left( p_0 \sigma_1 + p_1 \sigma_0 \right) q \lambda_c}.
\tag{5.84}
$$

Eq. (5.84) 与 Eq. (5.81) 形状相仿。若源与截面成比例，$$S_0 / \sigma_0 = S_1 / \sigma_1 = B$$，则

$$
S_{eff} = B \sigma_{eff}.
\tag{5.85}
$$

辐射输运的语境里 $$B$$ 是 Planck 函数。马尔可夫极限下 Eq. (5.84) 退化为第三篇的马尔可夫等效源与第四篇相应结果的无散射极限。

等效量齐备，把非马尔可夫统计效应装进标准输运方程的最简形式是

$$
\frac{d \langle \psi (y) \rangle}{d y} + \sigma_{eff} (y) \langle \psi (y) \rangle = S_{eff} (y),
\tag{5.86}
$$

$$\sigma_{eff}$$ 与 $$S_{eff}$$ 的 $$y$$ 依赖来自把 Eqs. (5.81) 与 (5.84) 右端各量取当地值。这条方程是稳健的，两个等效量都非负，并且对截面与源空间无关的齐次非马尔可夫统计给出正确的平均碰撞距离与正确的深部解。让 $$\sigma_i \lambda_c$$ 对 $$i = 0, 1$$ 都趋于零，Eqs. (5.81) 与 (5.84) 给出原子混合极限

$$
\sigma_{eff} = p_0 \sigma_0 + p_1 \sigma_1 = \langle \sigma \rangle,
\tag{5.87}
$$

$$
S_{eff} = p_0 S_0 + p_1 S_1 = \langle S \rangle,
\tag{5.88}
$$

正是预期的结果。Eq. (5.86) 有一大缺陷，它不含散射，这促成第二条独立的推导。

第二条路直接修改双分量模型。做法是把 Eq. (5.67) 中的 $$\lambda_c$$ 换成等效关联长度 $$\lambda_{eff}$$，

$$
\lambda_{eff} = q \lambda_c,
\tag{5.89}
$$

$$q$$ 仍由 Eq. (5.79) 给出，$$\lambda_c$$ 由 Eq. (5.76) 给出，两式里的 $$\Lambda_i$$ 都取实际非马尔可夫统计的平均弦长。这样定义的动机来自对修改后 Eq. (5.64) 的渐近分析，标度取小量大截面材料混入大量小截面材料的物理情形，低阶结果沿第四篇得到重整化输运方程的同一套分析走下来，

$$
\frac{1}{v} \frac{\partial \langle \psi \rangle}{\partial t} + \boldsymbol{\Omega} \cdot \nabla \langle \psi \rangle + \sigma_{eff} \langle \psi \rangle = \frac{\sigma_{s, eff}}{4 \pi} \langle \phi \rangle + S_{eff},
\tag{5.90}
$$

其中

$$
\sigma_{eff} = \frac{p_0 \sigma_0 + p_1 \sigma_1 + \sigma_0 \sigma_1 \lambda_{eff}}{1 + \left( p_0 \sigma_1 + p_1 \sigma_0 \right) \lambda_{eff}},
\tag{5.91}
$$

$$
\sigma_{s, eff} = \sigma_{eff} - \sigma_{a, eff},
\tag{5.92}
$$

$$
\sigma_{a, eff} = \frac{p_0 \sigma_{a0} + p_1 \sigma_{a1} + \sigma_{a0} \sigma_{a1} \lambda_{eff}}{1 + \left( p_0 \sigma_{a1} + p_1 \sigma_{a0} \right) \lambda_{eff}},
\tag{5.93}
$$

$$
S_{eff} = \frac{p_0 S_0 + p_1 S_1 + \left( p_0 \sigma_{a1} S_0 + p_1 \sigma_{a0} S_1 \right) \lambda_{eff}}{1 + \left( p_0 \sigma_{a1} + p_1 \sigma_{a0} \right) \lambda_{eff}},
\tag{5.94}
$$

$$\sigma_{ai} = \sigma_i - \sigma_{si}$$。无散射且时间无关时 $$\sigma_{ai} = \sigma_i$$，Eq. (5.90) 与 Eq. (5.86) 全同，Eqs. (5.91) 与 (5.94) 在 $$\lambda_{eff} = q \lambda_c$$ 的选取下重现 Eqs. (5.81) 与 (5.84)，两条推导就此合流。

替换只动一个参数，

$$
\hat{\sigma} = p_1 \sigma_0 + p_0 \sigma_1 + \frac{1}{\lambda_{eff}},
\tag{5.95}
$$

马尔可夫描述经 Eq. (5.95) 的单一替换，就对一般非马尔可夫更新统计给出正确的 $$\sigma_{eff}$$ 与 $$S_{eff}$$。书内建议把 Eq. (5.90) 用作含散射的非马尔可夫混合输运的低阶近似，更进一步的近似是修改后的 Eq. (5.64) 配 Eq. (5.95)。后一条的优点是无散射、时间无关的齐次马尔可夫统计下它严格成立；非马尔可夫统计下它也预期更准，无源常数截面时它给出两条指数之和的解形，比 Eq. (5.90) 依 Eq. (5.80) 的单指数解有更多余地贴近真解，Levermore、Pomraning 与 Wong (1988) 的数值计算证实它确实更准。代价显然，双分量描述比标量方程复杂。

稳健性还差最后一环，$$\lambda_{eff}$$ 必须非负，按 Eq. (5.89) 这归结为证 $$q \ge 0$$。先写出

$$
\tilde{Q}_i (\sigma_i) = \int_0^{\infty} d y \, e^{-\sigma_i y} Q_i (y),
\tag{5.96}
$$

在约束

$$
Q_i (0) = 1, \quad Q_i (\infty) = 0,
\tag{5.97}
$$

$$
\frac{d Q_i (y)}{d y} \le 0, \quad \int_0^{\infty} d y \, Q_i (y) = \Lambda_i,
\tag{5.98}
$$

之下求它的最大值，斜率约束来自 $$-d Q_i (y) / d y = f_i (y)$$ 是概率密度，因而非负。被积函数含递减的 $$e^{-\sigma_i y}$$，让 $$Q_i$$ 尽量向 $$y = 0$$ 集中即达最大，达到最大的是周期点阵，每段材料 $$i$$ 等长 $$\Lambda_i$$，弦长分布函数为

$$
f_i (y) = \delta (y - \Lambda_i),
$$

此时 $$Q_i$$ 在 $$0 \le y \le \Lambda_i$$ 上恒为 1，越界为零。代入 Eq. (5.96) 得点状上界

$$
\tilde{Q}_i (\sigma_i) \le \frac{1 - e^{-\sigma_i \Lambda_i}}{\sigma_i},
$$

代回 Eq. (5.79)，

$$
q \ge \left( \frac{1}{1 - e^{-\sigma_0 \Lambda_0}} - \frac{1}{\sigma_0 \Lambda_0} - \frac{1}{2} \right) + \left( \frac{1}{1 - e^{-\sigma_1 \Lambda_1}} - \frac{1}{\sigma_1 \Lambda_1} - \frac{1}{2} \right),
$$

每个括号非负，因为对任意 $$z > 0$$

$$
\frac{1}{1 - e^{-z}} - \frac{1}{z} - \frac{1}{2} \ge 0,
$$

于是 $$q \ge 0$$，$$\lambda_{eff} \ge 0$$，模型稳健。

Levermore、Pomraning 与 Wong (1988) 用这一套分析对若干单峰弦长分布完成数值计算，书内转述的结论有三条。输运结果 $$\langle \psi (y) \rangle$$ 对统计细节总体敏感，均值相同的不同弦长分布可以给出明显不同的结果；均值与方差都相同的不同弦长分布给出的结果总体不敏感；把双分量马尔可夫方程中的 $$\lambda_c$$ 换成 $$\lambda_{eff}$$，比使用含 $$\sigma_{eff}$$ 的标量输运方程明显更准。三条结论合起来读，均值不够用，形状信息经方差一级已大致用尽，双分量的修正等级高于标量等级。本节的三个等效量至此齐备，下一节把它们放进一个可以手算到底的例子。

## 五、一个手算算例

算例为教学化构造，不是书内原例，参数为讲解而设，每个数的计算式全部落纸。统计取第四节证明里达到上界的分布，周期点阵，两种材料的弦长都是固定值 $$1/2$$，

$$
f_0 (y) = \delta (y - 1/2), \qquad f_1 (y) = \delta (y - 1/2),
$$

平均弦长 $$\Lambda_0 = \Lambda_1 = 1/2$$，由 Eq. (5.30) 得体概率 $$p_0 = p_1 = 1/2$$。点阵统计下界面位置完全规则，材料以半单位厚度逐段交替，随机性只剩表面是哪种材料，它是极端的非马尔可夫统计，弦长零方差。介质取纯吸收，无源，截面 $$\sigma_0 = 1$$ 与 $$\sigma_1 = 4$$，板厚 $$L = 3/4$$，入射按第四节标定的约定取 $$\hat{\psi}_0 = \hat{\psi}_1 = 1$$。要算的量是平均透射 $$\langle \psi (L) \rangle$$，下面给出精确值、修正马尔可夫模型值与原子混合值三个数，另附不作修正的马尔可夫模型值作参照。

精确值可以逐段直算。表面是材料 0 时，粒子先穿过半厚的 $$\sigma_0 = 1$$ 层，再穿过 $$1/4$$ 厚的 $$\sigma_1 = 4$$ 层到达出射面，

$$
T_0 = e^{-1 \times 1/2} \times e^{-4 \times 1/4} = e^{-1.5} = 0.2231,
$$

表面是材料 1 时对称地算，

$$
T_1 = e^{-4 \times 1/2} \times e^{-1 \times 1/4} = e^{-2.25} = 0.1054,
$$

两者按表面概率平均，

$$
\langle T \rangle = \frac{T_0 + T_1}{2} = \frac{0.2231 + 0.1054}{2} = 0.1643.
$$

这个值不含任何模型近似，点阵的层叠是确定的周期结构，逐段乘指数即得，本例以它为精确参照。有一点要说在明处，点阵不满足第二节的无记忆条件，更新方程对它是模型而非精确描述，所以精确参照取直接可验证的物理值，不取更新方程的解。

原子混合把两种材料掺成一种虚构的均匀介质，

$$
\langle \sigma \rangle = p_0 \sigma_0 + p_1 \sigma_1 = 0.5 \times 1 + 0.5 \times 4 = 2.5, \qquad T_{atom} = e^{-2.5 \times 3/4} = e^{-1.875} = 0.1534.
$$

修正马尔可夫模型按 Eqs. (5.79)、(5.81) 与 (5.86) 走。第一步算 $$q$$。点阵的 $$Q_i$$ 在 $$0 \le y \le 1/2$$ 上恒为 1，越界为零，Eq. (5.96) 直接积分，

$$
\tilde{Q}_0 (\sigma_0) = \int_0^{1/2} e^{-y} \, d y = 1 - e^{-1/2} = 0.3935, \qquad \tilde{Q}_1 (\sigma_1) = \int_0^{1/2} e^{-4 y} \, d y = \frac{1 - e^{-2}}{4} = 0.2162,
$$

两个倒数分别为 2.5415 与 4.6261，代入 Eq. (5.79)，

$$
q = 1 \times (2.5415 - 2) + \frac{1}{4} \times (4.6261 - 2) - 1 = 0.5415 + 0.6565 - 1 = 0.1980.
$$

第二步折算关联长度，Eq. (5.76) 给

$$
\lambda_c = \left( \frac{1}{1/2} + \frac{1}{1/2} \right)^{-1} = 0.25, \qquad \lambda_{eff} = q \lambda_c = 0.0495.
$$

第三步算等效截面，代入 Eq. (5.81)，

$$
\sigma_{eff} = \frac{2.5 + 4 \times 0.0495}{1 + 2.5 \times 0.0495} = \frac{2.6980}{1.1238} = 2.4009.
$$

最后取 Eq. (5.86) 的无源解形算透射，

$$
T_{mod} = e^{-2.4009 \times 3/4} = e^{-1.8007} = 0.1652.
$$

参照的一行把 $$q$$ 换成 1，即不作非马尔可夫修正的马尔可夫模型，

$$
\sigma_{eff} = \frac{2.5 + 4 \times 0.25}{1 + 2.5 \times 0.25} = \frac{3.5}{1.625} = 2.1538, \qquad T_{Markov} = e^{-2.1538 \times 3/4} = e^{-1.6154} = 0.1988.
$$

三个数并列，

$$
\langle T \rangle = 0.1643, \qquad T_{mod} = 0.1652, \qquad T_{atom} = 0.1534, \qquad T_{Markov} = 0.1988.
$$

相对精确值，修正马尔可夫模型偏高 $$0.5\%$$，原子混合偏低 $$6.6\%$$，不作修正的马尔可夫模型偏高 $$21\%$$，比原子混合错得更多。以对数尺度计，修正把马尔可夫模型的偏差从 $$0.1909$$ 收回到 $$0.0056$$（按未舍入值计算），收回约九成七，与原子混合相比，对数偏差缩小到约十分之一。回头看 $$q$$ 的作用，点阵统计给出 $$q = 0.1980$$，远小于 1，统计形状的信息经 Eq. (5.79) 进入 $$\lambda_{eff}$$，把等效截面从马尔可夫值 2.1538 推到 2.4009，贴近精确的对数衰减率，$$-\ln 0.1643$$ 除以板厚约 2.41。

两点保留说在明处。参数是挑出来的，换一组厚度或截面比，修正模型的偏差会变大，单指数的理想化在两道透射明显分岔的深度上必然失准，书内对这类模型的定位始终是半定量。点阵统计零方差又违反无记忆条件，Eq. (5.79) 的标定本身带着更新方程作为模型的那层误差，这个例子里它抵消得很干净，不能当作普遍情形。这个算例能演示的是 Levermore、Pomraning 与 Wong (1988) 三条结论里的第一条，均值相同的两种统计，输运结果的差别可以达到本例四个数铺开的这个量级，而一个数的折算就把差距收拢回来。

## 六、本篇收束与系列尾声预告

全章三条路线各有定位。更新方程是非马尔可夫混合的精确框架，积分方程的形状对任意弦长分布成立，对无记忆统计严格，对更一般的统计只能算模型，散射一进来还失去闭合；特殊统计类把框架收窄到可解的程度，类输运方程让非马尔可夫世界有了自己的解析样板；修正马尔可夫模型把统计形状压缩成 Eq. (5.79) 的一个参数，折算成等效截面、等效源与等效关联长度，换回第四篇的求解框架，定位是稳健的半定量近似。

本篇在系列中的位置一句话可以说完。第二篇立起的弦长分布一般框架在此兑现，$$f_i (\xi)$$ 从指数形状松绑之后，前四篇的结论有多少跟着走出来，本篇按节给了清单；马尔可夫世界与非马尔可夫世界之间从此有了可以往返的桥，桥的跨度由一个参数决定。

系列还剩最后一篇。第六篇讲书内第 6 章的杂项结果，通量限界扩散（flux-limited diffusion）、界面强度（interface intensities）、主方程的解法；另加一节系综矩与方差方程，这一主题不在原书内，取自 Pomraning (1996, JQSRT 56:629) 论文，作为本系列的延伸，把实现间方差这条线收拢到终点。

留给读者一句可以上手的话，把第五节的点阵换成任何一条你手里的弦长分布，重算 Eq. (5.79) 的 $$q$$ 与 Eq. (5.81) 的 $$\sigma_{eff}$$，修正马尔可夫模型的全部机器就转起来了。
