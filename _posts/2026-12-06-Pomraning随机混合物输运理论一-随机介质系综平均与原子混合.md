---
title: 'Pomraning随机混合物输运理论（一）：随机介质、系综平均与原子混合'
date: 2026-12-06
permalink: /posts/2026/06/pomraning-stochastic-mixtures-1/
categories: [随机介质与输运理论]
tags: [Pomraning, 系综平均, 原子混合]
series: Pomraning 随机混合物输运理论
series_no: 1
short: 随机介质、系综平均与原子混合
---

# Pomraning随机混合物输运理论（一）：随机介质、系综平均与原子混合

这是随机混合物输运理论系列的第一篇。整个系列逐章精读 G. C. Pomraning 的讲义 *Linear Kinetic Theory and Particle Transport in Stochastic Mixtures*（World Scientific, 1991），把这套理论的主线从头走一遍。本篇覆盖原书第 1 章中必需的最小骨架，以及第 2 章的 2.1、2.2 两节。文中所有公式编号均指原书，记号尽量保持与原书一致，方便随时对照。第 2 章 2.3 节起的线统计内容不在此篇，留给下一篇。

## 一、输运计算为什么会遇到随机介质

介质在真实问题里很少是均匀的。弥散燃料元件中，燃料颗粒以一定的体积份额随机散布在基体材料里，任意一点是颗粒还是基体只有概率意义。惯性约束聚变的内爆后期，界面不稳定性会把壳层材料与燃料搅成断裂云和湍流混合层，任意时刻任意位置是哪种流体同样只知概率。混凝土屏蔽里的骨料与砂浆、沸水堆堆芯里的液态水与水蒸气，都是同一类问题。弥散燃料这个例子是核工程视角的引子，Pomraning 在序言中列举的动机面更宽：核反应堆、混凝土屏蔽、沸水堆两相流、惯性约束聚变、含云大气的辐射传输与烟尘、浑水一类问题（Preface）。

有一个术语必须先说清楚。输运过程本身就是随机的，粒子与介质的碰撞是随机事件，蒙卡方法直接模拟的正是这个随机过程。本书书名里的 stochastic 不指这一层。序言给出区分：nonstochastic 指背景介质的性质作为空间与时间的函数是给定的，或者原则上可以确定性地算出来；stochastic 指介质性质本身只知道统计规律。本系列讨论的永远是后一种情形，粒子输运的随机性那一层则照旧交给方程的线性结构去处理。

## 二、单群输运方程的最小骨架

先固定非随机情形的记号。描述中性粒子输运只需要相空间中的分布函数 $$f(\mathbf{r},E,\boldsymbol{\Omega},t)$$，其中 $$\mathbf{r}$$ 是位置，$$E$$ 是动能，$$\boldsymbol{\Omega}$$ 是单位方向向量，$$t$$ 是时间。$$f$$ 由下式定义（原书 1.2 节）：

$$
dn = f(\mathbf{r},E,\boldsymbol{\Omega},t)\,d\mathbf{r}\,dE\,d\Omega
\tag{1.2}
$$

即 $$dn$$ 是时刻 $$t$$ 位于体积元 $$d\mathbf{r}$$、能量在 $$dE$$ 内、方向在立体角元 $$d\Omega$$ 内的粒子数。输运理论习惯改用强度（intensity）或角通量密度

$$
\psi(\mathbf{r},E,\boldsymbol{\Omega},t) = v\,f(\mathbf{r},E,\boldsymbol{\Omega},t)
\tag{1.49}
$$

其中 $$v$$ 是粒子速率。截面描写粒子与介质的相互作用。粒子走路径长度 $$ds$$ 时被吸收的概率为 $$\sigma_a\,ds$$，被散射的概率为 $$\sigma_s\,ds$$，两者分别定义宏观吸收截面与宏观散射截面（1.2 节）。总截面为二者之和

$$
\sigma(\mathbf{r},E,t) = \sigma_a(\mathbf{r},E,t) + \sigma_s(\mathbf{r},E,t)
\tag{1.22}
$$

发生碰撞后被散射的概率记为

$$
c(E) = \frac{\sigma_s(E)}{\sigma_a(E) + \sigma_s(E)} = \frac{\sigma_s(E)}{\sigma(E)}
\tag{1.23}
$$

无散射时 $$c=0$$，纯散射时 $$c=1$$。总截面直接控制束流衰减：无源无散射介质中沿射线方向的粒子数满足 $$N(s)=N_0\,e^{-\sigma s}$$（Eq. 1.26），粒子平均走过一个平均自由程就发生一次碰撞

$$
\ell = \ell(E) = \frac{1}{\sigma(E)}
\tag{1.29}
$$

独立源由函数 $$S(\mathbf{r},E,\boldsymbol{\Omega},t)$$ 描写，$$S\,d\mathbf{r}\,dE\,d\Omega$$ 是单位时间引入相空间体元的粒子数（1.2 节）。

把以上元件组装起来，粒子数守恒给出线性动能方程即输运方程（原书 1.3 节推导，此处直接给出最终形式）：

$$
\begin{aligned}
\frac{1}{v}\frac{\partial \psi(E,\boldsymbol{\Omega})}{\partial t}
+\boldsymbol{\Omega}\cdot\nabla\psi(E,\boldsymbol{\Omega})
+\sigma(E)\,\psi(E,\boldsymbol{\Omega})
&= S(E,\boldsymbol{\Omega}) \\
&\quad + \int_{0}^{\infty}dE'\int_{4\pi}d\Omega'\;
\sigma_s(E'\rightarrow E,\boldsymbol{\Omega}'\cdot\boldsymbol{\Omega})\,\psi(E',\boldsymbol{\Omega}')
\end{aligned}
\tag{1.51}
$$

逐项看。$$\frac{1}{v}\frac{\partial\psi}{\partial t}$$ 是相空间体元内粒子数的时间变化率。$$\boldsymbol{\Omega}\cdot\nabla\psi$$ 是流动项，$$\boldsymbol{\Omega}\cdot\nabla$$ 应理解为沿 $$\boldsymbol{\Omega}$$ 方向的方向导数（Eq. 1.66），代表粒子沿直线飞行带出或带入强度。$$\sigma\psi$$ 是碰撞移出项，吸收与外散射合在一起按 Eq. (1.22) 计。右端 $$S$$ 是独立源，积分是内散射项，把所有能量 $$E'$$ 与方向 $$\boldsymbol{\Omega}'$$ 散射进入 $$E,\boldsymbol{\Omega}$$ 的贡献求和。方程配入射方向的边界条件与初始条件（Eqs. 1.63 与 1.65），问题即封闭。

本篇反复用的是它的单群（one-group）稳态直角坐标形式，即把时间与能量依赖全部去掉、把 $$E'$$ 积分收进散射核之后的特例：

$$
\boldsymbol{\Omega}\cdot\nabla\psi(\mathbf{r},\boldsymbol{\Omega})+\sigma\,\psi(\mathbf{r},\boldsymbol{\Omega})
= S(\mathbf{r},\boldsymbol{\Omega})
+\int_{4\pi}\sigma_s(\boldsymbol{\Omega}'\cdot\boldsymbol{\Omega})\,\psi(\mathbf{r},\boldsymbol{\Omega}')\,d\Omega'
$$

各向同性散射时散射核退化为常数 $$\sigma_s/4\pi$$。符号约定一段带过：截面正比于概率，量纲为长度的倒数；$$\psi$$ 是单位时间、单位面积、单位立体角（单群下不再有能量）的粒子数；$$\mu=\cos\theta$$ 永远表示方向与固定轴夹角的余弦。本章其余内容，包括积分输运方程（1.4 节，Eq. 1.105）、变分原理（1.5 节）与辐射输运方程（1.6 节），本篇只用到 Eq. (1.105) 的无散射退化形式，后面自然会遇到。

## 三、从确定介质到随机介质：一串定义

现在让介质本身变得不确定。这一节的五条定义是全书的地基：实现、系综平均、淬火与退火、原子混合四条出自原书序言与 2.1、2.2 两节；统计同质与统计各向同性一条是随机场的通用背景，原书正文未用这两个词，n 点关联的语言到 3.2 节才正式出现，齐次统计一词首现于 2.3 节的线统计语境。这里集中排列，每条先给定义，再注明它在书里的位置与物理含义，补写部分会明确标出。

**定义（随机介质与实现）。** 给定一套混合统计规律，按它摆出的一种具体介质排布称为一个实现（realization）。截面场写成 $$\sigma(\mathbf{r},\boldsymbol{\omega})$$，第二个自变量 $$\boldsymbol{\omega}$$ 不是物理坐标，它只是标记当前讨论的是哪一个实现。在固定实现里 $$\sigma(\mathbf{r},\boldsymbol{\omega})$$ 是一个确定的空间函数；换一个实现，同一点上的取值可以不同。散射核与源同理记为 $$\sigma_s(\mathbf{r},E'\rightarrow E,\boldsymbol{\Omega}'\cdot\boldsymbol{\Omega},\boldsymbol{\omega})$$ 与 $$S(\mathbf{r},E,\boldsymbol{\Omega},\boldsymbol{\omega})$$。原书 2.2 节开头的表述是：$$\sigma$$、$$\sigma_s$$、$$S$$ 只在统计或概率意义下已知，在每一空间点与每一时刻取什么值只有概率可言，必须当作随机变量处理；强度 $$\psi$$ 随之也成了随机变量。本书考虑的随机性来源是具体的：背景材料由两种固体或两种不相溶液体随机混合而成，任意点任意时刻只有其中一相以纯态出现，两相不在原子尺度上互溶（2.2 节）。所以每个截面量在任何一点只取两组确定值之一，分别记为 $$\sigma_0,\sigma_{s0},S_0$$ 与 $$\sigma_1,\sigma_{s1},S_1$$，下标 $$i=0,1$$ 标记材料。

**定义（统计同质与统计各向同性）。** 随机场的完整统计描述由各阶关联函数给出。对截面场，$$n$$ 点关联函数指形如

$$
\left\langle \sigma(\mathbf{r}_1,\boldsymbol{\omega})\,\sigma(\mathbf{r}_2,\boldsymbol{\omega})\cdots\sigma(\mathbf{r}_n,\boldsymbol{\omega}) \right\rangle
$$

的量，尖括号的含义由下一条定义给出。介质称为统计同质（statistically homogeneous），若这些关联函数在空间平移下不变，于是各点信息相同，关联只依赖点的相对位置；称为统计各向同性（statistically isotropic），若关联函数在旋转下不变，于是进一步只依赖点间距 $$\lvert \mathbf{r}_i-\mathbf{r}_j \rvert$$。最低的非平庸一层是两点关联函数

$$
C(\mathbf{r},\mathbf{r}') = \left\langle \tilde{\sigma}(\mathbf{r},\boldsymbol{\omega})\,\tilde{\sigma}(\mathbf{r}',\boldsymbol{\omega}) \right\rangle
$$

其中波浪号表示对平均值的偏离，定义见下。这条定义这里只立层级：两点关联刻画材料成块的尺度，更高阶关联刻画更细的结构。原书从 2.3 节起把这套层级沿一条直线具体化成交错段的概率函数，那是下一篇的主题。

**定义（系综平均）。** 系综平均（ensemble average）记作 $$\langle Q \rangle$$，定义为随机量 $$Q$$ 对所有实现的期望值，每个实现按其出现概率加权，即原书 2.2 节所说的 over all possible physical realizations with proper account taken of the probability of occurrence。涨落部分按定义零均值

$$
\langle \tilde{Q} \rangle = 0
\tag{2.3}
$$

任一随机量由此分解为平均与涨落两部分

$$
Q = \langle Q \rangle + \tilde{Q}
\tag{2.4}
$$

必须强调，系综平均是固定位置上的统计平均，不是空间平均。空间平均把不同位置上的值混在一起，抹掉的是空间结构；系综平均站在同一个点上，对所有可能的介质摆位取平均，保住的正是这一点的空间结构。原书 2.2 节只把 $$p_i(\mathbf{r},t)$$ 定义为在 $$\mathbf{r}$$ 处 $$t$$ 时刻找到材料 $$i$$ 的概率。对统计同质介质 $$p_i$$ 不随位置变化，数值上等于体积份额；这一等价原书到第 3 章的马尔可夫设定下才落到公式，属于后续篇的内容。

**定义（淬火与退火）。** 求系综平均强度 $$\langle\psi\rangle$$ 有两条路线。第一条：把介质冻结在每一个实现上，对每个实现解一个完全确定的输运问题，再把所有实现的解按出现概率平均。原书序言把这条路线描述得很清楚：由已知统计生成一个实现，此时方程化为普通确定性输运问题，原则上可解析或数值求解；对所有实现重复，再对解作带权平均（Preface）。第二条：不逐实现求解，而是把统计信息直接揉进方程，导出以 $$\langle\psi\rangle$$ 为未知量的小型确定性方程组，一次求解到位。序言称第一条路线在实现数目无穷时需要无穷多次确定性计算，称第二条路线为 highly desirable 的替代方案。统计物理里对无序系统的这两类操作分别叫淬火（quenched）与退火（annealed）处理，Pomraning 的书里没有用这两个词，但 Preface 与 2.2 节描述的两条路线正与之对应：逐实现求解再平均是淬火，统计进方程一次求解是退火。整个系列做的都是退火一侧，淬火路线的价值在于它定义了正确答案。

**定义（原子混合）。** 对二元随机混合物，任一截面量 $$Q$$ 的系综平均按材料概率加权

$$
\langle Q \rangle = p_0\,Q_0 + p_1\,Q_1
\tag{2.17}
$$

其中 $$Q$$ 可以是 $$\sigma$$、$$\sigma_s$$、$$S$$，$$p_i(\mathbf{r},t)$$ 是在 $$\mathbf{r}$$ 处 $$t$$ 时刻找到材料 $$i$$ 的概率，归一条件 $$p_0+p_1=1$$ 见 Eq. (2.13)。按 Eq. (2.17) 加权平均后的均匀化截面等于把两相材料按体积份额揉在一起，这就是原子混合（atomic mix）近似所用的截面。原书 2.2 节解释了这个名称：该描述对块体尺寸趋于零的混合物是恰当的，而物理上最小的块体是单个原子。还有一点原书特别强调，Eq. (2.17) 的定义不依赖原子混合近似本身，无论交叉关联项如何处理它都成立，它是二元混合物问题里系综平均的普遍表达式（2.2 节末段）。

## 四、系综平均方程与交叉关联项

这是本篇的核心。把上一节的定义用起来，对输运方程逐项取系综平均，看多出什么。

**简化设置。** 取稳态、无散射情形，并固定一个方向 $$\boldsymbol{\Omega}$$。把 $$\boldsymbol{\Omega}\cdot\nabla$$ 看作方向导数，沿射线引入路程坐标 $$s$$，Eq. (1.51) 退化为一维常微分方程（2.2 节；能量与方向自变量成为参数，全部省略）：

$$
\frac{d\psi(s)}{ds} + \sigma(s)\,\psi(s) = S(s)
\tag{2.1}
$$

定义域取 $$0 \le s < \infty$$，边界条件为

$$
\psi(0) = \psi_0
\tag{2.2}
$$

$$\sigma$$ 与 $$S$$，以及可能还有 $$\psi_0$$，都是随机变量，故 $$\psi(s)$$ 也是随机变量。

**逐步推导。** 对 Eq. (2.1) 两边取系综平均。第一步用到线性：求导是对 $$s$$ 的，平均是对 $$\boldsymbol{\omega}$$ 在固定 $$s$$ 处的，两种操作次序可交换，故 $$\langle d\psi/ds \rangle = d\langle\psi\rangle/ds$$，源项同样给出 $$\langle S\rangle$$。第二步处理乘积 $$\sigma\psi$$，乘积的平均不等于平均的乘积，按 Eq. (2.4) 展开两个因子：

$$
\sigma\,\psi = \bigl(\langle\sigma\rangle+\tilde{\sigma}\bigr)\bigl(\langle\psi\rangle+\tilde{\psi}\bigr)
= \langle\sigma\rangle\langle\psi\rangle + \langle\sigma\rangle\tilde{\psi} + \tilde{\sigma}\langle\psi\rangle + \tilde{\sigma}\tilde{\psi}
$$

取平均后中间两项因 Eq. (2.3) 的零均值条件消失，只剩

$$
\langle\sigma\,\psi\rangle = \langle\sigma\rangle\langle\psi\rangle + \langle\tilde{\sigma}\tilde{\psi}\rangle
$$

合并起来就是系综平均方程（原书 Eq. 2.5）：

$$
\frac{d\langle\psi\rangle}{ds} + \langle\sigma\rangle\,\langle\psi\rangle + \langle\tilde{\sigma}\tilde{\psi}\rangle = \langle S\rangle
\tag{2.5}
$$

边界条件同样取平均（原书 Eq. 2.6）：

$$
\langle\psi(0)\rangle = \langle\psi_0\rangle
\tag{2.6}
$$

**逐项解释。** $$d\langle\psi\rangle/ds$$ 是平均强度沿射线的流动，形式上与非随机方程的对应项一模一样。$$\langle\sigma\rangle\langle\psi\rangle$$ 是用平均截面衰减平均强度，若介质处处等于平均截面，方程到此为止就是普通输运方程。$$\langle S\rangle$$ 是平均源。多出来的 $$\langle\tilde{\sigma}\tilde{\psi}\rangle$$ 是截面涨落与强度涨落在同一点上的交叉关联（cross correlation）项，它是介质随机性留给方程的全部痕迹，也是整个系列的真正主角。若把 Eq. (2.5) 改写为 $$d\langle\psi\rangle/ds + \langle\sigma\rangle\langle\psi\rangle = \langle S\rangle - \langle\tilde{\sigma}\tilde{\psi}\rangle$$，可以看到交叉项的符号直接决定平均强度比原子混合衰减得快还是慢。原书 2.2 节还给出同一方程的含时版本，多出的只是含时项

$$
\frac{1}{v}\frac{\partial\langle\psi\rangle}{\partial t} + \frac{\partial\langle\psi\rangle}{\partial s} + \langle\sigma\rangle\langle\psi\rangle + \langle\tilde{\sigma}\tilde{\psi}\rangle = \langle S\rangle
\tag{2.8}
$$

**淬火路线在此处的形态。** 无散射时 Eq. (2.1) 可以沿射线积分出来，每个实现都有显式解，即原书 Eq. (2.7)，它正是 Eq. (1.105) 在无散射时的退化：

$$
\psi(s) = \psi_0\exp\left[-\int_{0}^{s}ds'\,\sigma(s')\right]
+ \int_{0}^{s}ds'\,S(s')\exp\left[-\int_{s'}^{s}ds''\,\sigma(s'')\right]
\tag{2.7}
$$

对右端取系综平均即得 $$\langle\psi(s)\rangle$$，但指数里的 $$\sigma(s')$$ 是随实现变化的整条路径上的函数，它的平均依赖路径上所有点之间的联合统计。原书特别指出，Eq. (2.7) 中 $$\psi_0$$ 与 $$\sigma$$、$$S$$ 与 $$\sigma$$ 联合出现，所以各随机量之间的关联信息是必需的（2.2 节）。这就是淬火路线昂贵的原因：它要的不是平均截面，而是介质沿线的全部几何统计。

**交叉关联为什么一般不为零。** 在固定点上，$$\tilde{\sigma}$$ 标记的是该点的材料身份：正值意味着此处是高截面相，负值意味着低截面相。$$\tilde{\psi}$$ 给出该点强度对平均强度的偏离。两者由同一个输运方程耦合，不会独立。设想强吸收颗粒散在透明基体里，颗粒是光学厚（optically thick）的一相：落在颗粒内部的那部分实现里，当地强度被额外吸收压低，于是 $$\tilde{\sigma}>0$$ 的实现倾向于 $$\tilde{\psi}<0$$，乘积 $$\tilde{\sigma}\tilde{\psi}<0$$ 的实现权重占优，交叉项取负值。负的 $$\langle\tilde{\sigma}\tilde{\psi}\rangle$$ 在 Eq. (2.5) 右端贡献一个正的补偿项，平均强度比用平均截面预言的衰减更慢。原书 2.2 节末段的论证正是这个方向：稀疏而光学厚的高吸收块混在近透明基体中时，粒子大多从块与块的缝隙里穿过去，真实透射良好，而舍弃交叉项的方程只会按 $$1/\langle\sigma\rangle$$ 的尺度给出指数衰减，$$\langle\sigma\rangle$$ 又被高吸收相抬得很大，于是预言几乎无透射。书中的结论是，忽略交叉项将总是低估粒子对随机混合物的透射（2.2 节）。

**闭合问题。** Eq. (2.5) 还不是一个可以求解的方程：想知道 $$\langle\psi\rangle$$，得先算出 $$\langle\tilde{\sigma}\tilde{\psi}\rangle$$，而它含着未知的 $$\tilde{\psi}$$。原书把这说成任务所在：需要把交叉关联项用 $$\langle\psi\rangle$$ 表出或近似掉，才能得到闭合的表述（2.2 节）。若试图继续推层级，把 Eq. (2.1) 乘上 $$\sigma$$ 再平均，只会冒出更高阶的关联，方程越推越多。第 3 章的平滑法（method of smoothing）与 Liouville 主方程是书中对付它的两条正路，分别留给本系列第三篇。

**原子混合方程。** 最简单的闭合是直接舍弃交叉项。对无散射情形，Eq. (2.8) 丢掉 $$\langle\tilde{\sigma}\tilde{\psi}\rangle$$ 得（原书 Eq. 2.10）

$$
\frac{1}{v}\frac{\partial\langle\psi\rangle}{\partial t} + \frac{\partial\langle\psi\rangle}{\partial s} + \langle\sigma\rangle\langle\psi\rangle = \langle S\rangle
\tag{2.10}
$$

其中（原书 Eqs. 2.11 至 2.13）

$$
\langle\sigma(s,t)\rangle = p_0(s,t)\,\sigma_0(s,t) + p_1(s,t)\,\sigma_1(s,t)
\tag{2.11}
$$

$$
\langle S(s,t)\rangle = p_0(s,t)\,S_0(s,t) + p_1(s,t)\,S_1(s,t)
\tag{2.12}
$$

$$
p_0(s,t) + p_1(s,t) = 1
\tag{2.13}
$$

含散射的一般情形对完整方程组 Eqs. (1.51)、(1.63)、(1.65) 取平均，同时舍弃两个交叉关联项 $$\langle\tilde{\sigma}\tilde{\psi}\rangle$$ 与 $$\langle\tilde{\sigma}_s\tilde{\psi}\rangle$$，得原子混合输运方程（原书 Eq. 2.14）：

$$
\begin{aligned}
\frac{1}{v}\frac{\partial\langle\psi(E,\boldsymbol{\Omega})\rangle}{\partial t}
+\boldsymbol{\Omega}\cdot\nabla\langle\psi(E,\boldsymbol{\Omega})\rangle
+\langle\sigma(E)\rangle\,\langle\psi(E,\boldsymbol{\Omega})\rangle
&= \langle S(E,\boldsymbol{\Omega})\rangle \\
&\quad + \int_{0}^{\infty}dE'\int_{4\pi}d\Omega'\;
\langle\sigma_s(E'\rightarrow E,\boldsymbol{\Omega}'\cdot\boldsymbol{\Omega})\rangle\,
\langle\psi(E',\boldsymbol{\Omega}')\rangle
\end{aligned}
\tag{2.14}
$$

边界条件与初始条件为（原书 Eqs. 2.15 与 2.16；$$\Gamma$$ 是入射边界上给定的强度，$$\Lambda$$ 是初始时刻给定的强度分布，分别见 Eqs. 1.63 与 1.65，$$\mathbf{n}$$ 是表面单位外法向量）

$$
\langle\psi(\mathbf{r}_s,E,\boldsymbol{\Omega},t)\rangle = \langle\Gamma(\mathbf{r}_s,E,\boldsymbol{\Omega},t)\rangle,
\qquad \mathbf{n}\cdot\boldsymbol{\Omega} < 0
\tag{2.15}
$$

$$
\langle\psi(\mathbf{r},E,\boldsymbol{\Omega},0)\rangle = \langle\Lambda(\mathbf{r},E,\boldsymbol{\Omega})\rangle
\tag{2.16}
$$

注意散射项的因子化：内散射项里 $$\langle\sigma_s\rangle$$ 与 $$\langle\psi\rangle$$ 是同一空间点上、两组不同相空间自变量的量的乘积平均被写成了平均的乘积，被丢掉的正是这个同点关联 $$\langle\tilde{\sigma}_s\tilde{\psi}\rangle$$。原子混合方程与非随机输运方程形式完全相同，只是截面与源换成按 Eq. (2.17) 加权的平均值，所以它的好用程度与非随机问题一样。代价在下一节讨论。

## 五、原子混合近似什么时候精确

原子混合在两种已知情形下精确成立。

第一个是平凡的严格极限：两相截面全等，$$\sigma_0=\sigma_1$$、$$\sigma_{s0}=\sigma_{s1}$$、$$S_0=S_1$$。此时 $$\sigma$$ 不随实现变化，$$\tilde{\sigma}$$ 恒为零，Eq. (2.5) 中的交叉项严格消失，Eq. (2.10) 不再是近似而是精确方程。这当然不是有物理内容的情形，它只是标定了近似的一个不动点：介质无随机性时原子混合无误差。

第二个是有物理内容的渐近精确：混合块的特征弦长（chord length）$$\Lambda_i$$ 远小于该相中的粒子平均自由程，即（原书 Eq. 2.9）

$$
\frac{\Lambda_i}{\ell_i} = \sigma_i\,\Lambda_i \ll 1, \qquad i = 0,1
\tag{2.9}
$$

弦长指随机切割某相材料所得碎片线段的平均长度，其严格定义在下一篇的线统计里。Eq. (2.9) 的含义是，任何一条射线穿过一相碎片的路程都短到不足以发生一次碰撞，粒子看到的只是两相的快速交替采样，介质在输运尺度上退化为按份额混合的均匀介质。原书 2.2 节的表述是：物理上清楚，交叉关联项在弦长远小于平均自由程时可以忽略，并且第 4 章将用渐近分析给出数学证明。第四篇会走到那里：4.3 节对一般模型作渐近分析，证明当关联长度趋于零时 Eq. (2.14) 以小参数 $$\epsilon$$ 的一阶精度成立，$$\epsilon$$ 度量关联长度与两相中最短平均自由程之比。

离开这两个极限，原子混合的误差没有保证。上节末尾已经引过原书的判断：块体在平均自由程尺度上不再小时，忽略交叉项会带来大的误差，方向上总是低估透射（2.2 节）。下一节的算例把这句话变成数字。

## 六、两个手算算例

两个例子都不需要任何计算工具，目的是把前面的定义与结论逐一落到数字上。

### 例一：固定点上的截面场

取单群无散射两相介质，颗粒相（材料 1）截面 $$\sigma_1 = 5.0$$，基体相（材料 0）截面 $$\sigma_0 = 0.1$$，无散射下吸收截面与总截面同值，两相概率各半，$$p_0 = p_1 = 1/2$$。沿 $$x$$ 轴把介质切成等宽 $$\Delta$$ 的八个单元，摆出两个实现，每个单元里填该实现的总截面取值：

| 单元编号 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| 实现A（$$\boldsymbol{\omega}=\mathrm{A}$$） | 0.1 | 5.0 | 5.0 | 0.1 | 0.1 | 5.0 | 5.0 | 0.1 |
| 实现B（$$\boldsymbol{\omega}=\mathrm{B}$$） | 5.0 | 0.1 | 0.1 | 5.0 | 5.0 | 0.1 | 0.1 | 5.0 |

实现A的颗粒占单元 1、2、5、6，实现B的颗粒占单元 0、3、4、7，两行各自的颗粒单元数都是四个，与份额一半一致。两个实现就是两条定义：同一套统计规律，两次具体摆位。

站在固定点 $$x^{\ast}$$，设它落在单元 3 内。实现A里这里是基体，截面读数 $$\sigma(x^{\ast},\mathrm{A}) = 0.1$$；实现B里这里是颗粒，读数 $$\sigma(x^{\ast},\mathrm{B}) = 5.0$$。系综平均为

$$
\langle\sigma(x^{\ast})\rangle = \frac{1}{2}\times 5.0 + \frac{1}{2}\times 0.1 = 2.55
$$

涨落分别为 $$\tilde{\sigma}(x^{\ast},\mathrm{A}) = -2.45$$ 与 $$\tilde{\sigma}(x^{\ast},\mathrm{B}) = +2.45$$，满足零均值条件 Eq. (2.3)。再演示两点关联的读法。取相邻单元 3 与 4 的截面乘积：实现A给出 $$0.1\times 0.1 = 0.01$$，实现B给出 $$5.0\times 5.0 = 25.0$$，系综平均为 $$12.505$$，而两点各自的平均值之积为 $$2.55^2 = 6.5025$$，协方差为 $$6.0025$$，显著为正。正的来源一眼可见：颗粒是成块的，本构造的两个实现里单元 3 与单元 4 的材料身份都相同，相邻两点的截面完全同涨同落，这是成块效应的极端表现。两点关联函数 $$C(\mathbf{r},\mathbf{r}')$$ 量的正是这个倾向随间距的衰减，它定义了介质里块的特征尺度。

最后看交叉项的符号如何在本例中浮现。实现B里 $$x^{\ast}$$ 处是强吸收颗粒，从边界一路过来的强度在这里被压得比平均更低，于是 $$\tilde{\sigma}>0$$ 与 $$\tilde{\psi}<0$$ 在同一个点上出现；实现A里情形相反，$$\tilde{\sigma}<0$$ 搭配 $$\tilde{\psi}>0$$。两种实现里乘积 $$\tilde{\sigma}\tilde{\psi}$$ 都取负值，故 $$\langle\tilde{\sigma}\tilde{\psi}\rangle<0$$。这正是第四节论证的机制：材料身份与通量压制在同一点上相关，乘积的平均回不到平均的乘积。

### 例二：两种平均的透射率差别

介质换成一维纯吸收无源棒，棒长取 $$L=1$$，长度单位任选，入射强度 $$\psi_0=1$$。对每个实现，Eq. (2.7) 的第一项给出透射率

$$
T(\boldsymbol{\omega}) = \exp\left[-\int_{0}^{L}\sigma(s',\boldsymbol{\omega})\,ds'\right]
$$

淬火路线的答案是对 $$T(\boldsymbol{\omega})$$ 作系综平均，原子混合路线的答案是 $$\exp(-\langle\sigma\rangle L)$$。为了让两条路线都能手算，取一个极端构造：每个实现是整根均匀的一种材料，掷硬币决定是颗粒还是基体，各半。此时光学厚度只有两个取值，透射率的系综平均为

$$
\langle T\rangle = \frac{1}{2}\,e^{-5.0\times 1} + \frac{1}{2}\,e^{-0.1\times 1} = \frac{0.0067 + 0.9048}{2} \approx 0.456
$$

原子混合路线按 Eq. (2.11) 取 $$\langle\sigma\rangle = 2.55$$，给出

$$
T_{\mathrm{am}} = e^{-2.55\times 1} \approx 0.078
$$

平均意义上的透射约为原子混合预言的六倍。差别来自指数函数的凸性：$$e^{-\sigma L}$$ 作为 $$\sigma$$ 的函数二阶导数恒正，是凸函数，Jensen 不等式立刻给出 $$\langle T\rangle \ge e^{-\langle\sigma\rangle L}$$，即对透射率先平均永远不低于先平均截面再衰减，等号只在截面无涨落时成立。光学厚度涨落越大，两条路线离得越远；把 $$L$$ 加长，$$\langle T\rangle$$ 由透光的那一半实现主导而缓慢下降，$$T_{\mathrm{am}}$$ 却指数式归零，差距进一步拉大。

这个构造是把原书 2.2 节末段的论证做成了数字：稀疏光学厚块混在近透明基体中，真实混合物透射良好，原子混合按 $$1/\langle\sigma\rangle$$ 的尺度衰减而预言几乎全吸收。构造本身是教学用的极端情形，书中并未给出这个算例，但它的定性结论与原书论证完全一致，且数值上可复核。需要说明的是，凸性论证只对本例这类纯吸收透射量有效：不管哪种相成片，误差的大小要靠具体统计来算，方向则由凸性固定为原子混合低估透射，这正是后面几篇精确理论要量化的问题。

## 七、本系列目录与原书章节对照

全系列按原书章节顺序共六篇：

1. 第一篇（本篇）：随机介质、系综平均与原子混合，原书第 1 章与第 2 章 2.1、2.2 节
2. 第二篇：一条线上的随机几何——交错段统计与马尔可夫（Markovian）混合，原书 2.3 节
3. 第三篇：无散射马尔可夫混合的精确理论——平滑法与 Liouville 主方程，原书第 3 章
4. 第四篇：含散射的马尔可夫混合——一般模型、渐近极限与原子混合的证明，原书第 4 章
5. 第五篇：非马尔可夫混合——交错更新过程与积分表述，原书第 5 章
6. 第六篇：通量限界扩散、界面强度与主方程解法，原书第 6 章

与原书的对应关系如下表，便于随时回查：

| 篇 | 原书位置 | 内容要点 |
|---|---|---|
| 一（本篇） | 第 1 章；2.1、2.2 节 | 输运方程骨架；实现、系综平均、淬火与退火、原子混合；交叉关联项与 Eqs. 2.5、2.14 |
| 二 | 2.3 节 | 线上交错段统计；$$q_i$$、$$r_i$$、$$Q_i$$、$$R_i$$、$$T_i$$ 概率函数；马尔可夫几何 |
| 三 | 3.1 至 3.5 节 | 无散射；平滑法；Liouville 主方程；简化模型；光学深度分布 |
| 四 | 4.1 至 4.5 节 | 含散射的一般模型；渐近极限（原子混合、扩散、重整化）；特定问题类的精确处理 |
| 五 | 5.1 至 5.4 节 | 交错更新过程；积分方程表述；特殊统计类；修正马尔可夫模型 |
| 六 | 6.1 至 6.4 节 | 通量限界扩散；界面强度；主方程的解析与数值解法 |

本篇的主体内容可在原书第 1 章与第 2 章前两节内复核，统计同质与统计各向同性一条属作者补写的随机场背景，两点关联层级的原书出处见 3.2 节。参考书：G. C. Pomraning, *Linear Kinetic Theory and Particle Transport in Stochastic Mixtures*, World Scientific, Singapore, 1991。
