---
title: 'Pomraning随机混合物输运理论（四）：含散射马尔可夫混合——LP模型与渐近极限'
date: 2026-12-06
permalink: /posts/2026/06/pomraning-stochastic-mixtures-4/
categories: [随机介质与输运理论]
tags: [Pomraning, 马尔可夫过程, 散射, 渐近极限]
series: Pomraning 随机混合物输运理论
series_no: 4
short: 含散射马尔可夫混合——LP模型与渐近极限
---

# Pomraning随机混合物输运理论（四）：含散射马尔可夫混合——LP模型与渐近极限

这是随机混合物输运理论系列的第四篇，进入原书第 4 章 Markovian Mixtures with Scattering，4.2 至 4.5 四节全读，4.1 是原书自带的全章摘要，内容并入本篇开头的导览。前三篇的脉络一句话可以收拢：第一篇立起系综平均方程 Eq. (2.5)（第一篇），闭合问题钉在截面涨落与强度涨落的交叉关联项上；第二篇备好介质的几何统计，尽头是马尔可夫混合（Markovian mixing），弦长指数分布与转移率 $$\lambda_0$$、$$\lambda_1$$ 概括全部线统计；第三篇在无散射、定常的设定下让平滑法与 Liouville 主方程两条路线会师于同一个精确解，并留下两件产品，简化模型的有效量（effective quantities）与光学深度（optical depth）分布。本篇把散射请回方程，上一章的两条路线在这里都要重新受审。第三篇篇末预告的三个方向，一般近似模型、渐近极限与重整化输运方程，分别落在 4.2、4.3 与 4.4 三节；4.5 节的受限精确处理是预告之外多出的一节。文中公式编号全部指原书第 4 章，从 Eq. (4.1) 起，第六节算例的自制编号 (6.1) 至 (6.7) 除外；引用前三篇时按 (2.5)、(3.201) 这类编号随文注明篇次。

## 一、本章的任务：把散射请回来

第 3 章的结论压缩成一句：在无散射、定常、二元马尔可夫混合的设定下，随机输运的闭合问题有精确答案，形式也出奇地干净。支撑这个结论的是两件工具。平滑法（method of smoothing）把交叉关联项按两相截面差的幂次排成级联级数，靠小涨落截断取得实用形态；Liouville 主方程（Liouville master equation）利用无散射方程沿射线的初值结构，把问题写成联合马尔可夫过程，直接得到精确方程组。本章把设定放宽到一般情形：时间依赖与散射相互作用同时在场，混合统计仍是马尔可夫的。两条既有路线在散射面前的命运必须重新裁定，审查结果是书内明言的双重否定：平滑法原则上可用，代数上复杂到无法使用；主方程在散射面前失去精确性，原因是结构性的。

两条否定的机理值得说透，它们决定全章的走向。平滑法的失效是技术性的。形式推导不需要任何改动，把含散射的平均算符取逆就能写下与第 3 章同构的形式解，麻烦出在算符的逆上：平均算符一旦含散射积分项，即便是均匀、定常的介质，它的逆也涉及连续谱（continuous spectrum）与相应的奇异本征函数（singular eigenfunctions），级数各项的实际求值繁琐到给不出有用的结果。主方程的失效是结构性的，观察出自 Vanderhaegen 与 Deutsch (1989)。无散射时输运沿射线是初值问题（initial value problem），空间坐标扮演时间的角色，知道入射强度与沿途的材料序列便唯一确定下游，这份确定性配上混合的无记忆性，恰是一个联合马尔可夫过程。散射一来，方向之间经积分散射算符耦合，任一方向的解牵连所有方向的边界条件，而这些条件又加在系统的两端，方程从初值问题变成边值问题（boundary value problem），解不再由某个初始状态沿单一参数演化生成。输运过程由此不再是马尔可夫过程，它与混合过程合成的联合过程同样不是，主方程的精确地位随之丧失。换一个角度，散射还改变了随机变量的类型：内部源给定材料后取确定值，强度给定材料后却是连续随机变量，那个由材料序列完全决定的确定量不复存在，统计描述必须容纳一条连续的分布。

否定归否定，本章并不从零另起。书内的选择是让两件旧工具以降格的姿态继续工作：平滑法的级数被弃用，主方程则从精确方法改作近似手段，唯一的近似是把入射散射项（inscattering）里的强度当作内部源一样的两态离散随机量处理，用各相内的条件系综平均（conditional ensemble average）顶替连续取值，由此得到本章的主体模型，文献中通称 Levermore-Pomraning 模型，下文简称 LP 模型。这条续用主方程的思路出自 Levermore (1986) 以及 Levermore、Pomraning 与 Wong (1988、1989) 的工作。模型的成色用两头来担保，一头是极限行为，所有已知极限下都给出正确结果，离开极限仍然稳健；另一头是 4.3 节的渐近分析，把模型与原子混合的关系做成数学命题。下面按节预览全章。

4.2 节给出一般近似模型。推导沿主方程机制走完，产出关于两相条件平均强度 $$\psi_0$$ 与 $$\psi_1$$ 的耦合输运方程组，平均强度由两者按态概率加权合成；随机边界条件与随机初始条件也在这套框架内自然容纳。主方程的推导只给了模型一个来历，本节后半还有第二条更能暴露结构的推导，两条路殊途同归，近似的确切含义因此看得更清楚。

4.3 节处理渐近极限（asymptotic limits），对 LP 模型逐类取极限，考察各种参数体制下它退化到什么。全系列读者最关心的结果在这里：原子混合极限。原子混合自第一篇的 Eq. (2.10)（第一篇）起一直是最粗糙也最常用的平均描述，本节证明当混合统计的相关长度趋于零时，LP 模型的解按渐近意义收敛到原子混合方程。平均强度的主导行为由此获得数学证明，不再是一条凭直觉沿用的假定。本节同时把二元模型推广到任意多种材料成分的马尔可夫混合。

4.4 节走向重整化输运方程（renormalized transport equations）。把多材料混合描述按特定方式标度（scaling），得到整族复杂度与精度一同折减的简化输运描述。重整化这个名称点出用意：把散射环境下的统计效应收进方程的系数，非随机输运方程的既有解法得以继续可用。第 3 章简化模型一节构造的有效量 Eqs. (3.151) 与 (3.160)（第三篇）在本章以一般化的形态重现，两条相互独立的推导落在同一组系数上，是这组有效量并非临时拼凑的最好证据。

4.5 节以一类受限问题的精确处理收尾：时间无关、平面（planar）或杆（rod）几何、以系统的光学尺寸（optical size）为唯一随机参数。在这类问题里，含散射的精确统计表述存在且形式相对简单。全章在近似模型之外保留了一处可以严格验算的结果，LP 模型也随之多出一把检验的尺子。

记号沿全系列清点。混合统计是马尔可夫的，两相以指标 0 与 1 标记，态概率为 $$p_i(\mathbf{r}, t)$$；转移率 $$\lambda_i$$ 按原书允许依赖位置、方向与时间，含义仍是粒子沿 $$\boldsymbol{\Omega}$$ 行进 $$ds$$ 时以概率 $$ds / \lambda_i$$ 转入另一相，转移既可以因为下游处已是另一种材料，也可以因为时间 $$dt = ds / v$$ 内原地的材料换了身份。两相各自的总截面、散射截面与源记作 $$\sigma_i$$、$$\sigma_{si}$$ 与 $$S_i$$，散射核写作 $$\sigma_{si}(E' \rightarrow E, \boldsymbol{\Omega}' \cdot \boldsymbol{\Omega})$$。原书把一般模型写在含能量变量的普遍形态上，本系列按前三篇的约定以单群语言叙述，单群版是普遍形态的直接特例，不改变方程结构。系综平均记号沿用 $$\langle \cdot \rangle$$，原子混合（atomic mix）仍指截面与源按份额加权、空间结构被抹平的平均描述。第 3 章的两件产品，平均透射经光学深度分布的一次积分 Eq. (3.201) 与有效量 Eqs. (3.151) 与 (3.160)，均在第三篇导出，本章渐近极限与重整化两节将直接取用。

## 二、一般近似模型

4.2 节从原书 Eq. (1.51) 的普遍线性输运方程出发，时间、能量与散射全数在场。第一步把方程拆成平均与涨落两半，写成 $$L \psi + M \psi = \langle S \rangle + q$$ 的形式。$$L$$ 是平均输运算子，由时间导数项、输运项、平均总截面项与平均散射积分项组成；$$\langle S \rangle$$ 是平均源；$$q = S - \langle S \rangle$$ 与 $$M$$ 分别是源与截面的涨落部分，后者的两项恰好是各自的截面或散射核减去各自的平均。这一步只是记号重组，没有引入近似，却是后面一切推导的共同起点。

平滑法先接受检验。做法与第 3 章逐字相同，取系综平均后用算符代数把交叉关联项组织成级联级数，得到的形式解在结构上与 Eqs. (3.15) 至 (3.17)（第三篇）完全一样，级数各项由平均算符的逆 $$L^{-1}$$ 与涨落算符的组合构成。差别藏在 $$L^{-1}$$ 里。无散射、定常时它是一个沿射线的显式积分，级数可以逐项求值；含散射后，即使介质均匀、定常，$$L^{-1}$$ 的谱除离散部分外还含连续谱，逆算符要用奇异本征函数展开，书内此处引 Case 与 Zweifel (1967) 的经典处理，级数各项的实际计算繁琐到没有实用价值。书内的裁决干脆：平滑法在散射环境下原则上合法，实际上不可用。

主方程改作近似工具接受第二次检验。把入射散射项与内部源并排看，两者在方程里的形式相似，随机性质却不同。内部源是两态离散随机变量，给定材料 $$i$$ 便取确定值 $$S_i$$；散射核同样是两态离散随机变量，它乘着的强度却不是，给定材料 $$i$$，$$\psi$$ 仍取连续的一串值。主方程机制要求方程中的随机量以两态离散的面貌出现，近似因此只有一处：把入射散射项里的连续随机变量 $$\psi(E', \boldsymbol{\Omega}')$$ 换成两态离散量，取值取各相内的条件系综平均 $$\psi_0$$ 与 $$\psi_1$$。此后主方程的推导原样运转，产出关于 $$\psi_0$$ 与 $$\psi_1$$ 的两条耦合输运方程，这就是 LP 模型。近似的地位不能只靠来历正当来支撑，4.3 节的渐近分析将从极限一头落实它；本节先沿主方程把推导走完，再给出那条更能暴露模型结构的第二条推导。

推导从平均方程的缺口看起。把 Eq. (4.1) 逐项取系综平均，$$L$$ 只由平均截面构成，属于非随机算符，与平均运算可以交换次序，于是

$$
L \langle \psi \rangle + \langle M \psi \rangle = \langle S \rangle ,
$$

涨落算符的平均按 Eq. (4.4) 展开为

$$
\langle M \psi \rangle = \left[ \langle \sigma \psi \rangle - \langle \sigma \rangle \langle \psi \rangle \right] - \int_{4 \pi} d \boldsymbol{\Omega}' \, \left[ \langle \sigma_s (\boldsymbol{\Omega}' \cdot \boldsymbol{\Omega}) \, \psi (\boldsymbol{\Omega}') \rangle - \langle \sigma_s (\boldsymbol{\Omega}' \cdot \boldsymbol{\Omega}) \rangle \langle \psi (\boldsymbol{\Omega}') \rangle \right] ,
$$

两个方括号都是截面涨落与强度涨落的乘积平均，即第一篇 Eq. (2.5)（第一篇）钉住闭合问题的那类交叉关联项（cross-correlation term），散射在这里多出一条入射方向上的乘积。这条乘积的原件是入射散射项

$$
\text{Inscattering} = \int_{4 \pi} d \boldsymbol{\Omega}' \, \sigma_s (\boldsymbol{\Omega}' \cdot \boldsymbol{\Omega}) \, \psi (\boldsymbol{\Omega}') ,
\tag{4.10}
$$

截面与强度的乘积平均在形式上可以按材料身份精确拆解，给定材料 $$i$$ 时截面取确定值，$$\langle \sigma_s \psi \rangle = p_0 \sigma_{s0} \psi_0 + p_1 \sigma_{s1} \psi_1$$，难处转移到条件平均强度的方程如何闭合。LP 模型的处理正是导言交代的那一处近似，在 Eq. (4.10) 里把随实现连续取值的 $$\psi (\boldsymbol{\Omega}')$$ 换成两态离散量，随机截面乘随机强度的平均换成两态截面乘条件平均强度的组合。下面沿主方程把这一步落成方程。

主方程的推导需要一个联合概率密度（joint probability density）。定义 $$P_i (\psi , \mathbf{r}, \boldsymbol{\Omega}, t) \, d \psi$$ 为 $$\mathbf{r}$$ 处、$$t$$ 时刻找到材料 $$i$$ 且强度解落在 $$\psi$$ 与 $$\psi + d \psi$$ 之间的联合概率，与第三篇主方程的概率密度是同一对象，概率变量由动力学状态换成强度本身。按导言的约定，以下各式取单群形态，能量变量与能量积分一并省去，普遍形态见原书。两条耦合方程为

$$
\left( \frac{1}{v} \frac{\partial}{\partial t} + \boldsymbol{\Omega} \cdot \nabla \right) P_0 - \frac{\partial}{\partial \psi} \left\{ \left[ \sigma_0 \psi + \left( C_0 - \sigma_0 \right) \psi_0 - S_0 \right] P_0 \right\} = \frac{P_1}{\lambda_1} - \frac{P_0}{\lambda_0} ,
\tag{4.11}
$$

$$
\left( \frac{1}{v} \frac{\partial}{\partial t} + \boldsymbol{\Omega} \cdot \nabla \right) P_1 - \frac{\partial}{\partial \psi} \left\{ \left[ \sigma_1 \psi + \left( C_1 - \sigma_1 \right) \psi_1 - S_1 \right] P_1 \right\} = \frac{P_0}{\lambda_0} - \frac{P_1}{\lambda_1} ,
\tag{4.12}
$$

其中材料 $$i$$ 的碰撞算符（collision operator）定义为

$$
C_i = \sigma_i - \int_{4 \pi} d \boldsymbol{\Omega}' \, \sigma_{si} (\boldsymbol{\Omega}' \cdot \boldsymbol{\Omega}) \, (\cdot) ,
\tag{4.13}
$$

逐项辨认 Eq. (4.11)。左端第一项是概率密度在物理空间沿射线的输运，第二项是强度空间上的 Liouville 输运项。花括号里的量是给定材料后强度沿射线演化速率的负值，把 $$\left( C_i - \sigma_i \right) \psi_i$$ 展开即可看清，$$C_i - \sigma_i$$ 是带负号的入射散射积分算符，花括号等于 $$\sigma_i \psi - \int_{4 \pi} d \boldsymbol{\Omega}' \, \sigma_{si} (\boldsymbol{\Omega}' \cdot \boldsymbol{\Omega}) \, \psi_i (\boldsymbol{\Omega}') - S_i$$，恰是碰撞损失、入射增益与内源合成的演化率的负值。近似就坐落在这里，真实的入射增益由实现中的随机强度场驱动，方程里换成了条件平均场 $$\psi_i (\boldsymbol{\Omega}')$$，随实现起伏的增益量被替换成只随材料身份取值的确定量，强度在给定材料内的演化因此成为由状态决定的确定性演化，主方程机制要求的马尔可夫结构由此恢复。右端两项是材料身份转移的得失，与第三篇主方程的转移项逐字相同。

态概率与条件平均强度由密度的零阶矩与一阶矩给出，

$$
p_i (\mathbf{r}, t) \, \psi_i (\mathbf{r}, \boldsymbol{\Omega}, t) = \int_0^{\infty} d \psi \, \psi \, P_i (\psi , \mathbf{r}, \boldsymbol{\Omega}, t) ,
\tag{4.14}
$$

$$
p_i (\mathbf{r}, t) = \int_0^{\infty} d \psi \, P_i (\psi , \mathbf{r}, \boldsymbol{\Omega}, t) ,
\tag{4.15}
$$

$$\psi_i$$ 是条件系综平均（conditional ensemble average），给定 $$\mathbf{r}$$ 与 $$t$$ 处材料为 $$i$$ 时强度的平均值，本篇记号沿原书写作 $$\psi_i$$，它与总平均 $$\langle \psi \rangle$$ 的合成关系在模型解出后由 Eq. (4.27) 给出。对 Eqs. (4.11) 与 (4.12) 沿 $$0 \leq \psi < \infty$$ 积分，概率守恒给出态概率自身的方程组，

$$
\left( \frac{1}{v} \frac{\partial}{\partial t} + \boldsymbol{\Omega} \cdot \nabla \right) p_0 = \frac{p_1}{\lambda_1} - \frac{p_0}{\lambda_0} ,
\tag{4.16}
$$

$$
\left( \frac{1}{v} \frac{\partial}{\partial t} + \boldsymbol{\Omega} \cdot \nabla \right) p_1 = \frac{p_0}{\lambda_0} - \frac{p_1}{\lambda_1} .
\tag{4.17}
$$

这正是第二篇的马尔可夫态概率方程组，混合统计的描述不受近似影响。转移率按 Eq. (4.18) 写作 $$\lambda_i = \lambda_i (\mathbf{r}, \boldsymbol{\Omega}, t)$$，允许依赖方向，$$ds / \lambda_i$$ 的拉格朗日含义已在导言交代。

随机边界条件按实现指定，入射方向上的边界取值取决于边界点处是哪种材料，材料 $$i$$ 一侧的给定数据记作 $$\hat{\psi}_i$$，即原书 Eq. (4.19)。翻译到主方程上，给定实现里边界强度取确定值，密度收缩成 delta 峰，

$$
P_i (\psi , \mathbf{r}_s, \boldsymbol{\Omega}, t) = p_i (\mathbf{r}_s, t) \, \delta \left( \psi - \hat{\psi}_i \right) , \quad \mathbf{n} \cdot \boldsymbol{\Omega} < 0 ,
\tag{4.20}
$$

$$\mathbf{r}_s$$ 是系统表面上的点，$$\mathbf{n}$$ 是该点的外法向单位矢量，$$\mathbf{n} \cdot \boldsymbol{\Omega} < 0$$ 挑出入射方向。随机初始条件及其在主方程上的形式是 Eqs. (4.21) 与 (4.22)，给定数据记作 $$\tilde{\psi}_i$$，结构与边界情形相同。

模型方程由一阶矩提取。对 Eqs. (4.11) 与 (4.12) 乘以 $$\psi$$ 再沿 $$0 \leq \psi < \infty$$ 积分，物理空间的输运项把密度的一阶矩聚成 $$p_i \psi_i$$，强度空间的导数项经分部积分把求导转移到 $$\psi$$ 自身，漂移率的三个成分各自还原，碰撞与入射散射合并成 $$C_i$$ 作用在 $$p_i \psi_i$$ 上，$$p_i$$ 按定义只依赖 $$\mathbf{r}$$ 与 $$t$$，可以从算符中提出，转移项的矩按 Eqs. (4.14) 与 (4.15) 组装成份额加权的强度。得到的是闭合于两相条件平均强度的方程组，

$$
\frac{1}{v} \frac{\partial \left( p_0 \psi_0 \right)}{\partial t} + \boldsymbol{\Omega} \cdot \nabla \left( p_0 \psi_0 \right) + C_0 \left( p_0 \psi_0 \right) = p_0 S_0 + \frac{p_1 \psi_1}{\lambda_1} - \frac{p_0 \psi_0}{\lambda_0} ,
\tag{4.23}
$$

$$
\frac{1}{v} \frac{\partial \left( p_1 \psi_1 \right)}{\partial t} + \boldsymbol{\Omega} \cdot \nabla \left( p_1 \psi_1 \right) + C_1 \left( p_1 \psi_1 \right) = p_1 S_1 + \frac{p_0 \psi_0}{\lambda_0} - \frac{p_1 \psi_1}{\lambda_1} .
\tag{4.24}
$$

每条方程是材料 $$i$$ 的输运方程乘上份额 $$p_i$$，左端输运与碰撞作用在加权强度 $$p_i \psi_i$$ 上，源按份额计入；右端耦合项是两相交换，$$p_j \psi_j / \lambda_j$$ 为增益，粒子跨过界面进入材料 $$i$$，或粒子未动而脚下材料换成了 $$i$$，两种机制共用同一套转移率语言。边界条件与初始条件随之化为

$$
\psi_i (\mathbf{r}_s, \boldsymbol{\Omega}, t) = \hat{\psi}_i (\mathbf{r}_s, \boldsymbol{\Omega}, t) , \quad \mathbf{n} \cdot \boldsymbol{\Omega} < 0 ,
\tag{4.25}
$$

由 Eqs. (4.14) 与 (4.20) 直接得出，初始条件 Eq. (4.26) 同理取 $$\tilde{\psi}_i$$。关心的量是总平均强度，由模型解按份额合成，

$$
\langle \psi (\mathbf{r}, \boldsymbol{\Omega}, t) \rangle = p_0 (\mathbf{r}, t) \, \psi_0 (\mathbf{r}, \boldsymbol{\Omega}, t) + p_1 (\mathbf{r}, t) \, \psi_1 (\mathbf{r}, \boldsymbol{\Omega}, t) .
\tag{4.27}
$$

Eqs. (4.23) 与 (4.24) 配上 Eqs. (4.25)、(4.26) 与 (4.27)，LP 模型的主体就此成形。原书行文称它为主方程模型（master equation model），把它降格为近似手段的建议出自 Levermore (1986)、Levermore、Pomraning 与 Wong (1988) 以及 Pomraning、Levermore 与 Wong (1989)，文献中通称的 Levermore-Pomraning 模型即指这套方程，导言已约定简称 LP 模型。

模型的极限行为可以逐项核验，成色从这里先露出一角。两个转移率同时趋于无穷，耦合项消失，Eqs. (4.23) 与 (4.24) 解耦，两相各按自己的截面独立求解，对应界面稀疏到几乎不相交的格局。$$\lambda_0$$ 趋于零而 $$\lambda_1$$ 有限时，Eq. (2.76)（第二篇）给出 $$p_0 = 0$$、$$p_1 = 1$$，Eq. (4.27) 给出 $$\langle \psi \rangle = \psi_1$$，把 Eqs. (4.23) 与 (4.24) 相加可见 $$\langle \psi \rangle$$ 满足材料 1 的非随机输运方程，材料 0 已不存在，这正是应有的行为，$$\lambda_0$$ 有限而 $$\lambda_1$$ 趋于无穷的情形同理。两个转移率同时趋于零的体制，书内留到下一节用渐近分析证明，Eqs. (4.23) 与 (4.24) 导出原子混合极限，即 Eq. (2.14)（第一篇），$$\langle \psi \rangle$$ 满足以 $$\langle \sigma \rangle$$、$$\langle \sigma_s \rangle$$ 与 $$\langle S \rangle$$ 为系数的非随机输运方程。转移率的全部已知极限体制，模型一一给出正确答案。

Eqs. (4.23) 与 (4.24) 还可以换成平均量与涨落量对称的形式。仿照第三篇 Eqs. (3.119) 至 (3.129) 的代数操作，把因变量从 $$\psi_0$$、$$\psi_1$$ 换成总平均与一个涨落型变量，Eq. (4.27) 在此处重列为定义，

$$
\langle \psi \rangle = p_0 \psi_0 + p_1 \psi_1 ,
\tag{4.28}
$$

$$
\chi = \left( p_0 p_1 \right)^{1/2} \left( \psi_0 - \psi_1 \right) ,
\tag{4.29}
$$

$$\chi$$ 以 $$\left( p_0 p_1 \right)^{1/2}$$ 加权两相强度之差，任一相的份额归于零，$$\chi$$ 随之归于零，权重的选择让单相极限下变量退化良好。方程组化为

$$
\left( \frac{1}{v} \frac{\partial}{\partial t} + \boldsymbol{\Omega} \cdot \nabla \right) \langle \psi \rangle + \langle \sigma \rangle \langle \psi \rangle + \nu \chi = \langle S \rangle + \int_{4 \pi} d \boldsymbol{\Omega}' \, \langle \sigma_s (\boldsymbol{\Omega}' \cdot \boldsymbol{\Omega}) \rangle \langle \psi (\boldsymbol{\Omega}') \rangle + \int_{4 \pi} d \boldsymbol{\Omega}' \, \nu_s (\boldsymbol{\Omega}' \cdot \boldsymbol{\Omega}) \, \chi (\boldsymbol{\Omega}') ,
\tag{4.30}
$$

$$
\left( \frac{1}{v} \frac{\partial}{\partial t} + \boldsymbol{\Omega} \cdot \nabla \right) \chi + \nu \langle \psi \rangle + \hat{\sigma} \chi = T + \int_{4 \pi} d \boldsymbol{\Omega}' \, \nu_s (\boldsymbol{\Omega}' \cdot \boldsymbol{\Omega}) \langle \psi (\boldsymbol{\Omega}') \rangle + \int_{4 \pi} d \boldsymbol{\Omega}' \, \hat{\sigma}_s (\boldsymbol{\Omega}' \cdot \boldsymbol{\Omega}) \, \chi (\boldsymbol{\Omega}') .
\tag{4.31}
$$

五个老参数 $$\nu$$、$$\hat{\sigma}$$、$$T$$、$$\langle S \rangle$$ 与 $$\langle \sigma \rangle$$ 沿用第三篇的 Eqs. (3.88)、(3.90)、(3.91)、(3.93) 与 (3.94)，$$\lambda_c$$ 仍由 Eq. (2.77)（第二篇）给出。散射新增三个参数，

$$
\langle \sigma_s \rangle = p_0 \sigma_{s0} + p_1 \sigma_{s1} ,
\tag{4.32}
$$

$$
\hat{\sigma}_s = p_0 \sigma_{s1} + p_1 \sigma_{s0} ,
\tag{4.33}
$$

$$
\nu_s = \left( p_0 p_1 \right)^{1/2} \left( \sigma_{s0} - \sigma_{s1} \right) .
\tag{4.34}
$$

与第三篇的二元矩方程组对照，结构完全同型，平均方程与涨落方程经 $$\nu$$ 与 $$\nu_s$$ 交叉耦合。变量替换不引入任何近似，直接展开即可核对，$$\langle \sigma \rangle \langle \psi \rangle + \nu \chi = p_0 \sigma_0 \psi_0 + p_1 \sigma_1 \psi_1$$，$$\langle \sigma_s \rangle \langle \psi \rangle + \nu_s \chi = p_0 \sigma_{s0} \psi_0 + p_1 \sigma_{s1} \psi_1$$，两态乘积和在新变量下换了写法，离散化处理早在此前的主方程一步完成。边界条件与初始条件按 Eqs. (4.35) 至 (4.38) 随变量改写，$$\langle \psi \rangle$$ 取两相给定数据的份额加权和，$$\chi$$ 取带 $$\left( p_0 p_1 \right)^{1/2}$$ 权重的差，与 Eqs. (4.25) 及 (4.26) 一一对应。

主方程推导给了模型一个来历，却没有把近似摆在一眼可见的位置，也没有留下改进的抓手，散射在场时主方程没有精确版本可作对照。书内随即给出第二条推导，出自 Adams、Larsen 与 Pomraning (1989)，从任一统计实现（realization）内的粒子平衡出发，暂时限定统计不随时间变化，任一实现中材料 0 与 1 的空间格局是静态的。在介质内取定任意凸体积 $$V$$，外边界为 $$B$$，两相分界面之并记作 $$\Gamma$$，体积固定于空间，对实现内的材料 $$i$$ 按欧拉方式清点粒子数收支，与第一篇输运方程的推导同一处理。引入特征函数（characteristic function）

$$
\theta_i (\mathbf{r}) = \left\{ \begin{array}{ll} 1, & \text{if } \mathbf{r} \text{ is in material } i \\ 0, & \text{otherwise} \end{array} \right. ,
\tag{4.39}
$$

它不带时间自变量，静态假定由此进入推导。四个标准收支项与均匀介质输运方程的推导相同，源增益 Eq. (4.40)、碰撞损失 Eq. (4.41)、入射散射增益 Eq. (4.42)、跨外边界 $$B$$ 的泄漏损失 Eq. (4.43)，各项都带 $$\theta_i$$ 因子，截面与源带材料指标。第五项是两相耦合的全部所在，跨内部界面 $$\Gamma$$ 的泄漏，即 Eq. (4.44)，法向 $$\mathbf{n}_i$$ 指出材料 $$i$$，均匀介质的推导里没有对应物。收支相抵并约去公共微分元，得单实现的精确平衡 Eq. (4.45)，把 $$\Gamma$$ 按 $$\mathbf{n}_i \cdot \boldsymbol{\Omega}$$ 的正负分成流出面 $$\Gamma_i$$ 与流入面 $$\Gamma_j$$，即 Eq. (4.46)，整理后为 Eq. (4.47)，流入面的积分出现在增益一侧，流出面的积分出现在损失一侧。

对全部实现取系综平均，定义

$$
p_i (\mathbf{r}) = \langle \theta_i (\mathbf{r}) \rangle ,
\tag{4.48}
$$

$$
\psi_i (\mathbf{r}, \boldsymbol{\Omega}, t) = \frac{\langle \theta_i (\mathbf{r}) \, \psi (\mathbf{r}, \boldsymbol{\Omega}, t) \rangle}{\langle \theta_i (\mathbf{r}) \rangle} ,
\tag{4.49}
$$

$$p_i$$ 是位置处的材料份额，$$\psi_i$$ 是条件平均强度的又一种写法，与主方程推导中的定义一致。平均运算可以穿过 $$V$$ 与 $$B$$ 上的积分，二者为一切实现所共有，却穿不过 $$\Gamma_i$$ 与 $$\Gamma_j$$ 上的积分，界面位置随实现变动，平均只能留在积分之外，由此得到 Eq. (4.50)。对 $$B$$ 的积分用散度定理（divergence theorem）收进体积，全式除以 $$V$$ 后令体积缩到零，得微分形式的精确平衡，对两个材料分别成立，$$j \neq i$$，

$$
\left( \frac{1}{v} \frac{\partial}{\partial t} + \boldsymbol{\Omega} \cdot \nabla \right) \left( p_i \psi_i \right) + \sigma_i p_i \psi_i = p_i S_i + \int_{4 \pi} d \boldsymbol{\Omega}' \, \sigma_{si} (\boldsymbol{\Omega}' \cdot \boldsymbol{\Omega}) \, p_i \psi_i (\boldsymbol{\Omega}') + \left[ A_j - A_i \right] ,
\tag{4.51}
$$

新出现的耦合项定义为

$$
A_i = \lim_{V \rightarrow 0} \left[ \frac{1}{V} \left\langle \psi \int_{\Gamma_i} d \mathbf{s} \, \left( \boldsymbol{\Omega} \cdot \mathbf{n}_i \right) \right\rangle \right] ,
\tag{4.52}
$$

Eqs. (4.51) 与 (4.52) 是对任意静态统计都精确的形式表述，统计信息全部收在份额 $$p_i$$ 与耦合项 $$A_i$$ 里。把碰撞与入射散射合并成 $$C_i$$，得 Eqs. (4.53) 与 (4.54)，轮廓与主方程模型 Eqs. (4.23)、(4.24) 已经相仿，差别只在耦合项尚未落地。

耦合项拆成界面平均强度与纯几何因子两个成分，即 Eq. (4.55) 的写法。把 $$V$$ 取成以 $$\mathbf{r}$$ 为心、半径 $$\epsilon$$ 的小球，$$\Gamma_i$$ 与球面的交是一个圆盘，$$\int_{\Gamma_i} d \mathbf{s} = \pi \epsilon^2$$ 即 Eq. (4.58)，几何因子的具体数值无关紧要，要点在平均的对象与平均的范围。界面平均强度的定义见于 Eqs. (4.56) 与 (4.57)，可操作的形式是受限平均（restricted average），

$$
\bar{\psi}_i = \frac{\left\langle \left( \boldsymbol{\Omega} \cdot \mathbf{n}_i \right) \psi \right\rangle^{\prime}_{\boldsymbol{\Omega} \cdot \mathbf{n}_i > 0}}{\left\langle \left( \boldsymbol{\Omega} \cdot \mathbf{n}_i \right) \right\rangle^{\prime}_{\boldsymbol{\Omega} \cdot \mathbf{n}_i > 0}} ,
\tag{4.59}
$$

撇号表示平均只在 $$\mathbf{r}$$ 处存在界面的那些实现上进行，其余实现因对分子分母都无贡献而被删除，下标 $$\boldsymbol{\Omega} \cdot \mathbf{n}_i > 0$$ 再限于流出材料 $$i$$ 的界面朝向，$$\bar{\psi}_i$$ 因此是界面点处流出侧的条件平均强度。几何因子按

$$
\frac{p_i (\mathbf{r})}{\bar{\lambda}_i (\mathbf{r}, \boldsymbol{\Omega})} = \lim_{V \rightarrow 0} \left[ \frac{1}{V} \left\langle \left( \boldsymbol{\Omega} \cdot \mathbf{n}_i \right) \int_{\Gamma_i} d \mathbf{s} \right\rangle \right]
\tag{4.60}
$$

归一化，$$\bar{\lambda}_i$$ 是只由混合统计决定的几何量。合并两个成分即 $$A_i = \left( p_i / \bar{\lambda}_i \right) \bar{\psi}_i$$，Eq. (4.61)，代回 Eqs. (4.53) 与 (4.54)，得对任意静态统计精确的平衡方程组，

$$
\frac{1}{v} \frac{\partial \left( p_0 \psi_0 \right)}{\partial t} + \boldsymbol{\Omega} \cdot \nabla \left( p_0 \psi_0 \right) + C_0 \left( p_0 \psi_0 \right) = p_0 S_0 + \frac{p_1 \bar{\psi}_1}{\bar{\lambda}_1} - \frac{p_0 \bar{\psi}_0}{\bar{\lambda}_0} ,
\tag{4.62}
$$

$$
\frac{1}{v} \frac{\partial \left( p_1 \psi_1 \right)}{\partial t} + \boldsymbol{\Omega} \cdot \nabla \left( p_1 \psi_1 \right) + C_1 \left( p_1 \psi_1 \right) = p_1 S_1 + \frac{p_0 \bar{\psi}_0}{\bar{\lambda}_0} - \frac{p_1 \bar{\psi}_1}{\bar{\lambda}_1} .
\tag{4.63}
$$

到此为止没有引入任何近似，推导也没有用到马尔可夫性。麻烦在未知量的数目，两个方程牵着四个量 $$\psi_0$$、$$\psi_1$$、$$\bar{\psi}_0$$、$$\bar{\psi}_1$$，形式表述要闭合才能使用。

闭合借用数值双曲问题里迎风格式（upwind differencing）的思路，跨界面流出材料 $$i$$ 的粒子，带出的强度由上游即材料 $$i$$ 内部的平均状况决定，

$$
\bar{\psi}_i = \psi_i ,
\tag{4.66}
$$

界面受限平均被体积条件平均顶替，这是整条推导中唯一的一处近似。闭合后的方程组即 Eqs. (4.64) 与 (4.65)，与主方程模型 Eqs. (4.23)、(4.24) 形式全同，几何量 $$\bar{\lambda}_i$$ 对应马尔可夫转移率 $$\lambda_i$$。两条独立推导落在同一组方程上，模型的身份因此透亮，主方程视角下它是散射环境里降格使用的主方程，平衡视角下它是精确平衡方程加一个迎风闭合，近似被隔离在 Eq. (4.66) 一处。Sahni (1989) 另给出两条独立推导，一条借反应堆噪声分析的技术，一条假设每条粒子径迹独立于先行径迹，两者都限定马尔可夫统计，平衡推导则表明模型对任意静态统计都有意义，统计细节全部收在 $$\bar{\lambda}_i$$ 的求值里。

马尔可夫情形的对应可以论证到严格。静态纯吸收即 $$\sigma_{si} = 0$$ 的定常问题中，马尔可夫混合的输运是联合马尔可夫过程，主方程精确，Eq. (4.66) 也不再是近似，纯吸收定常问题的解在一点处只依赖该点到系统边界与源点的光学深度，马尔可夫统计下按界面点实现平均与按全体实现平均给出同一光学深度分布，Eq. (2.86)（第二篇）表达的正是不随界面标记改变的这层独立性。模型在这类问题中既然精确，就必须与同样精确的主方程处理重合，于是 $$\bar{\lambda}_i = \lambda_i$$，即 Eq. (4.68)，两个量都纯几何、只依赖材料混合，等号与输运过程是否含时间依赖和散射无关。退让到无散射的定常世界，模型给出的正是第三篇那套精确结果，症结所在的 Eq. (4.66) 恰好不再近似。

几何量 $$\bar{\lambda}_i$$ 在均匀统计下有显式答案。空间均匀的统计指沿任一射线各点服从同一统计，书中按 Adams、Larsen 与 Pomraning (1989) 的办法计算 Eq. (4.70) 定义的量，把垂直于 $$\boldsymbol{\Omega}$$ 的扁平微元随机放在轴线上，微元处于材料 $$i$$ 的概率是 $$p_i$$，给定如此，微元内含流出界面的概率是 $$dx / \Lambda_i$$，$$\Lambda_i (\boldsymbol{\Omega})$$ 是方向 $$\boldsymbol{\Omega}$$ 上材料 $$i$$ 的平均弦长（mean chord length），几何关系给出面元与弦元的换算 $$dA = ds \, \left( \boldsymbol{\Omega} \cdot \mathbf{n}_i \right)$$，三个因子相乘再除以微元体积，得 Eq. (4.72) 的结果，与 Eq. (4.67) 右端比对，即

$$
\bar{\lambda}_i (\boldsymbol{\Omega}) = \Lambda_i (\boldsymbol{\Omega}) ,
\tag{4.74}
$$

对任意空间均匀统计成立，不限于马尔可夫，份额随之有

$$
p_i = \frac{\Lambda_i}{\Lambda_0 + \Lambda_1} ,
\tag{4.75}
$$

马尔可夫情形的同一结论是 Eq. (4.69)，此处推广到一般均匀统计，并与第二篇 Eqs. (2.90) 至 (2.92) 的线统计结果接通。均匀化（homogenization）视角下模型的耦合系数就是平均弦长，两条语言在参数层面直接互译。

统计随时间变化的情形把平衡推导再走一遍，特征函数带上时间自变量，$$\theta_i (\mathbf{r}, t)$$ 即 Eq. (4.76)，份额与条件平均的定义相应成为 Eqs. (4.77) 与 (4.78)。得失渠道多出一条，粒子未动而身份在原地切换。精确平衡方程对两个材料成立，$$j \neq i$$，

$$
\frac{1}{v} \frac{\partial \left( p_i \psi_i \right)}{\partial t} + \boldsymbol{\Omega} \cdot \nabla \left( p_i \psi_i \right) + C_i \left( p_i \psi_i \right) = p_i S_i + \left( \frac{p_j \hat{\psi}_j}{\hat{\lambda}_j} - \frac{p_i \hat{\psi}_i}{\hat{\lambda}_i} \right) + \left( \frac{p_j \tilde{\psi}_j}{\tilde{\lambda}_j} - \frac{p_i \tilde{\psi}_i}{\tilde{\lambda}_i} \right) ,
\tag{4.79}
$$

两组耦合系数分司空间与时间，空间系数 $$\hat{\lambda}_i$$ 的定义与 Eq. (4.60) 同型，即 Eq. (4.80)，时间系数为

$$
\frac{p_i (\mathbf{r}, t)}{\tilde{\lambda}_i (\mathbf{r}, t)} = \frac{1}{v} \lim_{T \rightarrow 0} \left[ \frac{1}{T} \langle N_i \rangle \right] ,
\tag{4.81}
$$

$$N_i$$ 是 $$\mathbf{r}$$ 处长为 $$T$$ 的区间内材料身份的切换次数，区间记号沿用书内写法仍作 $$T$$，与 Eq. (4.31) 的源项重名而场合不同。区间缩到零，切换计数一般也为零，分子分母同时趋零，极限可以非平凡。统计在时间上驻定（stationary in time）时 $$\tilde{\lambda}_i = v D_i$$，即 Eq. (4.82)，$$D_i$$ 是一点停留在材料 $$i$$ 的平均时长；统计在空间上均匀时 $$\hat{\lambda}_i = \Lambda_i$$，即 Eq. (4.83)，论证与平均弦长一节相同。界面平均强度 $$\hat{\psi}_i$$ 的受限平均定义与 Eq. (4.59) 同型，即 Eq. (4.84)，$$\tilde{\psi}_i$$ 即 Eq. (4.85)，在原地发生 $$i \rightarrow j$$ 切换的那些实现上取平均。闭合与静态情形同理，三个界面或切换平均不再区分，一律取 $$\psi_i$$，即 Eq. (4.86)，复合耦合系数定义为

$$
\frac{1}{\bar{\lambda}_i} = \frac{1}{\hat{\lambda}_i} + \frac{1}{\tilde{\lambda}_i} ,
\tag{4.88}
$$

闭合方程组 Eqs. (4.89) 与 (4.90) 与静态模型 Eqs. (4.64)、(4.65) 形式全同，变化只在耦合系数，时间渠道加入使倒数相加、系数变大。平衡框架保住了精确底方程 Eq. (4.79)，改进模型有明确的着力点，寻找更准确的闭合把 $$\hat{\psi}_i$$、$$\tilde{\psi}_i$$ 与 $$\psi_i$$ 关联起来，主方程路线没有这个便利，散射在场时它没有精确版本可以依托。

离开极限区间的成色，书中引 Adams、Larsen 与 Pomraning (1989) 的基准检验回答，对象是杆几何与平面分层几何下的定常输运，无内源，两相散射取相干（coherent）各向同性，杆几何下等价于散射时以等概率继续前行或反向。基准解的生成方式对熟悉蒙特卡罗方法的读者并不陌生，按马尔可夫统计抽样生成大量介质实现，每条实现解一遍确定性输运，对解取平均，平均的对象是介质而非粒子历史。杆问题取单位强度从 $$z = 0$$ 入射、$$z = s$$ 端无入射，分段长度按指数分布 Eq. (2.61)（第二篇）抽样，份额由 Eq. (2.57) 给出，三组截面与平均弦长组合、三组单次散射反照率、三种杆长，共二十七个问题，每题十万条实现，基准的反射与透射误差不超过百分之一，标准差同时算出且数值可观，均值附近的散布显著，马尔可夫过程的本性使然。模型方程在杆几何下即 Eqs. (4.91) 与 (4.92)，散射项化为两流混合 $$\left( \sigma_{si} / 2 \right) \left( \psi_i^{+} + \psi_i^{-} \right)$$，界面交换为 $$\left( \psi_j^{\pm} - \psi_i^{\pm} \right) / \Lambda_i$$，反射与透射按 Eqs. (4.94) 与 (4.95) 合成。结论分两层，短杆相当准确，杆长趋于零时精确解与模型解同趋原子混合极限，杆长加长精度总体下滑，但定性乃至半定量正确，误差量级约百分之十，倾向是低估反射、高估透射。平面分层几何重做同样二十七个问题，结论相同，耦合系数换成 $$\lvert \mu \rvert / \Lambda_i$$，见 Eq. (4.96)，斜向运动的粒子看到的平均弦长是 $$\Lambda_i / \lvert \mu \rvert$$，分层介质的马尔可夫转移率天然依赖方向，边界条件与角积分公式是 Eqs. (4.97) 至 (4.101)。精度随系统变小而改善，原因也不深，多重散射正是让主方程失去严格性的那个因素，小系统里它来不及积累。

书末还留下马尔可夫统计自身的地位问题。数学一面问各向同性且空间均匀的马尔可夫混合能否构造出来，二维存在构造，出自 Switzer (1965)，Sanchez (1989) 则指出三维不存在，且即便放开各向同性限制，三维可能的马尔可夫混合也只有平面分层一种。物理一面问自然界哪些混合真服从这类统计，岩石碎块的粒度分布与指数弦长分布相符，出自 Englman、Jaeger 与 Levi (1984)，马尔可夫描述对具体物理系统适用与否须按应用逐案认定，书内到此为止。

模型至此就位，来历、结构、极限与成色各有交代，下一节转入渐近分析，第一项议程便是两个转移率同时趋于零时原子混合极限的证明。

## 三、渐近极限：原子混合何时精确

渐近极限回答的问题在第二节收尾已经点出，两个转移率同时缩小时 LP 模型退化成什么。原书 4.3 节把问题铺开，对模型逐类取极限，共三项议程：原子混合极限、小份额高截面相的重整化极限、角分布近各向同性的扩散极限。渐近极限的含义先说清楚，截面、源与两相份额这些物理输入全部固定，单独让混合统计的块尺寸按一个小参数收缩，考察方程组退化成什么形态；操作上把小参数以标度的形式植入方程，把解按它的幂次逐阶展开，最低阶给出退化方程，误差由下一阶的量阶标明。这条分析与第一篇的伏笔对上，Eq. (2.9)（第一篇）给出原子混合成立的物理条件，弦长远小于平均自由程，原书 2.2 节当时许诺数学证明留待第 4 章；导言提到第三篇篇末预告了三个方向，一般近似模型已由第二节兑现，本节兑现渐近极限，重整化留到下一节。

全部论证在一个简化设定下进行，散射取相干且各向同性，散射核为

$$
\sigma_s \left( E' \rightarrow E , \boldsymbol{\Omega}' \cdot \boldsymbol{\Omega} \right) = \frac{\sigma_s (E)}{4 \pi} \delta \left( E' - E \right) ,
\tag{4.102}
$$

散射不交换能量，出射方向各向均匀，Eq. (1.51) 的普遍方程退化为单能（monoenergetic）形式，每条实现内为

$$
\frac{1}{v} \frac{\partial \psi (\boldsymbol{\Omega})}{\partial t} + \boldsymbol{\Omega} \cdot \nabla \psi (\boldsymbol{\Omega}) + \sigma \psi (\boldsymbol{\Omega}) = \frac{\sigma_s}{4 \pi} \phi + S (\boldsymbol{\Omega}) ,
\tag{4.103}
$$

位置与时间自变量为记号简洁起见不显式写出，$$\phi = \int_{4 \pi} d \boldsymbol{\Omega} \, \psi (\boldsymbol{\Omega})$$ 按原书 Eq. (4.104) 定义，$$\phi / v$$ 是粒子密度，书内把 $$\phi$$ 简称为密度（density）。能量变量在 Eq. (4.102) 之后退化为参数，叙述语言与全系列的单群约定在此合流。相干各向同性只是省代数负担的假定，不是后续论证的必需品。

出发方程是第二节的 LP 模型。Eqs. (4.30) 与 (4.31) 在 Eq. (4.102) 的散射核下，两个散射积分坍缩为角平均量的乘积，原书把方程组压成一个矩阵方程，即原书 Eq. (4.105)，

$$
\left( \frac{1}{v} \frac{\partial}{\partial t} + \boldsymbol{\Omega} \cdot \nabla \right) \begin{bmatrix} \langle \psi \rangle \\ \chi \end{bmatrix} + \begin{bmatrix} \langle \sigma \rangle & \nu \\ \nu & \hat{\sigma} \end{bmatrix} \begin{bmatrix} \langle \psi \rangle \\ \chi \end{bmatrix} = \frac{1}{4 \pi} \begin{bmatrix} \langle \sigma_s \rangle & \nu_s \\ \nu_s & \hat{\sigma}_s \end{bmatrix} \begin{bmatrix} \langle \phi \rangle \\ \eta \end{bmatrix} + \begin{bmatrix} \langle S \rangle \\ T \end{bmatrix} ,
\tag{4.105}
$$

$$\langle \phi \rangle = \int_{4 \pi} d \boldsymbol{\Omega} \, \langle \psi (\boldsymbol{\Omega}) \rangle$$ 与 $$\eta = \int_{4 \pi} d \boldsymbol{\Omega} \, \chi (\boldsymbol{\Omega})$$ 是 Eq. (4.106) 的定义，$$\eta$$ 即以 $$\left( p_0 p_1 \right)^{1/2}$$ 加权的两相标量通量之差的角积分。全部参数集中在 Eqs. (4.107) 至 (4.110) 重列一遍，与第二节的 Eqs. (4.32) 至 (4.34) 以及第三篇的定义逐一相同，不再抄录。此处只需指出一个事实，参数中唯一随混合块尺寸变化的是 $$\hat{\sigma}$$，它在 $$p_1 \sigma_0 + p_0 \sigma_1$$ 之外多出一项 $$1 / \lambda_c$$，$$\lambda_c$$ 是关联长度，块尺寸缩小它就增大。矩阵形式不为新内容，为的是把量阶比较做成矩阵元的比较，下面每条极限都是对个别矩阵元做标度。

原子混合极限（atomic mix limit）的条件第一篇已经给出物理版本，每一相的平均弦长远小于粒子在该相中的平均自由程。第二篇的线统计把弦长信息收拢进关联长度，小弦长蕴含小关联长度，出处是 Eq. (2.77)（第二篇），条件写成原书 Eq. (4.111)，

$$
\lambda_c \sigma_i \ll 1 ,
\tag{4.111}
$$

对 $$i = 0$$ 与 $$i = 1$$ 同时成立，即关联长度小于两相中最短的平均自由程 $$1 / \sigma_i$$。

这条条件在参数层面的后果一目了然。$$\hat{\sigma}$$ 含 $$1 / \lambda_c$$，Eq. (4.111) 使它远大于其余全部参数，$$\hat{\sigma} \gg \langle \sigma \rangle$$、$$\langle \sigma_s \rangle$$、$$\hat{\sigma}_s$$、$$\nu$$ 与 $$\nu_s$$，后五者都由固定的份额与截面组合而成，量阶不随 $$\lambda_c$$ 变动。原书把这份不等关系形式化，引入小参数 $$\epsilon$$，把 Eq. (4.105) 中的 $$\hat{\sigma}$$ 换成 $$\hat{\sigma} / \epsilon$$，即原书 Eq. (4.112)。$$\lambda_c \sigma_i \ll 1$$ 对应 $$\epsilon \ll 1$$，$$\epsilon$$ 是形式参数，最终结果中取回 1，作用只是给每一项标明量阶。

解按 $$\epsilon$$ 的幂次作渐近展开（asymptotic expansion），

$$
\langle \psi \rangle = \sum_{n = 0}^{\infty} \epsilon^n \langle \psi_n \rangle , \quad \chi = \sum_{n = 0}^{\infty} \epsilon^n \chi_n ,
\tag{4.113}
$$

角积分逐阶定义为 $$\langle \phi_n \rangle = \int_{4 \pi} d \boldsymbol{\Omega} \, \langle \psi_n (\boldsymbol{\Omega}) \rangle$$ 与 $$\eta_n = \int_{4 \pi} d \boldsymbol{\Omega} \, \chi_n (\boldsymbol{\Omega})$$，即原书 Eq. (4.114)。书内特意提醒，脚标 $$n$$ 是展开阶数的指标，与材料指标 0、1 无关，两套指标同用小字，阅读时须分辨。

把 Eqs. (4.113) 与 (4.114) 代入标度后的方程，按 $$\epsilon$$ 的幂次归置各项。量阶最高的是 $$\epsilon^{-1}$$，它只来自 $$\hat{\sigma} \chi / \epsilon$$ 的主导部分，方程里没有任何别的项能与它平衡，这一项必须单独为零，给出

$$
\chi_0 = 0 ,
\tag{4.115}
$$

这条结果的物理读法直白，$$\chi$$ 方程即 Eq. (4.31) 的对角位置坐着 $$\hat{\sigma}$$，块变密则 $$\hat{\sigma}$$ 增大，涨落变量被强阻尼压平，主导阶为零。$$\epsilon^0$$ 阶的平均方程一行是

$$
\left( \frac{1}{v} \frac{\partial}{\partial t} + \boldsymbol{\Omega} \cdot \nabla \right) \langle \psi_0 \rangle + \langle \sigma \rangle \langle \psi_0 \rangle + \nu \chi_0 = \frac{1}{4 \pi} \left( \langle \sigma_s \rangle \langle \phi_0 \rangle + \nu_s \eta_0 \right) + \langle S \rangle ,
\tag{4.116}
$$

Eq. (4.114) 与 Eq. (4.115) 一起给出 $$\eta_0 = 0$$，Eq. (4.116) 中的交叉项 $$\nu \chi_0$$ 与 $$\nu_s \eta_0$$ 随之消失；又 $$\langle \psi \rangle = \langle \psi_0 \rangle + O (\epsilon)$$，零阶换回完整变量只动误差项，得

$$
\left( \frac{1}{v} \frac{\partial}{\partial t} + \boldsymbol{\Omega} \cdot \nabla \right) \langle \psi \rangle + \langle \sigma \rangle \langle \psi \rangle = \frac{\langle \sigma_s \rangle}{4 \pi} \langle \phi \rangle + \langle S \rangle + O (\epsilon) .
\tag{4.117}
$$

Eq. (4.117) 就是原子混合极限，与非随机输运方程同型，系数全部换成系综平均的 $$\langle \sigma \rangle$$、$$\langle \sigma_s \rangle$$ 与 $$\langle S \rangle$$，正是第一篇的原子混合方程 Eq. (2.14)（第一篇）。书内的结论可以表述成一条定理：当 $$\lambda_c \sigma_i \ll 1$$ 对两相同时成立时，LP 模型是一个误差为 $$O (\epsilon)$$ 量阶的正确输运描述，$$\epsilon$$ 度量关联长度与混合物两相中最短粒子平均自由程之比。第一篇的物理表述由此获得数学形态，块远小于自由程时原子混合精确，精确的含义是平均强度满足以平均截面为系数的输运方程、误差为一阶小量。交叉关联项何以在块变密时失效的机制同时清楚，块越密转移率越大，$$\hat{\sigma}$$ 中的 $$1 / \lambda_c$$ 越大，$$\chi$$ 通道被压得越平，平均方程与涨落的耦合 $$\nu \chi$$ 随之退位。误差为一阶小量也指明了改进方向，更准的描述必须动用展开的下一阶。

书内接着取的极限在另一个方向，一小份高截面、强源的材料掺入大量的低截面、弱源材料。情形用 $$\epsilon$$ 表述为原书 Eq. (4.118) 的替换，

$$
\lambda_0 \rightarrow \epsilon^2 \lambda_0 , \quad p_0 \rightarrow \epsilon^2 p_0 , \quad \sigma_0 \rightarrow \frac{\sigma_0}{\epsilon^2} , \quad \sigma_{s0} \rightarrow \frac{\sigma_{s0}}{\epsilon^2} , \quad S_0 \rightarrow \frac{S_0}{\epsilon^2} ,
\tag{4.118}
$$

逐项看，份额 $$p_0$$ 收缩 $$\epsilon^2$$ 倍是量的稀少，截面与源放大 $$\epsilon^2$$ 倍是单块的强吸收与强发射，两者相抵，$$p_0 \sigma_0$$ 与 $$p_0 S_0$$ 对平均量的贡献保持不变；$$\lambda_0$$ 收缩 $$\epsilon^2$$ 倍，单块的光学厚度 $$\sigma_0 \lambda_0$$ 同样不变。这条标度是第三篇出现过的体制的含散射推广，无散射版本的有效截面与有效源在那里由完全不同的分析路线得到，即 Eqs. (3.151) 与 (3.160)（第三篇）。

把 Eq. (4.118) 代入 Eqs. (4.107) 至 (4.110) 再改写 Eq. (4.105)，得标度后的方程，即原书 Eq. (4.119)，与 Eq. (4.105) 的差别只在矩阵元，$$\nu$$ 与 $$\nu_s$$ 换成 $$\nu / \epsilon$$ 与 $$\nu_s / \epsilon$$，$$\hat{\sigma}$$ 与 $$\hat{\sigma}_s$$ 换成 $$\hat{\sigma} / \epsilon^2$$ 与 $$\hat{\sigma}_s / \epsilon^2$$，源涨落 $$T$$ 换成 $$T / \epsilon$$，平均量一行保持原样。仍按 Eqs. (4.113) 与 (4.114) 展开。$$\epsilon^{-2}$$ 阶给出

$$
\hat{\sigma} \chi_0 = \frac{\hat{\sigma}_s}{4 \pi} \eta_0 ,
\tag{4.120}
$$

$$\epsilon^{-1}$$ 阶给出两条方程，

$$
\nu \chi_0 = \frac{\nu_s}{4 \pi} \eta_0 ,
\tag{4.121}
$$

$$
\nu \langle \psi_0 \rangle + \hat{\sigma} \chi_1 = \frac{1}{4 \pi} \left( \nu_s \langle \phi_0 \rangle + \hat{\sigma}_s \eta_1 \right) + T ,
\tag{4.122}
$$

$$\epsilon^0$$ 阶的平均方程一行是

$$
\left( \frac{1}{v} \frac{\partial}{\partial t} + \boldsymbol{\Omega} \cdot \nabla \right) \langle \psi_0 \rangle + \langle \sigma \rangle \langle \psi_0 \rangle + \nu \chi_1 = \frac{1}{4 \pi} \left( \langle \sigma_s \rangle \langle \phi_0 \rangle + \nu_s \eta_1 \right) + \langle S \rangle .
\tag{4.123}
$$

从 Eq. (4.120) 得出 $$\chi_0 = \eta_0 = 0$$，这条结论在一切情形下成立，因为 $$\hat{\sigma}$$ 与 $$\hat{\sigma}_s$$ 不相等，前者含 $$1 / \lambda_c$$ 而后者不含。单凭 Eq. (4.121) 推同一结论需要小心，弱吸收即 $$\sigma_a / \sigma$$ 为 $$O (\epsilon)$$ 量阶时，把 $$\nu_s$$ 换成 $$\nu$$ 只带 $$O (\epsilon)$$ 误差，Eq. (4.121) 此时只给出 $$\chi_0$$ 各向同性；后续论证只用 Eqs. (4.122) 与 (4.123)，两条都不含 $$\chi_0$$，结论不受影响。

对 Eq. (4.122) 做角积分，利用 $$\eta_1$$ 是 $$\chi_1$$ 的角积分，得

$$
\left( \nu - \nu_s \right) \langle \phi_0 \rangle + \left( \hat{\sigma} - \hat{\sigma}_s \right) \eta_1 = T_0 ,
\tag{4.124}
$$

$$T_0 = \int_{4 \pi} d \boldsymbol{\Omega} \, T (\boldsymbol{\Omega})$$ 即原书 Eq. (4.125)。用 Eq. (4.124) 消去 $$\eta_1$$，用 Eq. (4.122) 消去 $$\chi_1$$，代回 Eq. (4.123)，未知量只剩 $$\langle \psi_0 \rangle$$，换回完整变量即得原书 Eq. (4.126) 的重整化输运方程（renormalized transport equation），

$$
\frac{1}{v} \frac{\partial \langle \psi \rangle}{\partial t} + \boldsymbol{\Omega} \cdot \nabla \langle \psi \rangle + \sigma_{eff} \langle \psi \rangle = \frac{\sigma_{s,eff}}{4 \pi} \langle \phi \rangle + S_{eff} + O (\epsilon) ,
\tag{4.126}
$$

形式仍是标准输运方程，统计信息全部折进有效截面（effective cross sections）与有效源（effective source），即原书 Eqs. (4.127) 至 (4.129)，

$$
S_{eff} = \langle S \rangle - \frac{\nu}{\hat{\sigma}} T + \frac{\nu_s \hat{\sigma} - \nu \hat{\sigma}_s}{\hat{\sigma} \left( \hat{\sigma} - \hat{\sigma}_s \right)} \left( \frac{T_0}{4 \pi} \right) ,
\tag{4.127}
$$

$$
\sigma_{a,eff} = \langle \sigma \rangle - \langle \sigma_s \rangle - \frac{\left( \nu - \nu_s \right)^2}{\hat{\sigma} - \hat{\sigma}_s} ,
\tag{4.128}
$$

$$
\sigma_{eff} = \langle \sigma \rangle - \frac{\nu^2}{\hat{\sigma}} , \quad \sigma_{s,eff} = \sigma_{eff} - \sigma_{a,eff} .
\tag{4.129}
$$

每项统计修正都带 $$1 / \hat{\sigma}$$ 或 $$1 / \left( \hat{\sigma} - \hat{\sigma}_s \right)$$ 型的因子，块的尺寸增大这些修正就退位。书内做了两项验查。稳健性（robustness）方面，一点代数即可证明，对任意非负的 $$p_i$$、$$\sigma_i$$、$$\sigma_{si}$$、$$S_i$$ 与 $$\lambda_c$$，Eqs. (4.128) 与 (4.129) 的三个有效截面恒非负，源的角积分也非负，即原书 Eq. (4.130)；$$S_{eff} (\boldsymbol{\Omega})$$ 本身不作保证，两相源足够各向异性而 Eq. (4.118) 的标度被充分破坏时，个别方向上可以取负值。退化检验方面，无散射时 $$\nu_s$$、$$\hat{\sigma}_s$$ 与 $$\langle \sigma_s \rangle$$ 一并为零，Eqs. (4.127) 至 (4.129) 与第三篇的 Eqs. (3.151) 与 (3.160) 完全一致，两条独立分析落在同一组系数上。

Eq. (4.126) 把原子混合包含为自己的极限情形。$$\lambda_c$$ 远小于自由程即 $$\hat{\sigma}$$ 很大，$$\hat{\sigma}$$ 无限增大时 Eqs. (4.127) 至 (4.129) 给出

$$
S_{eff} \underset{\hat{\sigma} \rightarrow \infty}{\longrightarrow} \langle S \rangle , \quad \sigma_{a,eff} \underset{\hat{\sigma} \rightarrow \infty}{\longrightarrow} \langle \sigma \rangle - \langle \sigma_s \rangle ,
\tag{4.131}
$$

$$
\sigma_{eff} \underset{\hat{\sigma} \rightarrow \infty}{\longrightarrow} \langle \sigma \rangle , \quad \sigma_{s,eff} \underset{\hat{\sigma} \rightarrow \infty}{\longrightarrow} \langle \sigma_s \rangle ,
\tag{4.132}
$$

代回 Eq. (4.126) 复得 Eq. (4.117)，重整化方程因此可以看作原子混合结果在标准输运方程形式上的推广。误差方面书内另有一条说明，Eq. (4.126) 名义上带 $$O (\epsilon)$$ 误差，把展开推到下一阶，各项结果原地不动，实际误差是 $$O \left( \epsilon^2 \right)$$，与基本标度发生在 $$\epsilon^2$$ 层次相符。

扩散极限是书内处理的一条不同路径。设统计各向同性，$$\lambda_c$$ 不依赖方向 $$\boldsymbol{\Omega}$$，推广到方向依赖并不困难，书内按各向同性叙述。扩散体制的物理图像是角分布近各向同性、净流为小量，标度据此压低一切制造各向异性的项，空间梯度压低一次方，时间导数与吸收、源一并压低二次方，这是 Larsen 与 Keller (1974) 对普通非随机输运方程的扩散标度到矩阵方程的推广，即原书 Eq. (4.133)，

$$
\left( \frac{\epsilon^2}{v} \frac{\partial}{\partial t} + \epsilon \boldsymbol{\Omega} \cdot \nabla \right) \begin{bmatrix} \langle \psi \rangle \\ \chi \end{bmatrix} + \Sigma \left\{ \begin{bmatrix} \langle \psi \rangle \\ \chi \end{bmatrix} - \frac{1}{4 \pi} \begin{bmatrix} \langle \phi \rangle \\ \eta \end{bmatrix} \right\} = \epsilon^2 \left\{ \begin{bmatrix} \langle S \rangle \\ T \end{bmatrix} - \frac{1}{4 \pi} \Sigma_a \begin{bmatrix} \langle \phi \rangle \\ \eta \end{bmatrix} \right\} ,
\tag{4.133}
$$

$$\Sigma$$ 就是 Eq. (4.105) 左端的总截面矩阵，$$\Sigma_a$$ 把两项总截面换成对应的吸收量 $$\langle \sigma \rangle - \langle \sigma_s \rangle$$ 与 $$\hat{\sigma} - \hat{\sigma}_s$$、交叉项换成 $$\nu - \nu_s$$，显式矩阵即原书 Eq. (4.134)；散射项写成 $$\Sigma$$ 乘以强度对角平均的偏离，吸收与源整体挪到 $$\epsilon^2$$ 一侧。

仍按 Eqs. (4.113) 与 (4.114) 展开，$$\epsilon^0$$ 到 $$\epsilon^3$$ 四条方程即原书 Eqs. (4.135) 至 (4.138)。零阶方程 Eq. (4.135) 给出 $$\langle \psi_0 \rangle$$ 与 $$\chi_0$$ 的各向同性，两者都等于各自角积分除以 $$4 \pi$$；代入一阶方程得 Eq. (4.139)，角依赖是线性的，方向项为 $$\Sigma^{-1} \boldsymbol{\Omega} \cdot \nabla$$ 作用在零阶矩上。角分布由各向同性主导、加线性修正，这正是经典扩散理论的结构本性。零阶矩的方程由二阶方程的角积分给出，即原书 Eq. (4.141)，源矩定义在 Eq. (4.142)，扩散系数矩阵为

$$
D = \frac{1}{3} \Sigma^{-1} ,
\tag{4.143}
$$

$$\langle \phi_0 \rangle$$ 与 $$\eta_0$$ 满足 $$2 \times 2$$ 矩阵扩散方程。再往下一阶，三阶方程的角积分给出一阶矩的同型方程，源项含源的一阶角矩，即原书 Eqs. (4.146) 与 (4.147)。两条矩方程按 $$\langle \phi_0 \rangle + \epsilon \langle \phi_1 \rangle = \langle \phi \rangle + O \left( \epsilon^2 \right)$$ 的关系合并，即原书 Eq. (4.148)，得

$$
\frac{1}{v} \frac{\partial}{\partial t} \begin{bmatrix} \langle \phi \rangle \\ \eta \end{bmatrix} - \nabla \cdot D \nabla \begin{bmatrix} \langle \phi \rangle \\ \eta \end{bmatrix} + \Sigma_a \begin{bmatrix} \langle \phi \rangle \\ \eta \end{bmatrix} = \begin{bmatrix} \langle S_0 \rangle \\ T_0 \end{bmatrix} - \epsilon \nabla \cdot \Sigma^{-1} \begin{bmatrix} \langle \mathbf{S}_1 \rangle \\ \mathbf{T}_1 \end{bmatrix} + O \left( \epsilon^2 \right) ,
\tag{4.149}
$$

平均标量通量 $$\langle \phi \rangle$$ 与涨落标量通量 $$\eta$$ 联立满足矩阵扩散方程，误差为 $$\epsilon$$ 的二阶量。$$\epsilon$$ 仍是形式参数，实施 Eq. (4.149) 时取回 1，末项是各向异性源留下的修正。把 Eq. (4.134) 的显式矩阵代入 Eq. (4.143)，

$$
D = \frac{1}{3 \left( \langle \sigma \rangle \hat{\sigma} - \nu^2 \right)} \begin{bmatrix} \hat{\sigma} & - \nu \\ - \nu & \langle \sigma \rangle \end{bmatrix} ,
\tag{4.150}
$$

判别式 $$\langle \sigma \rangle \hat{\sigma} - \nu^2$$ 对一切物理参数取非负值，矩阵特征值非负，扩散近似是稳健的。

扩散方程是二阶的，边界条件必须配得上 $$O \left( \epsilon^2 \right)$$ 的内部精度。输运边界条件即原书 Eq. (4.151)，在入射方向 $$\mathbf{n} \cdot \boldsymbol{\Omega} < 0$$ 上给定向量 $$\Gamma$$，分量即第二节 Eqs. (4.35) 与 (4.36) 的两相入射数据。边界邻域里空间梯度不再小，标度失效，书内的处理是边界层（boundary layer）分析，取内法向坐标 $$z$$ 与标度坐标 $$x = z / \epsilon$$，即原书 Eq. (4.153)，边界邻域问题化成半空间、平面几何的纯散射输运问题，即原书 Eqs. (4.154) 与 (4.155)；边界的弯曲、边界数据与截面矩阵的空间变化都按 $$O \left( \epsilon^2 \right)$$ 或更高阶处理，$$\epsilon$$ 一阶的效应也可以纳入，只是代数繁琐，书内引 Malvagi 与 Pomraning (1991) 的处理。矩阵 $$\Sigma$$ 经正交矩阵对角化，本征值记作 $$\sigma_{\pm}$$，即原书 Eqs. (4.158) 至 (4.164)；对角化后两条标量方程完全解耦，各自是纯散射介质中的经典反照率（albedo）半空间问题 Eq. (4.165)，解由经典输运理论的离散谱与奇异本征函数给出，即原书 Eq. (4.166)。

边界层解与内部解靠渐近匹配（asymptotic matching）衔接，投影与匹配用的权重是 Chandrasekhar H 函数（H-function）在纯散射介质的两个矩，$$H_1 = 2 / \sqrt{3}$$ 即原书 Eq. (4.172)，$$H_2 = 0.82035 \ldots$$ 即原书 Eq. (4.173)；边界层解的大 $$x$$ 展开与内部解在 $$z \rightarrow 0$$ 的展开逐项比对，匹配条件即原书 Eqs. (4.180) 至 (4.183)。合并零阶与一阶，得扩散方程的边界条件，即原书 Eq. (4.188)，

$$
\left\{ \begin{bmatrix} \langle \phi \rangle \\ \eta \end{bmatrix} + \left( 0.7104 \ldots \right) \Sigma^{-1} \mathbf{n} \cdot \nabla \begin{bmatrix} \langle \phi \rangle \\ \eta \end{bmatrix} \right\}_{\mathbf{r} = \mathbf{r}_s} = \sqrt{3} \int_{\mathbf{n} \cdot \boldsymbol{\Omega} < 0} d \boldsymbol{\Omega} \, \lvert \mathbf{n} \cdot \boldsymbol{\Omega} \rvert H \left( \lvert \mathbf{n} \cdot \boldsymbol{\Omega} \rvert \right) \Gamma \left( \mathbf{r}_s , \boldsymbol{\Omega} , t \right) + O \left( \epsilon^2 \right) ,
\tag{4.188}
$$

$$\mathbf{n}$$ 是边界处的外法向单位向量，$$H$$ 是 Chandrasekhar H 函数，右端是给定的入射数据的加权积分。系数 $$0.7104 \ldots$$ 由 Eqs. (4.172) 与 (4.173) 之比算得，恰是经典纯散射 Milne 问题的线性外推距离（extrapolation distance）。方程与边界条件的误差同为 $$O \left( \epsilon^2 \right)$$，精度相配，边界条件对每个时刻 $$t$$ 成立，时间只是参数。

三条极限路径合起来是一幅适用域的图像。关联长度远小于两相中最短自由程的一侧，Eq. (4.117) 生效，平均强度直接走原子混合方程，误差一阶小量，不需要任何统计修正；重整化方程在重叠区域经 Eqs. (4.131) 与 (4.132) 与它衔接。块尺寸增大，$$\hat{\sigma}$$ 中的 $$1 / \lambda_c$$ 退到与其他项同量阶，原子混合开始失效，涨落通道携带的统计效应必须折进方程，重整化方程与矩阵扩散方程给出两种折算方式，前者的适用体制由块的稀疏与强吸收标定，后者的适用体制由角分布接近各向同性的程度标定，各管一段。第二节的基准检验属于后一侧，杆长加长即块尺寸相对自由程不再小，约百分之十的误差、低估反射高估透射的倾向，衡量的正是离开极限区间的 LP 模型；短杆那一端，精确解与模型解同趋原子混合极限，渐近定理与数值检验在两侧互为印证。原子混合何时精确的问题至此有了完整回答，下一节把重整化的做法推广成系统的方法，按特定方式标度混合描述，得到整族精度与复杂度一同折减的重整化输运方程，Eq. (4.126) 是这一族中最简单的成员。

## 四、重整化输运方程

第二节的 LP 模型按两相混合构造，原书 4.4 节把它向两个方向推广。组分数目放开到任意 $$M$$ 个互不相溶流体（immiscible fluids），主方程模型逐字照搬，得到的仍是 $$M$$ 条形状相同的耦合方程。更关键的推广在渐近结构：这类模型拥有一整族由薄相个数 $$N$$ 标定的渐近极限，$$N$$ 个组分是薄相（thin），数量占优，截面为常量级；其余 $$M - N$$ 个组分是厚相（thick），截面与源放大 $$1 / \epsilon$$ 倍而占比是小量。上一节的渐近分析属于这个族的 $$M = 2$$、$$N = 1$$ 特例，约化靠两相特有的变量替换完成，$$M > 2$$ 时不存在有用的类似替换。本节的做法只指定薄相个数 $$N$$，不指认哪些组分薄、哪些组分厚，把 $$M$$ 条耦合方程约化成 $$N$$ 条微分方程加 $$M - N$$ 条代数方程，描述的复杂度大致按厚相个数折减；$$N = 1$$ 时归于单一的重整化输运方程。所谓重整化，操作上是把厚相在约化中被丢掉的动力学以其代数响应的近似形式喂回保留方程，统计混合的效应随之折进有效截面与有效源。书内还补做了上一节缺席的初始层与边界层分析，约化方程由此配上正确的定解条件。

先把 $$M$$ 相模型的方程写全。系综平均强度按占率分解为

$$
\langle \psi \rangle = \sum_{i = 1}^{M} p_i \psi_i ,
\tag{4.190}
$$

$$\psi_i$$ 是时空点处于流体 i 的条件下该点的系综平均强度，$$\phi_i$$ 是 $$\psi_i$$ 的角积分，$$p_i$$ 是时空点处于流体 i 的概率，记号与第二节逐项对应。条件强度满足 $$M$$ 条耦合方程，

$$
\left( \frac{1}{v} \frac{\partial}{\partial t} + \boldsymbol{\Omega} \cdot \nabla + \sigma_i \right) p_i \psi_i = \frac{\sigma_{si}}{4 \pi} p_i \phi_i + p_i S_i + \sum_{j \neq i}^{M} \frac{p_j \psi_j}{\lambda_{ji}} - p_i \psi_i \sum_{j \neq i}^{M} \frac{1}{\lambda_{ij}} , \quad 1 \leq i \leq M ,
\tag{4.191}
$$

左端是流动算子加第 i 相总截面作用在加权强度 $$p_i \psi_i$$ 上，右端依次为各向同性内散射源、内部源、其余各相转入第 i 相的流入项与本相转往其余各相的流出项。转移率 $$\lambda_{ij}$$（transition rate）由单位路径长度上的转移概率定义，

$$
\mathrm{Prob} \left( i \rightarrow j \right) = \frac{ds}{\lambda_{ij}} , \quad i \neq j ,
\tag{4.192}
$$

左端指在 s 处于流体 i 的条件下、s + ds 处于流体 j 的概率，路径元 ds 沿 $$\boldsymbol{\Omega}$$ 度量，$$\lambda_{ij}$$ 一般依赖位置、方向与时间。占率不由外部指定，它与转移率经马尔可夫方程自洽，

$$
\frac{1}{v} \frac{\partial p_i}{\partial t} + \boldsymbol{\Omega} \cdot \nabla p_i = \sum_{j \neq i}^{M} \frac{p_j}{\lambda_{ji}} - p_i \sum_{j \neq i}^{M} \frac{1}{\lambda_{ij}} ,
\tag{4.193}
$$

此式由主方程对强度变量全体积分得到，形状正是 Eq. (4.191) 去掉截面与源后的守恒部分。散射沿用第二节的近似，内散射项当作纯离散态随机变量，具体取相干各向同性，推广到一般散射核没有原则困难。

接着引入标度，极限分析取自 Malvagi 与 Pomraning (1990)，$$\epsilon$$ 是形式小参数。薄相记作 n，厚相记作 k，两组分的区分量化为：薄相截面与源保持常量级，$$\sigma_n = O ( 1 )$$、$$\sigma_{sn} = O ( 1 )$$、$$S_n = O ( 1 )$$，即原书 Eq. (4.194)；厚相相应量放大 $$1 / \epsilon$$ 倍，$$\sigma_k = O ( 1 / \epsilon )$$、$$\sigma_{sk} = O ( 1 / \epsilon )$$、$$S_k = O ( 1 / \epsilon )$$，即原书 Eq. (4.195)。厚相占比的稀少由转移率标度载入，$$\lambda_{nn} = O ( 1 )$$、$$\lambda_{nk} = O ( 1 )$$、$$\lambda_{kk} = O ( 1 )$$ 而 $$\lambda_{kn} = O ( \epsilon )$$，即原书 Eq. (4.196)。转移概率是 $$1 / \lambda_{ij}$$，材料点处在厚相时沿射线平均只走 $$O ( \epsilon )$$ 量级就转回薄相，处在薄相时平均走常量级才遭遇厚相，厚相到薄相的转移占压倒优势，这正是原书对 Eq. (4.196) 的物理陈述。代回 Eq. (4.193) 取最低阶，占比自洽地变成 $$p_n = O ( 1 )$$、$$p_k = O ( \epsilon )$$，即原书 Eq. (4.197)。按这组标度读出的图像是：厚相以小碎片弥散在薄相主体中，碎片沿射线的尺度与碎片内部的自由程同为 $$O ( \epsilon )$$，每块碎片的光学深度 $$\sigma_k \lambda_{kn}$$ 为常量级，粒子穿过一块碎片要经受一整层光学上不透明的材料。

一个直接的做法是把展开 $$\psi_i = \sum_{n} \epsilon^n \psi_i^{(n)}$$ 即原书 Eq. (4.199) 连同标度代入 Eq. (4.191) 逐阶配平。零阶解满足与 Eq. (4.191) 同形的方程，只是厚相方程里的空间与时间导数被删去，误差 $$O ( \epsilon )$$，同样约化出 $$N$$ 条微分方程加 $$M - N$$ 条代数方程。毛病在于这组方程对流体指标不对称，动手前必须指认哪些指标属于薄相，深部衰减长度也不再精确。书内由此转入只依赖 $$N$$ 的做法，以下全部推导对指标对称，这正是它更稳健的原因。

矩阵形式开始。把 Eq. (4.191) 写成

$$
\frac{d \boldsymbol{\Psi}}{d s} + \Sigma \boldsymbol{\Psi} = \frac{1}{4 \pi} \Sigma_s \boldsymbol{\Phi} + \mathbf{Q} ,
\tag{4.200}
$$

$$d / ds$$ 是 Eq. (4.191) 的对流导数，$$\boldsymbol{\Psi}$$ 以 $$p_i \psi_i$$ 为分量，$$\mathbf{Q}$$ 以 $$p_i S_i$$ 为分量，$$\boldsymbol{\Phi}$$ 是 $$\boldsymbol{\Psi}$$ 的角积分，$$\Sigma_s$$ 是对角元为 $$\sigma_{si}$$ 的对角矩阵，$$\Sigma$$ 的元素为

$$
\Sigma_{ii} = \sigma_i + \sum_{j \neq i}^{M} \frac{1}{\lambda_{ij}} , \quad \Sigma_{ij} = - \frac{1}{\lambda_{ji}} , \quad i \neq j ,
\tag{4.201}
$$

对角元是第 i 相总截面加全部转移流出率，非对角元带负号承接流入项，碰撞与转移的损失全部集中在这个矩阵里。

约化的核心是把 $$\Sigma$$ 对角化。引入模态矩阵（modal matrix）$$\mathrm{M}$$，其列由 $$\Sigma$$ 的本征向量排成，作替换

$$
\boldsymbol{\Psi} = \mathrm{M} \chi ,
\tag{4.202}
$$

代回 Eq. (4.200) 并左乘 $$\mathrm{M}^{-1}$$，得对角化后的方程即原书 Eq. (4.203)，其中

$$
\Lambda = \mathrm{M}^{-1} \Sigma \mathrm{M} ,
\tag{4.204}
$$

是对角本征值矩阵，角矩变为 $$\eta = \mathrm{M}^{-1} \boldsymbol{\Phi} = \int_{4 \pi} d \boldsymbol{\Omega} \, \chi$$，即原书 Eq. (4.205)。这一步用了各向同性统计假设，$$\lambda_{ij}$$ 不依赖方向，$$\mathrm{M}$$ 才与方向无关、得以穿过角积分；各向异性统计可以类似处理，代数更繁，书内从简。本征值记作 $$\nu$$，由特征多项式（characteristic polynomial）

$$
D ( \nu ) = \det \left( \Sigma - \nu \mathrm{I} \right) = \sum_{n = 0}^{M} \left( - 1 \right)^{M - n} c_n \nu^n = 0
\tag{4.207}
$$

确定，系数 $$c_n$$ 是 $$\Sigma$$ 全部 $$M - n$$ 阶主子式之和，$$c_M = 1$$，$$c_0$$ 即行列式。标度信息编码在 $$c_n$$ 的量阶里：$$\Sigma$$ 有 $$N$$ 列为 $$O ( 1 )$$、$$M - N$$ 列为 $$O ( 1 / \epsilon )$$，于是

$$
c_n = \begin{cases} O \left( \epsilon^{- \left( M - N \right)} \right) , & 0 \leq n \leq N , \\ O \left( \epsilon^{- \left( M - n \right)} \right) , & N + 1 \leq n \leq M , \end{cases}
\tag{4.208}
$$

代回 Eq. (4.207) 数根：$$\nu = O ( 1 )$$ 时多项式只剩前一段的项，得 $$N$$ 个常量级根，即原书 Eq. (4.209)；$$\nu = O ( 1 / \epsilon )$$ 时只剩后一段的项，得 $$M - N$$ 个 $$1 / \epsilon$$ 量级根，即原书 Eq. (4.210)，$$M$$ 个本征值无一漏网。这条论证自始至终只用到个数 $$N$$，没有指认任何具体流体，这是它与直接展开法的关键差别。以下按 $$\nu_1 \leq \nu_2 \leq \cdots \leq \nu_M$$ 排序，即原书 Eq. (4.211)，$$\mathrm{M}$$ 的前 $$N$$ 列对应常量级本征值，其余列对应 $$1 / \epsilon$$ 量级本征值，每个本征向量归一到长度 $$O ( 1 )$$，引入 $$\mathrm{M}$$ 不引入人为标度。本征值的物理身份值得一记：定常、无源、纯吸收、系数空间均匀时，Eq. (4.200) 的齐次解按 $$e^{- \nu s}$$ 衰减，本征值就是混合物整体的衰减常数族，这条事实到本节末尾会变成重整化方程最硬的性质。

继续装配标度。引入对角矩阵 $$\mathrm{L}$$ 与 $$\mathrm{U}$$，前者在快模位置取 1、其余取 0，即原书 Eq. (4.212)，后者取相反位置，即原书 Eq. (4.213)，$$\mathrm{L} + \mathrm{U} = \mathrm{I}$$，作用是把本征值矩阵劈成慢快两块，$$\Lambda \rightarrow \Lambda \mathrm{U} + \epsilon^{-1} \Lambda \mathrm{L}$$，即原书 Eq. (4.214)。源向量的全部分量同为 $$O ( 1 )$$，即原书 Eq. (4.215)；散射项借 $$\Sigma_s = c \Sigma$$、$$c^{-1} = \Sigma \Sigma_s^{-1}$$ 归并，即原书 Eq. (4.216)，可验证 $$c$$ 与 $$\mathrm{M}^{-1} c \mathrm{M}$$ 皆为 $$O ( 1 )$$，故 $$\mathrm{M}^{-1} \Sigma_s \mathrm{M}$$ 的列按慢快同款劈开，即原书 Eqs. (4.217) 与 (4.218)。内部区域里取 $$d / ds = O ( 1 )$$，并设 $$d \mathrm{M} / ds = O ( 1 )$$，即截面与转移率随时空缓变，求导不抬升量阶。装配完毕，$$\chi$$ 变量的标度方程为

$$
\mathrm{M}^{-1} \frac{d \left( \mathrm{M} \chi \right)}{d s} + \Lambda \mathrm{U} \chi + \frac{1}{\epsilon} \Lambda \mathrm{L} \chi = \frac{1}{4 \pi} \left( \mathrm{M}^{-1} \Sigma_s \mathrm{M} \mathrm{U} \eta + \frac{1}{\epsilon} \mathrm{M}^{-1} \Sigma_s \mathrm{M} \mathrm{L} \eta \right) + \mathrm{M}^{-1} \mathbf{Q} ,
\tag{4.219}
$$

左端是流动项加慢模衰减再加带 $$\epsilon^{-1}$$ 的快模衰减，右端是慢、快两组散射源加源项，快模的弛豫时标与衰减长度都被压到 $$O ( \epsilon )$$。换回物理变量 $$\boldsymbol{\Psi}$$ 的等价形式即原书 Eq. (4.220)。两条标度方程只依赖 $$N$$，没有任何流体指标被特殊对待。

把展开 $$\chi = \sum_{n} \epsilon^n \chi^{(n)}$$ 即原书 Eq. (4.221) 代入 Eq. (4.219) 逐阶配平。$$\epsilon^{-1}$$ 阶给出

$$
\Lambda \mathrm{L} \chi^{(0)} = \frac{1}{4 \pi} \mathrm{M}^{-1} \Sigma_s \mathrm{M} \mathrm{L} \eta^{(0)} ,
\tag{4.222}
$$

对全立体角积分，得 $$\left( \Lambda - \mathrm{M}^{-1} \Sigma_s \mathrm{M} \right) \mathrm{L} \eta^{(0)} = 0$$，即原书 Eq. (4.224)，系数矩阵非奇异，故 $$\mathrm{L} \eta^{(0)} = 0$$ 即原书 Eq. (4.225)；代回 Eq. (4.222) 再用 $$\Lambda$$ 的非奇异性，得 $$\mathrm{L} \chi^{(0)} = 0$$ 即原书 Eq. (4.226)。零阶的快模全部为零，厚相分量不携带独立的角分布场，其行为完全由慢模牵引。

$$\epsilon^0$$ 阶方程即原书 Eq. (4.223)。左乘 $$\mathrm{L}$$ 投影出快模方程，即原书 Eq. (4.227)，其中的导数项看似 $$O ( 1 )$$，实则 $$O ( \epsilon )$$：本征向量的结构使乘积 $$\mathrm{M}^{-1} \left( d \mathrm{M} / ds \right)$$ 除左下角 $$N$$ 列乘 $$M - N$$ 行的子块为 $$O ( \epsilon )$$ 外全为 $$O ( 1 )$$，而零阶解只有慢模成分 $$\chi^{(0)} = \mathrm{U} \chi^{(0)}$$，即原书 Eqs. (4.228) 与 (4.229)，恰好躲开那个子块，即原书 Eq. (4.230)；该项本属下一阶方程，合法丢弃。角积分后，快模一阶矩满足

$$
\left( \Lambda - \mathrm{L} \mathrm{M}^{-1} \Sigma_s \mathrm{M} \right) \mathrm{L} \eta^{(1)} = \mathrm{L} \mathrm{M}^{-1} \mathbf{Q}_0 + \mathrm{L} \mathrm{M}^{-1} \Sigma_s \mathrm{M} \mathrm{U} \eta^{(0)} ,
\tag{4.231}
$$

$$\mathbf{Q}_0 = \int_{4 \pi} d \boldsymbol{\Omega} \, \mathbf{Q}$$ 是源的角矩，即原书 Eq. (4.232)，系数矩阵

$$
H = \Lambda - \mathrm{L} \mathrm{M}^{-1} \Sigma_s \mathrm{M}
\tag{4.233}
$$

非奇异，解出

$$
\mathrm{L} \eta^{(1)} = H^{-1} \mathrm{L} \left( \mathrm{M}^{-1} \mathbf{Q}_0 + \mathrm{M}^{-1} \Sigma_s \mathrm{M} \mathrm{U} \eta^{(0)} \right) ,
\tag{4.234}
$$

这是整节约化的枢纽。快模不携带独立的场，它的一阶矩却由慢模强度与源经 $$H^{-1}$$ 完全决定，$$H^{-1}$$ 就是厚相子系统的代数响应算子。左乘 $$\mathrm{U}$$ 得慢模方程，即原书 Eq. (4.235)，代 Eq. (4.234) 入内，得书内标注为关键结果的 Eq. (4.236)：厚相响应以 $$H^{-1}$$ 项回到慢模方程，这一步就是重整化的操作本体。最后以 $$\chi = \chi^{(0)} + O ( \epsilon )$$ 即原书 Eq. (4.237) 收拢，写成约化方程组。快模约束为 $$\mathrm{L} \chi = O ( \epsilon )$$，即原书 Eq. (4.238)；慢模的 $$N$$ 条输运方程为

$$
\mathrm{U} \mathrm{M}^{-1} \frac{d \left( \mathrm{M} \mathrm{U} \chi \right)}{d s} + \Lambda \mathrm{U} \chi = \mathrm{U} \mathrm{M}^{-1} \mathbf{Q} + \frac{1}{4 \pi} \mathrm{U} \mathrm{M}^{-1} \Sigma_s \mathrm{M} H^{-1} \mathrm{L} \mathrm{M}^{-1} \mathbf{Q}_0 + \frac{1}{4 \pi} \mathrm{U} \mathrm{M}^{-1} \Sigma_s \mathrm{M} H^{-1} \Lambda \mathrm{U} \eta + O ( \epsilon ) ,
\tag{4.239}
$$

合并散射两项时用了矩阵恒等式，即原书 Eq. (4.240)。含 $$H^{-1}$$ 的两项就是喂回的厚相响应，统计混合的效应由此进入方程。换回原变量：约束为 $$\mathrm{L} \mathrm{M}^{-1} \boldsymbol{\Psi} = O ( \epsilon )$$，即原书 Eq. (4.241)，输运方程为

$$
\mathrm{U} \mathrm{M}^{-1} \frac{d \boldsymbol{\Psi}}{d s} + \mathrm{U} \mathrm{M}^{-1} \Sigma \boldsymbol{\Psi} = \mathrm{U} \mathrm{M}^{-1} \mathbf{Q} + \frac{1}{4 \pi} \mathrm{U} \mathrm{M}^{-1} \Sigma_s \mathrm{M} H^{-1} \mathrm{L} \mathrm{M}^{-1} \mathbf{Q}_0 + \frac{1}{4 \pi} \mathrm{U} \mathrm{M}^{-1} \Sigma_s \mathrm{M} H^{-1} \Lambda \mathrm{U} \mathrm{M}^{-1} \boldsymbol{\Phi} + O ( \epsilon ) ,
\tag{4.242}
$$

其中 $$H = \left( \mathrm{M}^{-1} \Sigma - \mathrm{L} \mathrm{M}^{-1} \Sigma_s \right) \mathrm{M}$$，即原书 Eq. (4.243)。Eq. (4.241) 提供 $$M - N$$ 条代数方程，Eq. (4.242) 提供 $$N$$ 条耦合微分方程，系综平均由解直接求和，$$\langle \psi \rangle = \mathbf{P}^T \boldsymbol{\Psi}$$，即原书 Eq. (4.244)，$$\mathbf{P}$$ 是全 1 列向量。

书内强调两条性质。一条关于对称性：方程组对流体指标完全对称，使用时只需给出 $$N$$；$$N$$ 由想约化掉多少方程决定，$$N$$ 越小微分方程越少，问题离渐近极限越远时精度随之下降。另一条关于衰减长度：$$N$$ 阶约化精确保持全问题 $$N$$ 个最大的特征衰减长度，$$\Lambda$$ 的对角元正是 $$\Sigma$$ 的本征值，约化丢掉的只是 $$O ( 1 / \epsilon )$$ 的快模本征值，常量级的 $$N$$ 个原样保留；$$N = 1$$ 时最小的本征值得以存活，深部指数衰减率精确，哪怕物理问题离导出方程的渐近极限很远。这条性质是本节方法相对上一节的实质优势，$$M = 2$$ 时也成立，两套处理只在 $$\epsilon$$ 真正趋零时才渐近等价。

约化砍掉了快模的导数，方程降阶，定解条件必须重新核算。初始条件方面，完整方程组带初始数据 $$\boldsymbol{\Psi} ( \mathbf{r} , \boldsymbol{\Omega} , 0 ) = \boldsymbol{\gamma} ( \mathbf{r} , \boldsymbol{\Omega} )$$，即原书 Eq. (4.245)。初始时刻附近解随时间快变，引入标度时间 $$\tau = t / \epsilon$$，对流导数多出 $$\epsilon^{-1} v^{-1} \partial / \partial \tau$$ 项，即原书 Eq. (4.246)，代入 Eq. (4.219) 得初始层方程，即原书 Eq. (4.247)。最低阶给出快模的弛豫问题，$$\mathrm{U}$$ 分量与 $$\mathrm{L}$$ 分量解耦，$$\mathrm{L}$$ 分量连同其角矩按指数在 $$\tau$$ 尺度上衰减归零，即原书 Eqs. (4.248) 至 (4.254)；把 $$\mathrm{U} \chi_i$$ 对时间从零积到无穷，再与内部解作渐近匹配（asymptotic matching），得约化方程组的初始条件

$$
\mathrm{U} \mathrm{M}^{-1} \boldsymbol{\Psi} ( \mathbf{r} , \boldsymbol{\Omega} , 0 ) = \mathrm{U} \mathrm{M}^{-1} \boldsymbol{\gamma} ( \mathbf{r} , \boldsymbol{\Omega} ) + \frac{1}{4 \pi} \mathrm{U} \mathrm{M}^{-1} \Sigma_s \mathrm{M} H^{-1} \mathrm{L} \mathrm{M}^{-1} \boldsymbol{\gamma}_0 ( \mathbf{r} ) + O ( \epsilon ) ,
\tag{4.258}
$$

各矩阵取 $$t = 0$$ 的值。三条注记随之而来。误差 $$O ( \epsilon )$$，与所配方程同阶；每个空间点独立成立，$$\mathbf{r}$$ 在式中只是参数；$$\boldsymbol{\gamma}_0$$ 是初始数据的角矩，即原书 Eq. (4.254)，它的出现不奇怪，初始条件等价于作用在 $$t = 0$$ 的 δ 型时间源，而约化方程里本来就带源角矩 $$\mathbf{Q}_0$$，纯吸收即 $$\sigma_{si} = 0$$ 时这两个复杂项一并消失。快模一侧的匹配自动成立，$$\mathrm{L} \chi_i$$ 指数衰减到零，内部解的 $$\mathrm{L} \chi$$ 恒为零。

边界条件同理。完整方程组在表面上取给定入射数据 $$\boldsymbol{\Psi} = \boldsymbol{\Gamma}$$ 于 $$\mathbf{n} \cdot \boldsymbol{\Omega} < 0$$，即原书 Eq. (4.259)，$$\mathbf{n}$$ 是边界处的外法向单位向量。边界邻域内法向梯度快变，取内法向坐标 $$z$$ 与标度坐标 $$\tau = z / \epsilon$$，对流导数多出 $$\mu \epsilon^{-1} \partial / \partial \tau$$ 项，$$\mu = - \mathbf{n} \cdot \boldsymbol{\Omega}$$，即原书 Eq. (4.260)，代入 Eq. (4.219) 得边界层方程，即原书 Eqs. (4.261) 与 (4.262)。此后的代数与初始层平行，书内径直给出结果，

$$
\left( \mathbf{n} \cdot \boldsymbol{\Omega} \right) \mathrm{U} \mathrm{M}^{-1} \boldsymbol{\Psi} \left( \mathbf{r}_s , \boldsymbol{\Omega} , t \right) = \left( \mathbf{n} \cdot \boldsymbol{\Omega} \right) \mathrm{U} \mathrm{M}^{-1} \boldsymbol{\Gamma} \left( \mathbf{r}_s , \boldsymbol{\Omega} , t \right) - \frac{1}{4 \pi} \mathrm{U} \mathrm{M}^{-1} \Sigma_s \mathrm{M} H^{-1} \mathrm{L} \mathbf{F} \left( \mathbf{r}_s , t \right) + O ( \epsilon ) , \quad \mathbf{n} \cdot \boldsymbol{\Omega} < 0 ,
\tag{4.263}
$$

其中通量向量 $$\mathrm{L} \mathbf{F} = \int_{4 \pi} d \boldsymbol{\Omega} \, \mu \, \mathrm{L} \chi_b$$，即原书 Eq. (4.264)，由一个正则半空间问题决定：$$\mathrm{L} \chi_b$$ 满足多群（multigroup）反照率（albedo）方程

$$
\mu \frac{\partial \left( \mathrm{L} \chi_b \right)}{\partial \tau} + \Lambda \mathrm{L} \chi_b = \frac{1}{4 \pi} \mathrm{L} \mathrm{M}^{-1} \Sigma_s \mathrm{M} \mathrm{L} \eta_b , \quad 0 \leq \tau < \infty ,
\tag{4.265}
$$

表面取入射数据的投影、无穷远处有界，即原书 Eqs. (4.266) 与 (4.267)。这是定常、无源、系数空间均匀的半空间输运问题，原则上可用 Wiener-Hopf 方法、奇异本征函数法（Case 与 Zweifel, 1967）或不变性原理（Chandrasekhar, 1960）求解。只有一个厚相时退化为标量问题，$$\mathrm{L} \mathbf{F}$$ 是入射强度与 Chandrasekhar H 函数的角积分，经典结果；两个厚相时的分析由 Siewert 与 Ishiguro (1972) 给出；厚相更多时书内说明文献中尚无现成解。四条注记与初始层平行：条件与方程的误差同为 $$O ( \epsilon )$$；时间只是参数；$$\mathrm{L} \mathbf{F}$$ 是各向同性分量，入射束与表面源地位相当；快模两侧同为零，匹配无碍。

$$N = 1$$ 时只剩一条非零方程，约化方程组写成单一的重整化输运方程，形状与普通输运方程全同，系数换成有效量。$$\mathrm{U}$$ 只剩一个非零元，对任意列向量 $$\mathbf{v}$$ 与方阵 $$\mathbf{A}$$ 有 $$\mathrm{U} \mathbf{v} = \mathbf{J} v_1$$、$$\mathrm{U} \mathbf{A}$$ 只保留第一行，即原书 Eq. (4.268)，$$\mathbf{J}$$ 是仅第一个分量为 1 的列向量；Eq. (4.239) 于是只含一条非零方程，左乘 $$\mathbf{J}^T$$ 抽出，即原书 Eq. (4.269)。系综平均与它的联系为 $$\langle \psi \rangle = \left( \mathbf{P}^T \mathrm{M} \mathbf{J} \right) \chi_1 + O ( \epsilon )$$，即原书 Eqs. (4.270) 至 (4.272)；本征向量结构再给出 $$\mathrm{M} \mathbf{J} / \left( \mathbf{P}^T \mathrm{M} \mathbf{J} \right) = \mathbf{k} + O ( \epsilon )$$，即原书 Eq. (4.274)，$$\mathbf{k}$$ 只有一个非零分量，归一化后取 1，导数前的系数得以提出导数之外。整理得重整化输运方程

$$
\frac{d \langle \psi \rangle}{d s} + \sigma_{eff} \langle \psi \rangle = \frac{\sigma_{s , eff}}{4 \pi} \langle \phi \rangle + S_{eff} + O ( \epsilon ) ,
\tag{4.275}
$$

有效系数为

$$
\sigma_{eff} = \nu_1 ,
\tag{4.276}
$$

$$
\sigma_{s , eff} = \left( \mathbf{J}^T \mathrm{M}^{-1} \Sigma_s \mathrm{M} H^{-1} \mathbf{J} \right) \nu_1 ,
\tag{4.277}
$$

$$
S_{eff} = \left( \mathbf{P}^T \mathrm{M} \mathbf{J} \right) \left( \mathbf{J}^T \mathrm{M}^{-1} \mathbf{Q} \right) + \frac{1}{4 \pi} \left( \mathbf{P}^T \mathrm{M} \mathbf{J} \right) \left( \mathbf{J}^T \mathrm{M}^{-1} \Sigma_s \mathrm{M} H^{-1} \mathrm{L} \mathrm{M}^{-1} \mathbf{Q}_0 \right) ,
\tag{4.278}
$$

有效总截面就是 $$\Sigma$$ 的最小本征值 $$\nu_1$$，深部衰减率因此精确；有效散射截面与有效源是本征向量、$$H^{-1}$$ 响应链与源角矩的矩阵组合，厚相的统计影响全部浓缩在这几个矩阵因子里。后两个表达式还能写成只牵涉本征向量的显式形状：取转置矩阵的本征问题 $$\Sigma^T \mathbf{y} = \nu \mathbf{y}$$，即原书 Eq. (4.279)，左右本征向量按 $$\mathbf{y}^T \mathbf{x} = 1$$ 归一，即原书 Eq. (4.280)，两个模态矩阵满足 $$\mathrm{M}^{-1} = \left( \mathrm{M}^* \right)^T$$，即原书 Eq. (4.281)，于是

$$
\sigma_{s , eff} = \frac{\left( \mathbf{y}_1^T \Sigma_s \mathrm{M} H^{-1} \mathrm{M}^{-1} \mathbf{x}_1 \right) \nu_1}{\mathbf{y}_1^T \mathbf{x}_1} ,
\tag{4.282}
$$

$$
S_{eff} = \frac{\left( \mathbf{P}^T \mathbf{x}_1 \right) \left( \mathbf{y}_1^T \mathbf{Q} \right)}{\mathbf{y}_1^T \mathbf{x}_1} + \frac{1}{4 \pi} \frac{\left( \mathbf{P}^T \mathbf{x}_1 \right) \left( \mathbf{y}_1^T \Sigma_s \mathrm{M} H^{-1} \mathrm{L} \mathrm{M}^{-1} \mathbf{Q}_0 \right)}{\mathbf{y}_1^T \mathbf{x}_1} ,
\tag{4.283}
$$

$$\mathbf{x}_1$$、$$\mathbf{y}_1$$ 是 $$\nu_1$$ 对应的右、左本征向量，分母是左右本征向量的配对归一化因子。初始与边界条件经同样的投影操作从 Eqs. (4.258) 与 (4.263) 转换而来，即原书 Eqs. (4.284) 与 (4.285)，权重组合类似；边界条件仍需半空间问题的 $$\mathbf{F}$$，那是一个含 $$M - 1$$ 条耦合方程的矩阵输运问题，复杂在于方程数目，简单在于定常、无源、系数均匀的半空间设定，规模已远小于原问题。

与上一节渐近处理的对照在 $$M = 2$$ 完成。记 $$\lambda_1 = \lambda_{12}$$、$$\lambda_2 = \lambda_{21}$$，本征值满足二次方程，即原书 Eq. (4.286)，$$\sigma_{eff}$$ 取其最小根，

$$
\sigma_{eff} = \frac{1}{2} \left( \sigma_1 + \sigma_2 + \frac{1}{\lambda_1} + \frac{1}{\lambda_2} \right) - \frac{1}{2} \left[ \left( \sigma_1 + \sigma_2 + \frac{1}{\lambda_1} + \frac{1}{\lambda_2} \right)^2 - 4 \left( \sigma_1 \sigma_2 + \frac{\sigma_2}{\lambda_1} + \frac{\sigma_1}{\lambda_2} \right) \right]^{1/2} ,
\tag{4.287}
$$

求常量级根时 $$\nu^2$$ 项本身只是 $$O ( \epsilon )$$，弃去得渐近等价的显式式

$$
\sigma_{eff} = \left( \sigma_1 \sigma_2 + \frac{\sigma_2}{\lambda_1} + \frac{\sigma_1}{\lambda_2} \right) \left( \sigma_1 + \sigma_2 + \frac{1}{\lambda_1} + \frac{1}{\lambda_2} \right)^{-1} ,
\tag{4.288}
$$

上一节的对应结果，即原书 Eq. (4.129)、齐次统计下即原书 Eq. (3.148)，与第三篇核对过的有效衰减系数同属一族，把流体指标换成 1、2 后为

$$
\sigma_{eff} = \left( \sigma_1 \sigma_2 + \frac{\sigma_2}{\lambda_1} + \frac{\sigma_1}{\lambda_2} \right) \left( \frac{\lambda_1 \sigma_2 + \lambda_2 \sigma_1}{\lambda_1 + \lambda_2} + \frac{1}{\lambda_1} + \frac{1}{\lambda_2} \right)^{-1} ,
\tag{4.289}
$$

三个表达式都对指标对称，指认谁是薄相并非必要；三个表达式代数上互不相同，却在 $$\epsilon \rightarrow 0$$ 时趋于同一极限。指定流体 1 为薄相，三者共同给出

$$
\sigma_{eff} = \frac{\sigma_1 \lambda_1 + \sigma_2 \lambda_2 + \sigma_1 \sigma_2 \lambda_1 \lambda_2}{\lambda_1 \left( 1 + \sigma_2 \lambda_2 \right)} + O ( \epsilon ) ,
\tag{4.290}
$$

书内的取舍明确：Eq. (4.287) 最稳健，无论物理问题离渐近极限多远都给出精确的深部衰减长度，Eqs. (4.288) 与 (4.289) 只在极限附近与它合流。有效散射截面与有效源情形相同：由 Eqs. (4.282) 与 (4.283) 算出的结果与上一节 Eqs. (4.127) 至 (4.129) 代数上不同，但都对指标对称、且渐近等价；指定流体 1 为薄相、记 $$\sigma_{ai} = \sigma_i - \sigma_{si}$$ 后，两套表达式给出同一批极限，

$$
\sigma_{s , eff} = \frac{\sigma_{s1} \lambda_1 \left( 1 + \sigma_{a2} \lambda_2 \right) + \sigma_{s2} \lambda_2 / \left( 1 + \sigma_2 \lambda_2 \right)}{\lambda_1 \left( 1 + \sigma_{a2} \lambda_2 \right)} + O ( \epsilon ) ,
\tag{4.291}
$$

$$
S_{eff} = p_1 S_1 \left( \boldsymbol{\Omega} \right) + \frac{p_2 S_2 \left( \boldsymbol{\Omega} \right)}{1 + \sigma_2 \lambda_2} + \frac{\sigma_{s2} \lambda_2 p_2}{4 \pi \left( 1 + \sigma_2 \lambda_2 \right) \left( 1 + \sigma_{a2} \lambda_2 \right)} \int_{4 \pi} d \boldsymbol{\Omega}' S_2 \left( \boldsymbol{\Omega}' \right) + O ( \epsilon ) ,
\tag{4.292}
$$

不同的渐近路线得出代数上不同的有效系数，彼此相差 $$O ( \epsilon )$$，这是随机混合渐近分析里反复出现的格局。

至此重整化把 LP 模型的适用范围推到任意组分数的马尔可夫混合：只要混合物存在厚薄分层，$$M$$ 条耦合方程就能按厚相个数折减成 $$N$$ 条微分方程，折减既不要求指认谁薄谁厚，又在远离渐近极限处保持精确的深部衰减率；代价是这一族方程仍属近似模型，散射与时间依赖在场时主方程本身并非精确处理。下一节转入受限精确处理，对平面几何、定常、总截面散射核与内部源服从共同统计的一类混合物给出含散射的精确形式体系。

## 五、受限精确处理：把随机性装进光学深度

前四节走的是近似路线：Liouville 主方程在无散射定常时精确，散射与时间依赖一旦在场就只剩近似模型，渐近极限与重整化都在为这套模型的误差画像。4.5 节是原书全章的收尾，路线反过来：先圈定一类受限问题，对它的每个实现都精确求解，再按统计分布加权一次得到系综平均。受限圈定的是三件事，几何为平面对称（planar symmetry）、输运定常、总截面 $$\sigma$$、散射核 $$\sigma_s$$ 与内部源 $$Q$$ 三者服从共同统计（common statistics），共同统计的精确含义马上给出；混合物本身的统计则完全任意，不限于马尔可夫，显式结果在二相齐次马尔可夫统计下给出。还有一点先交代，本节保留能量变量 $$E$$，是全章唯一不按单群简化的地方，原因在变换本身，光学深度按每条能量的截面单独定义，散射核的能量转移随之进入公式；全部公式在单群下划去能量积分即得单群版本，结构不变。

出发点是平面几何的定常线性输运方程，即原书 Eq. (1.76) 的一次改写，

$$
\mu \frac{\partial I(z, E, \mu)}{\partial z} + \sigma(z, E) I(z, E, \mu) = Q(z, E, \mu) + \int_{0}^{\infty} dE' \int_{-1}^{1} d\mu' \, \sigma_s(z, E' \rightarrow E, \mu' \rightarrow \mu) I(z, E', \mu') , \quad 0 \leq z \leq t ,
\tag{4.293}
$$

逐项认一遍。$$I(z, E, \mu)$$ 是粒子强度（intensity），定义为粒子速度与粒子数分布函数之积；$$z$$、$$E$$、$$\mu$$ 依次是空间、能量与角度变量，$$\mu$$ 是粒子速度与 $$z$$ 轴正向夹角的余弦；$$\sigma(z, E)$$ 是总碰撞截面；散射核 $$\sigma_s(z, E' \rightarrow E, \mu' \rightarrow \mu)$$ 把粒子从能量 $$E'$$、角余弦 $$\mu'$$ 散射到 $$E$$、$$\mu$$；$$Q(z, E, \mu)$$ 是任意内部源。变量名故意换作 $$I$$ 与 $$Q$$，把 $$\psi$$ 与 $$S$$ 留给光学深度空间的改写。方程取在占据 $$0 \leq z \leq t$$ 的平板上，$$\sigma$$、$$\sigma_s$$ 与 $$Q$$ 是三个随机输入，各按已知统计涨落，边界条件则非随机，

$$
I(0, E, \mu) = \Gamma_{+}(E, \mu) , \quad \mu > 0 ,
\tag{4.294}
$$

$$
I(t, E, \mu) = \Gamma_{-}(E, \mu) , \quad \mu < 0 ,
\tag{4.295}
$$

$$\Gamma_{\pm}$$ 是给定的边界入射数据。要解的目标量是系综平均强度 $$\langle I(z, E, \mu) \rangle$$。

分析的钥匙是引入光学深度（optical depth）变量 $$\tau$$，

$$
\tau(z, E) = \int_{0}^{z} dz' \, \sigma(z', E) ,
\tag{4.296}
$$

定义按每条能量单独给出，同一段几何路径对不同能量的粒子对应不同的光学深度。以 $$\tau$$ 为自变量，方程 (4.293) 变为

$$
\mu \frac{\partial \psi(\tau, E, \mu)}{\partial \tau} + \psi(\tau, E, \mu) = S(\tau, E, \mu) + \int_{0}^{\infty} dE' \int_{-1}^{1} d\mu' \, \omega(\tau, E' \rightarrow E, \mu' \rightarrow \mu) \psi(\tau, E', \mu') , \quad 0 \leq \tau \leq T ,
\tag{4.297}
$$

其中

$$
\psi(\tau, E, \mu) = I(z, E, \mu) ,
\tag{4.298}
$$

$$
\omega(\tau, E' \rightarrow E, \mu' \rightarrow \mu) = \frac{\sigma_s(z, E' \rightarrow E, \mu' \rightarrow \mu)}{\sigma(z, E)} ,
\tag{4.299}
$$

$$
S(\tau, E, \mu) = \frac{Q(z, E, \mu)}{\sigma(z, E)} ,
\tag{4.300}
$$

形式与 (4.293) 相同而总截面从微分项里消失，这是光学深度形式的标准收益：沿 $$\mu$$ 方向行进 $$d\tau$$ 光学深度，碰撞以概率 $$d\tau$$ 发生，未碰撞的强度按 $$e^{-\tau}$$ 衰减，截面本身退入背景。散射核与源同时按当地总截面归一，得到归一化的散射比例 $$\omega$$ 与重整化源强 $$S$$。式 (4.297) 的定义域是 $$0 \leq \tau \leq T$$，$$T$$ 是系统的光学厚度（optical thickness），同样按能量计，

$$
T(t, E) = \int_{0}^{t} dz' \, \sigma(z', E) ,
\tag{4.301}
$$

两个边界条件随之换到光学深度端点，

$$
\psi(0, E, \mu) = \Gamma_{+}(E, \mu) , \quad \mu > 0 ,
\tag{4.302}
$$

$$
\psi(T, E, \mu) = \Gamma_{-}(E, \mu) , \quad \mu < 0 ,
\tag{4.303}
$$

构成光学深度空间里的完整输运问题。

现在落到 restricted 的精确含义。原书假设 $$\sigma$$、$$\sigma_s$$ 与 $$Q$$ 服从同一组统计，强到足以保证两个比值 $$\omega = \sigma_s / \sigma$$ 与 $$S = Q / \sigma$$ 是非随机量：随机性只在分子与分母里随材料同步出现，一除就消掉。在此假设下，问题 (4.297)、(4.302) 与 (4.303) 的随机性只剩两处，光学深度变量 $$\tau$$ 与系统光学厚度 $$T$$，统计因此完全收进联合概率密度 $$P(\tau, T; z, t)$$。它的定义是：$$P \, d\tau \, dT$$ 为如下事件的概率，给定几何位置 $$z$$ 与几何厚度 $$t$$，位置 $$z$$ 处的光学深度落在 $$\tau$$ 与 $$\tau + d\tau$$ 之间，同时厚度 $$t$$ 对应的光学厚度落在 $$T$$ 与 $$T + dT$$ 之间。系综平均强度由一次加权积分给出，

$$
\langle I(z, E, \mu) \rangle = \langle \psi(\tau, E, \mu; T) \rangle = \int_{0}^{\infty} dT \int_{0}^{\infty} d\tau \, P(\tau, T; z, t) \, \psi(\tau, E, \mu; T) .
\tag{4.304}
$$

记号 $$\psi(\tau, E, \mu; T)$$ 提醒解还依赖系统的光学厚度 $$T$$，边界条件 (4.303) 写在 $$\tau = T$$ 处，不同厚度的实现给出不同的解。式 (4.304) 是逐实现精确的：每个实现对应一对 $$(\tau, T)$$ 与一个精确解 $$\psi$$，统计只负责按 $$P$$ 加权，近似模型的误差分析在这里没有位置。

一般位置的 $$P$$ 是二维分布，式 (4.304) 是双重积分。两个特化点让积分坍缩，共同点是边界把一个随机量钉死。第一个特化点是左边界 $$z = 0$$，此处光学深度确定为零，$$P$$ 带一个狄拉克函数（Dirac delta function），

$$
P(\tau, T; 0, t) = f(T; t) \, \delta(\tau) ,
\tag{4.305}
$$

代回 (4.304)，$$\tau$$ 积分立即可做，得

$$
\langle I(0, E, \mu) \rangle = \int_{0}^{\infty} dT \, f(T; t) \, \psi(0, E, \mu; T) .
\tag{4.306}
$$

令 $$t$$ 与 $$T$$ 一同趋于无限，即半空间（half-space）极限，解 $$\psi(0, E, \mu; T)$$ 不再依赖 $$T$$，可以提出积分号外，剩下的积分因 $$f(T; t)$$ 归一而等于一，于是有书中那个极简的结果，

$$
\langle I(0, E, \mu) \rangle = \psi(0, E, \mu; \infty) .
\tag{4.307}
$$

半空间极限下左边界的系综平均强度就是非随机问题的解，即方程 (4.297) 加边界条件 (4.302) 在 $$T = \infty$$ 时的解，原边界条件 (4.303) 换成 $$\tau = \infty$$ 处的有限性条件。物理解读直接了当：右边界隔着无穷光学深度，把系统取到多厚都得到同一个左边界解，厚度涨落传不进边界取值，统计的痕迹在极限里消失。第二个特化点是右边界 $$z = t$$，此处 $$\tau$$ 与 $$T$$ 重合为同一个量，

$$
P(\tau, T; t, t) = f(T; t) \, \delta(\tau - T) ,
\tag{4.308}
$$

式 (4.304) 随之化成单积分，

$$
\langle I(t, E, \mu) \rangle = \int_{0}^{\infty} dT \, f(T; t) \, \psi(T, E, \mu) ,
\tag{4.309}
$$

记号上把 $$\psi(T, E, \mu; T)$$ 写作 $$\psi(T, E, \mu)$$，此处的第二个 $$T$$ 依赖是冗余的，删去。两处出现的 $$f(T; t)$$ 是系统光学厚度的概率密度，定义为：$$f \, dT$$ 是给定几何厚度 $$t$$ 时系统光学厚度落在 $$T$$ 与 $$T + dT$$ 之间的概率。左边界对厚度分布平均入射面的解，右边界对同一分布平均出射面的解，中间位置才需要完整的二维 $$P$$。

式 (4.304) 的表述对任意统计成立，前提只有 $$\omega$$ 与 $$S$$ 非随机，全部统计信息装在 $$P(\tau, T; z, t)$$ 里；从输运的角度看，$$P$$ 视为已知。二相齐次马尔可夫统计下 $$P$$ 有可分离的显式结构，两相材料以下标 0 与 1 标记，

$$
P(\tau, T; z, t) = \sum_{i=0}^{1} p_i \, f_i(\tau; z) \, f_i(T - \tau, t - z) ,
\tag{4.310}
$$

这个形状来自马尔可夫统计与无记忆（no memory）处境的等价认同。$$p_i$$ 是系统内任一点处于材料 $$i$$ 的概率，用两种材料交替平板的平均板厚 $$\lambda_i$$ 表出，即原书 Eq. (2.92)（第二篇），

$$
p_i = \frac{\lambda_i}{\lambda_0 + \lambda_1} ,
\tag{4.311}
$$

齐次马尔可夫统计下板厚按指数分布、均值 $$\lambda_i$$，马尔可夫假设等价于经典泊松过程（Poisson process），即原书 Eq. (2.61) 取 $$\Lambda_i = \lambda_i$$ 的情形，线统计的这套语言在第二篇已经备好。

条件分布函数（conditional distribution function）的定义要停一下讲清。$$f_i(\tau; z)$$ 的含义是：$$f_i \, d\tau$$ 为给定几何深度 $$z$$、且给定 $$z$$ 处于材料 $$i$$ 时，该点光学深度落在 $$\tau$$ 与 $$\tau + d\tau$$ 之间的概率，它是条件在材料标识上的分布。式 (4.310) 的第二个因子 $$f_i(T - \tau, t - z)$$ 是同一族条件分布，变量换成剩余量：从中点到右边界还剩几何距离 $$t - z$$、光学厚度还差 $$T - \tau$$，条件是界面点 $$z$$ 处于材料 $$i$$；无记忆性质保证前后两段条件分布同族同指标，联合分布才分解成条件分布之积。无条件的分布按态概率组装，式 (4.305) 与 (4.308) 中的 $$f$$ 即由此而来，

$$
f(\tau; z) = p_0 f_0(\tau; z) + p_1 f_1(\tau; z) ,
\tag{4.312}
$$

先问处于哪种材料，再按份额加权，马尔可夫统计下权重恰为 $$p_i$$。

齐次二相马尔可夫统计下 $$f_i(\tau; z)$$ 有闭式，即原书第三章第五节已导出的光学深度分布，特别是原书 Eq. (3.187)，第三篇处理平均透射时用过同一件产品，此处直接取用。把 $$f_i$$ 写成对应累积分布函数（cumulative distribution function）$$F_i(\tau; z)$$ 的导数更方便，

$$
F_i(\tau; z) = \int_{0}^{\tau} d\tau' \, f_i(\tau'; z) ,
\tag{4.313}
$$

与文献一致，原书引 Pomraning (1988a)，两相截面按 $$\sigma_1 \geq \sigma_0$$ 排序。给定深度 $$z$$，光学深度不可能小于全程皆为材料 0 的取值 $$\sigma_0 z$$，也不可能大于全程皆为材料 1 的取值 $$\sigma_1 z$$，区间之外累积分布饱和，

$$
F_i(\tau; z) = \left\{ \begin{array}{ll} 0, & \tau < \sigma_0 z \\ 1, & \tau > \sigma_1 z \end{array} \right. ,
\tag{4.314}
$$

区间 $$\sigma_0 z < \tau < \sigma_1 z$$ 内则有非平庸的表达，

$$
F_0(\tau; z) = e^{-v} + 2 g(v, u) ,
\tag{4.315}
$$

$$
F_1(\tau; z) = 1 - e^{-u} - 2 g(u, v) ,
\tag{4.316}
$$

其中

$$
g(u, v) = e^{-u} \int_{0}^{(u v)^{1/2}} dy \, I_1(2 y) \, e^{-y^2/u} ,
\tag{4.317}
$$

$$I_1$$ 是修正贝塞尔函数（modified Bessel function），两个无量纲组合为

$$
u = \frac{\tau - \sigma_0 z}{\lambda_1 (\sigma_1 - \sigma_0)} ,
\tag{4.318}
$$

$$
v = \frac{\sigma_1 z - \tau}{\lambda_0 (\sigma_1 - \sigma_0)} ,
\tag{4.319}
$$

$$u$$ 度量 $$\tau$$ 超出下端 $$\sigma_0 z$$ 的量，按材料 1 的尺度 $$\lambda_1 (\sigma_1 - \sigma_0)$$ 归一，$$v$$ 度量 $$\tau$$ 距上端 $$\sigma_1 z$$ 的缺口，按材料 0 的尺度归一；函数 $$g$$ 由含修正贝塞尔函数的单积分构成，两个宗量在 Eqs. (4.315) 与 (4.316) 中对称互换。

把可分离形式 (4.310) 代回一般公式 (4.304)，二相齐次马尔可夫统计下的系综平均成为

$$
\langle I(z, E, \mu) \rangle = \sum_{i=0}^{1} p_i \int_{0}^{\infty} d\tau \, f_i(\tau; z) \int_{0}^{\infty} dT \, f_i(T - \tau, t - z) \, \psi(\tau, E, \mu; T) ,
\tag{4.320}
$$

$$p_i$$ 由 Eq. (4.311) 给出，$$f_i(\tau; z)$$ 由 Eqs. (4.313) 至 (4.319) 闭式已知。积分结构值得念一遍：外层积分对几何点 $$z$$ 处的光学深度分布平均，内层积分在给定该点光学深度为 $$\tau$$ 之后，对系统总光学厚度按剩余分布 $$f_i(T - \tau, t - z)$$ 平均，两层合起来正是联合分布 (4.310) 的逐因子积分。至此统计输入全部显式，剩下的工作是对具体问题把 $$\psi$$ 算出来再代入。

收尾前原书专门评述了方法的适用范围，这句值得原样转述。这套形式不限于形如 (4.293) 的线性输运方程：任何方程，线性或非线性，输运形式与否，只要光学深度变换能把问题的全部随机性收进光学深度变量 $$\tau$$ 与系统光学厚度 $$T$$，都可用同一框架处理。受限的从来不是统计本身，统计任意；受限的是随机性进入方程的方式。

本节前半到此：受限类已框定，逐实现解已形式化成 (4.304)，统计输入在二相齐次马尔可夫下已组装成 (4.320)。以下在同一统计设定里转入显式结果，先算一件纯统计的产品，光学深度指数函数 $$e^{\kappa \tau}$$ 的系综平均，看一个指数如何在物理空间分裂成两个，再回到输运方程，对若干简单问题把式 (4.320) 落到闭式。

第一件产品是纯统计的。原书在进入任何具体输运问题之前，先把光学深度空间里最常用的函数算清：纯指数 $$e^{\kappa \tau}$$ 的系综平均，$$\kappa$$ 为常数，正负皆可，问它在几何点 $$z$$ 处的期望值（expected value）。记此平均为 $$E(\kappa ; z)$$，

$$
E(\kappa ; z) = \int_{0}^{\infty} d\tau \, f(\tau ; z) \, e^{\kappa \tau} ,
\tag{4.321}
$$

分布 $$f(\tau ; z) = p_0 f_0(\tau ; z) + p_1 f_1(\tau ; z)$$ 就是 Eq. (4.312) 的无条件光学深度分布。这一步是本节后半的枢纽。式 (4.320) 的组装式里，对简单问题给定材料序列之后逐实现解是确定的，全部统计工作压在两层分布积分上；随后几类问题对实现平均时需要的统计输入，恰好都归结为这类指数的平均或其简单变形，原书因此把它列为先备结果，算清一次，逐题取用。原书同时指出这是第三章 Eq. (3.189) 的推广，彼处把 $$-\kappa$$ 限为 1，正是第三篇处理平均透射时用过的那个成员，此处整族 $$\kappa$$ 一次算尽。

直接积分要同分段表达式打交道，原书的第一步操作是分部积分，用意是把密度换成累积分布。Eq. (4.314) 的饱和性质表明 $$F_i$$ 在区间 $$\sigma_0 z \leq \tau \leq \sigma_1 z$$ 之外为常数，密度 $$f_i$$ 在区间外为零，积分限随即收进区间，分部后边界项只剩上端点，

$$
E(\kappa ; z) = e^{\kappa \sigma_1 z} - \kappa \int_{\sigma_0 z}^{\sigma_1 z} d\tau \, F(\tau ; z) \, e^{\kappa \tau} ,
\tag{4.322}
$$

其中 $$F(\tau ; z) = p_0 F_0(\tau ; z) + p_1 F_1(\tau ; z)$$，由 Eqs. (4.312) 至 (4.314) 积分而来，$$F_i$$ 的显式是 Eqs. (4.315) 与 (4.316)。上端点 $$\tau = \sigma_1 z$$ 处 $$F = 1$$，边界项恰是全程材料 1 的指数 $$e^{\kappa \sigma_1 z}$$，下端点处 $$F = 0$$，无贡献。

式 (4.322) 仍把 $$z$$ 与 $$\tau$$ 缠在分段结构里，第二步操作对几何深度取拉普拉斯变换（Laplace transform），把对 $$z$$ 的依赖换成代数。定义

$$
\tilde{E}(\kappa ; p) = \int_{0}^{\infty} d z \, E(\kappa ; z) \, e^{-p z} ,
\tag{4.323}
$$

$$p$$ 为变换变量，收敛只要求 $$p$$ 足够大，以下结果按解析延拓理解。第一项直接积分，第二项的积分区域是 $$(z, \tau)$$ 平面上直线 $$\tau = \sigma_0 z$$ 与 $$\tau = \sigma_1 z$$ 之间的斜带，

$$
\tilde{E}(\kappa ; p) = \frac{1}{p - \kappa \sigma_1} - \kappa \int_{0}^{\infty} d z \int_{\sigma_0 z}^{\sigma_1 z} d\tau \, F(\tau ; z) \, e^{- \left( p z - \kappa \tau \right)} ,
\tag{4.324}
$$

第三步操作把斜带拉直，换元仍用 Eqs. (4.318) 与 (4.319) 的两个无量纲组合，几何含义前文刚交代过，此处只取其代数身份。$$u \geq 0$$ 且 $$v \geq 0$$ 与斜带内的点一一对应，积分区域由此变成 $$u$$、$$v$$ 平面的第一象限。反解这两个组合得 $$z = \lambda_1 u + \lambda_0 v$$ 与 $$\tau = \lambda_1 \sigma_1 u + \lambda_0 \sigma_0 v$$，雅可比行列式给出 $$dz \, d\tau = \lambda_0 \lambda_1 \left( \sigma_1 - \sigma_0 \right) du \, dv$$，指数随之分离为 $$p z - \kappa \tau = \lambda_1 \left( p - \kappa \sigma_1 \right) u + \lambda_0 \left( p - \kappa \sigma_0 \right) v$$。代入 $$F$$ 的显式并归并，得

$$
\begin{aligned}
\tilde{E}(\kappa ; p) = {} & \frac{1}{p - \kappa \sigma_1} - \kappa \lambda_0 \lambda_1 \left( \sigma_1 - \sigma_0 \right) \int_{0}^{\infty} d u \int_{0}^{\infty} d v \, \left[ p_1 \left( 1 - e^{-u} \right) + p_0 e^{-v} - 2 p_1 g(u, v) \right. \\
& \left. + 2 p_0 g(v, u) \right] \exp \left\{ - \left[ \lambda_1 \left( p - \kappa \sigma_1 \right) u + \lambda_0 \left( p - \kappa \sigma_0 \right) v \right] \right\} .
\end{aligned}
\tag{4.325}
$$

方括号里的 $$g$$ 自带一个对 $$y$$ 的积分，见 Eq. (4.317)，式 (4.325) 名为二重、实为三重。收拢它不需要新计算，第三章第五节备有现成闭式，

$$
\int_{0}^{\infty} d u \int_{0}^{\infty} d v \, e^{-u} \, e^{- \left( a u + b v \right)} \int_{0}^{\left( u v \right)^{1/2}} d y \, I_1 (2 y) \, e^{- y^2 / u} = \frac{1}{2 b \left( 1 + a \right) \left[ \left( 1 + a \right) \left( 1 + b \right) - 1 \right]} ,
\tag{4.326}
$$

$$a$$、$$b$$ 为非负常数，积分内核与 Eq. (4.317) 的定义一致。这道闭式的编号需要一句交代。第三章的序列把它排在 Eq. (3.199)，其前的 $$K_1$$ 中间式占去 Eq. (3.198)，第三篇按第三章顺序推导，引作 Eq. (3.199)；第四章把它重新列出为本节的 Eq. (4.326)，原书 4.5 节引用闭式时写作 Eq. (3.198)，少计一位，所指相同。下文按 Eq. (4.326) 取用。

指认常数 $$a$$、$$b$$ 的办法是按变量归并指数。含 $$g(u, v)$$ 的两项中 $$g$$ 自带因子 $$e^{-u}$$，与外层指数合并后，模板的对应关系为 $$a = \lambda_1 \left( p - \kappa \sigma_1 \right)$$、$$b = \lambda_0 \left( p - \kappa \sigma_0 \right)$$；含 $$g(v, u)$$ 的两项中 $$u$$ 与 $$v$$ 互换角色，对应关系换作 $$a = \lambda_0 \left( p - \kappa \sigma_0 \right)$$、$$b = \lambda_1 \left( p - \kappa \sigma_1 \right)$$。非负要求与式 (4.324) 的收敛条件一致。方括号前两项不含 $$g$$，是初等指数积分。逐项收拢再合并，全部积分化成有理式，

$$
\tilde{E}(\kappa ; p) = \frac{p - \kappa \sigma'}{\left( p - \kappa \langle \sigma \rangle \right) \left( p - \kappa \sigma' \right) - \kappa^2 \nu^2} ,
\tag{4.327}
$$

四个缩写为

$$
\langle \sigma \rangle = p_0 \sigma_0 + p_1 \sigma_1 ,
\tag{4.328}
$$

$$
\nu^2 = p_0 p_1 \left( \sigma_1 - \sigma_0 \right)^2 ,
\tag{4.329}
$$

$$
\sigma' = p_1 \sigma_0 + p_0 \sigma_1 - \frac{1}{\kappa \lambda_c} ,
\tag{4.330}
$$

$$
\frac{1}{\lambda_c} = \frac{1}{\lambda_0} + \frac{1}{\lambda_1} .
\tag{4.331}
$$

四个量中 $$\langle \sigma \rangle$$ 与 $$\lambda_c$$ 从第二节起已在场，$$\lambda_c$$ 是关联长度。$$\nu^2$$ 是两相截面涨落的方差，与第二节的耦合参数 $$\nu$$ 同源，构造方式与散射侧的 $$\nu_s$$ 同型，都取份额乘积的平方根乘截面差。OCR 转录在此式把份额乘积误作两份额之差，判别上以乘积为准：把它代入式 (4.327) 的分母并对 $$p$$ 配方，得到的判别式恰是下文 Eq. (4.334) 的根式，份额之差的形式给不出这个根式，方差非负的物理含义同样指向乘积。$$\sigma'$$ 是缩写而非新的物理截面，截面型部分 $$p_1 \sigma_0 + p_0 \sigma_1$$ 正是第二节 $$\hat{\sigma}$$ 里的换权组合，另含随 $$\kappa$$ 变动的 $$1 / \left( \kappa \lambda_c \right)$$，$$\kappa$$ 变它随之变。

变换域的结果已经足够简单，反演只剩代数。分母是 $$p$$ 的二次式，分子是一次式，对 $$p$$ 配方得两根，

$$
2 \kappa_{\pm} = \left( \sigma_1 + \sigma_0 \right) \kappa - \frac{1}{\lambda_c} \pm \left[ \left( \sigma_1 - \sigma_0 \right)^2 \kappa^2 + \frac{2 \kappa \left( p_1 - p_0 \right) \left( \sigma_1 - \sigma_0 \right)}{\lambda_c} + \frac{1}{\lambda_c^2} \right]^{1/2} ,
\tag{4.334}
$$

两根之和读自一次项系数，根式即判别式。把式 (4.327) 按两根拆成部分分式（partial fraction expansion），拆式设为 $$\gamma / \left( p - \kappa_+ \right) + \left( 1 - \gamma \right) / \left( p - \kappa_- \right)$$，通分后与分子逐项匹配，一次项自动相合，常数项给出第一极点的权重，

$$
\gamma = \frac{\kappa_+ - \kappa \sigma'}{\kappa_+ - \kappa_-} ,
\tag{4.333}
$$

反演用到的一对变换是初等的，$$1 / \left( p - \kappa_{\pm} \right)$$ 的原函数是 $$e^{\kappa_{\pm} z}$$，于是到达本段目标的显式平均，

$$
E(\kappa ; z) = \gamma \, e^{\kappa_+ z} + \left( 1 - \gamma \right) e^{\kappa_- z} ,
\tag{4.332}
$$

结果可就地核对，$$z = 0$$ 处光学深度以概率 1 取零，式 (4.332) 给出 $$\gamma + \left( 1 - \gamma \right) = 1$$，与式 (4.333) 相容。

全段的主旨随之成形：光学深度空间里的单个指数，经系综平均后在物理空间分裂成两个指数，权重由两根分配。分裂的定量刻画尚未完成，两根的实数性与符号条件、上下界估计，相关长度趋于零与趋于无穷的两个极限，以及随后回到杆与平面几何的若干经典问题、把组装式 (4.320) 逐题落成闭式，都留待下文逐题落实。

分裂的定量刻画从根的性状开始。只要 $$\kappa$$ 为实数，参数落在物理范围 $$0 \leq p_i \leq 1$$、$$\sigma_i \geq 0$$、$$\lambda_c \geq 0$$ 之内，两根 $$\kappa_+$$ 与 $$\kappa_-$$ 恒为实数。道理就藏在判别式里：式 (4.334) 根号内的量对 $$p_1 - p_0$$ 是线性函数，最小值只能在区间端点取到，而代入 $$p_1 - p_0 = \pm 1$$ 后根号内分别化为 $$\left[ \kappa \left( \sigma_1 - \sigma_0 \right) \pm 1/\lambda_c \right]^2$$ 两个完全平方，非负成立，实根随之成立。符号方面，$$\kappa < 0$$ 时两根皆负；$$\kappa > 0$$ 时 $$\kappa_+$$ 恒正，$$\kappa_-$$ 的符号由参数决定，书中给出分界条件，

$$
\kappa_- > 0 , \qquad \sigma_0 \sigma_1 \kappa \lambda_c > \langle \sigma \rangle ,
\tag{4.335}
$$

$$
\kappa_- < 0 , \qquad \sigma_0 \sigma_1 \kappa \lambda_c < \langle \sigma \rangle .
\tag{4.336}
$$

编号需要一句交代。原书 OCR 从式 (4.335) 起公式标号丢失，本段按书内公式序列连续补齐，锚点是原书后文各处明言引用的式号，如式 (4.348)、(4.349)、(4.365) 至 (4.367)、(4.416)、(4.417)、(4.429)、(4.434)、(4.456)、(4.463)、(4.472)、(4.502)，链条闭合无歧义。式 (4.335)、(4.336) 的左边是不带平均的指数速率与两相截面乘积、关联长度的三重积，右边是平均截面，两者孰大决定第二支指数的走向。$$\kappa > 0$$ 的情形出现在后文的 Milne 问题里，那里的指数在光学深度空间增长；此时平均后的第二支在物理空间是增长还是衰减，取决于乘积 $$\sigma_0 \sigma_1 \kappa \lambda_c$$ 与 $$\langle \sigma \rangle$$ 的相对大小。

两根的上下界来自同一个判别式的放缩。注意 $$-1 \leq p_1 - p_0 \leq 1$$，把根号内的 $$p_1 - p_0$$ 换成两个端点值，根号内变成完全平方，原式便夹在两个可解的极端之间。取 $$\kappa > 0$$ 与排序 $$\sigma_1 \geq \sigma_0$$，书中得到四组不等式，

$$
\sigma_0 \kappa - \frac{1}{\lambda_c} < \kappa_- < \sigma_1 \kappa - \frac{1}{\lambda_c} , \qquad \left( \sigma_1 - \sigma_0 \right) \kappa \lambda_c < 1 ,
\tag{4.337}
$$

$$
\sigma_0 \kappa - \frac{1}{\lambda_c} < \kappa_- < \sigma_0 \kappa , \qquad \left( \sigma_1 - \sigma_0 \right) \kappa \lambda_c > 1 ,
\tag{4.338}
$$

$$
\sigma_0 \kappa < \kappa_+ < \sigma_1 \kappa , \qquad \left( \sigma_1 - \sigma_0 \right) \kappa \lambda_c < 1 ,
\tag{4.339}
$$

$$
\sigma_1 \kappa - \frac{1}{\lambda_c} < \kappa_+ < \sigma_1 \kappa , \qquad \left( \sigma_1 - \sigma_0 \right) \kappa \lambda_c > 1 .
\tag{4.340}
$$

每组不等式后面的条件是分段开关，无量纲组合 $$\left( \sigma_1 - \sigma_0 \right) \kappa \lambda_c$$ 度量两相截面差在关联长度上的积累与 1 的相对大小。$$\kappa < 0$$ 时四组对偶不等式继续占式 (4.341) 至式 (4.344)，不等号随 $$\kappa$$ 翻转，不再逐一抄录。这批估计把两根锁在物理上合理的区间里，$$\kappa_+$$ 恒被夹在两相速率 $$\sigma_0 \kappa$$ 与 $$\sigma_1 \kappa$$ 附近，不会跑到最快的相之外。

书中的定性总结把分裂讲透。光学深度空间里单个衰减的指数，平均后在物理空间分裂成两个衰减的指数；单个增长的指数同样分裂成两支，其中一支恒增长，另一支的增衰由 $$\sigma_0 \sigma_1 \kappa \lambda_c - \langle \sigma \rangle$$ 的符号裁决，正是式 (4.335)、(4.336) 的内容。两个极端极限可以就地核对。相关长度趋于零，对应两相弦长远小于一切感兴趣尺度，得

$$
\gamma = 1 , \qquad \kappa_+ = \kappa \langle \sigma \rangle , \qquad \kappa_- \to - \infty ,
\tag{4.345}
$$

从而式 (4.332) 退化成

$$
E(\kappa ; z) \longrightarrow e^{\kappa \langle \sigma \rangle z} .
\tag{4.346}
$$

三项各有含义：全部配重压到一支上，该支速率取平均截面，另一支被推到负无穷，对任何正的 $$z$$ 贡献为零。这正是第二、三节反复照面的原子混合极限 (atomic mix limit)，介质的统计细节全部吸进平均截面 $$\langle \sigma \rangle$$，光学深度按 $$\tau = \langle \sigma \rangle z$$ 计算，与前文从模型和渐近分析两侧得到的结论互证。对偶的相关长度趋于无穷，对应两相弦长都极大，区间 $$0 \leq z < \infty$$ 整段只含一种材料的概率趋于 1，于是

$$
E(\kappa ; z) \longrightarrow p_0 e^{\kappa \sigma_0 z} + p_1 e^{\kappa \sigma_1 z} ,
\tag{4.347}
$$

即对两种均匀介质按份额做权重平均，$$\kappa$$ 正负皆然。一头是充分混合，一头是完全分离，式 (4.332) 的双指数结构把两者都收容在内。

书中还从式 (4.333)、(4.334) 提炼出一个恒等式备用。定义两根的配重平均

$$
Q = \gamma \kappa_+ + \left( 1 - \gamma \right) \kappa_- ,
\tag{4.348}
$$

代入配重与两根的显式，少量代数后给出极简结果

$$
Q = \kappa \langle \sigma \rangle .
\tag{4.349}
$$

光学深度空间的指数速率与平均截面之积，在分裂之后仍以配重平均的方式保留下来。这个量在后文计算 Milne 问题的线性外推距离时恰好顶用。

接下来把组装式 (4.320) 逐题落成闭式，先看杆几何 (rod geometry)。所谓杆问题，指粒子只能沿 $$z$$ 轴正向或反向运动的输运，方向余弦只取 $$\pm 1$$。第一道题是无源的纯散射杆，散射各向同性，$$z = 0$$ 处单位强度入射，$$z = t$$ 处无入射，方程与边界条件为式 (4.350) 至 (4.352)，转入光学深度后为式 (4.354) 至 (4.356)。非随机问题的透射率 (transmission) $$\Delta(t)$$，即穿透强度占入射强度的份额，结果为 $$\Delta(t) = 2/(2+T)$$，式 (4.357)，$$T$$ 是杆的光学厚度。系综平均按光学厚度的分布加权，式 (4.358)，核心又是指数平均：把式 (4.359) 定义的 $$E(-\epsilon;t)$$ 用式 (4.332) 取 $$\kappa = -\epsilon$$、$$z = t$$ 写出，代入式 (4.360) 的积分关系，作换元 $$y = e^{-2\epsilon}$$，式 (4.361) 至式 (4.363)，得到便于数值积分的一维闭式

$$
\left\langle \Delta (t) \right\rangle = \int_0^1 dy \left[ \gamma \, y^{r_- t/2} + \left( 1 - \gamma \right) y^{r_+ t/2} \right] ,
\tag{4.364}
$$

其中 $$r_- = -\kappa_+/\epsilon$$、$$r_+ = -\kappa_-/\epsilon$$ 为式 (4.361)，因 $$\kappa < 0$$ 时两根皆负，$$r_\pm$$ 恒正，$$\gamma$$ 在此处取 $$\kappa = -\epsilon$$ 的值。OCR 转录在此式把配重误作 $$\alpha$$、把两个幂误排成指数函数，按物理修正如上。Pomraning (1988a) 按式 (4.364) 做的数值结果，与 Vanderhaegen 和 Deutsch (1989) 用不变嵌入法 (invariant imbedding) 得到的结果完全一致，这是本节精确解的第一处外部对照。

两端极限可以解析求出。$$t$$ 很小时

$$
\left\langle \Delta (t) \right\rangle = \frac{2}{2 + \langle \sigma \rangle t} + O \left( t^2 \right) ,
\tag{4.365}
$$

$$t$$ 很大时

$$
\left\langle \Delta (t) \right\rangle = \frac{2}{2 + \langle \sigma \rangle t} + O \left( t^{-2} \right) ,
\tag{4.366}
$$

两头都回到原子混合。Vanderhaegen 和 Deutsch 据此为这道题定义有效截面 (effective cross section) $$\sigma_{eff}$$，

$$
\left\langle \Delta (t) \right\rangle = \frac{2}{2 + \sigma_{eff} t} ,
\tag{4.367}
$$

Schwarz 不等式给出 $$\langle \Delta \rangle \langle \Delta^{-1} \rangle \geq 1$$，式 (4.368)，配合式 (4.369) 的反演立得

$$
\sigma_{eff} \leq \langle \sigma \rangle .
\tag{4.370}
$$

结合式 (4.365)、(4.366)，$$\sigma_{eff}$$ 在 $$t = 0$$ 与 $$t = \infty$$ 两端都等于 $$\langle \sigma \rangle$$，中间必有下凹。数值结果确认它在某个中间厚度取显著极小，文献称之为透射窗 (transmission window)，可能对某些物理应用有意义。

这道题还给第二节的主方程模型提供了一次当堂检验。模型在此化为四个耦合的常微分方程，式 (4.371)、(4.372)，其中的组合截面取 $$\hat{\sigma} = p_0 \sigma_1 + p_1 \sigma_0 + 1/\lambda_c$$，式 (4.373)。解出的模型透射为式 (4.374)，代入式 (4.367) 的定义给出两个极限：$$t \to 0$$ 时模型给出 $$\sigma_{eff} \to \langle \sigma \rangle$$，式 (4.377)，与精确分析一致；$$t \to \infty$$ 时模型给出

$$
\sigma_{eff} \longrightarrow \langle \sigma \rangle - \frac{\nu^2}{\hat{\sigma}} ,
\tag{4.378}
$$

其中 $$\nu^2$$ 即式 (4.329) 的截面方差，这一支与精确结果式 (4.366) 矛盾。书中据此点明：主方程模型终究是模型，含散射时并不精确。

接着用同一套工具处理四个经典的半空间与无穷介质问题，仍从杆几何开始。区间取 $$-s \leq z \leq t$$，边界数据为非随机的 $$\Gamma_\pm$$，式 (4.381)、(4.382)。输运方程取单能、定常、各向同性散射加各向同性内源的形式，式 (4.379)、(4.380)，源项写作 $$\sigma (1-\omega) B$$，$$B$$ 是 Planck 函数，$$\omega = \sigma_s/\sigma$$ 是单次散射反照率 (single-scatter albedo)，即每次碰撞产生的次级粒子平均数，对两种材料取同一非随机值，$$B$$ 同样非随机。光学深度空间里的通解是常数 $$B$$ 加上两个指数，式 (4.389)、(4.390)，指数速率 $$\kappa = (1-\omega)^{1/2}$$ 为式 (4.391)。设边界常数 $$a$$、$$b$$ 非随机，对每个指数套用式 (4.332)，得到系综平均解，式 (4.392)、(4.393)：$$\kappa = (1-\omega)^{1/2}$$ 的一对根与配重记作 $$R_\pm$$ 与 $$\alpha$$，$$\kappa = -(1-\omega)^{1/2}$$ 的一对记作 $$r_\pm$$ 与 $$\beta$$，均由式 (4.333)、(4.334) 按上述对应读出；$$R_+$$、$$r_\pm$$ 恒非负，$$R_-$$ 可正可负，$$\lambda_c$$ 大时为正、小时为负，又见式 (4.335)、(4.336) 的分界。

可解范围有一处结构性限制，值得讲清楚。边界数据虽然非随机，边界条件施加点的光学深度却一般随介质而变，只有 $$S$$、$$T$$ 取 0 或无穷，也就是几何点 $$z = 0$$ 与 $$z = \pm\infty$$ 这些光学深度确定的位置，常数 $$a$$、$$b$$ 才是非随机的。因此这套闭式严格成立的范围是半空间与无穷介质问题，书中在其上逐题讨论四类经典问题：反照率 (albedo) 问题、发射率 (emissivity) 问题、格林函数 (Green's function) 问题与 Milne 问题。

反照率问题的提法是：半空间、无内源，$$z = 0$$ 处入射强度 $$\Gamma_+$$，无穷远处解有界。系综平均解为式 (4.394)、(4.395)。反照率 $$\chi$$ 定义为出射强度与入射强度之比，$$\chi = \langle I^-(0) \rangle / \Gamma_+$$ 为式 (4.396)，结果是

$$
\chi = \frac{1 - \kappa}{1 + \kappa} ,
\tag{4.397}
$$

与统计参数 $$\sigma_i$$、$$p_i$$、$$\lambda_c$$ 全都无关。内部解随统计细节而变，表面量却不动。发射率问题同样定义在半空间，有内源而无入射，无穷远处有界迫使增长支消失。发射率 $$\epsilon$$ 定义为出射强度与黑体强度 $$B$$ 之比，$$\epsilon = \langle I^-(0) \rangle / B$$ 为式 (4.400)，纯吸收时出射恰为 $$B$$，对应黑体，结果为

$$
\epsilon = \frac{2\kappa}{1 + \kappa} ,
\tag{4.401}
$$

同样不含统计参数，且两者满足

$$
\epsilon = 1 - \chi ,
\tag{4.402}
$$

这正是辐射换热的基尔霍夫定律 (Kirchhoff's law)。书中把原因追到表面量的线性与表面位置的非随机性：$$z = 0$$ 处光学深度以概率 1 为零，随机介质在这点是确定的。格林函数问题把介质换成无穷介质，源取 $$\tau = 0$$ 处的狄拉克函数为式 (4.403)，跳变条件与对称性给出式 (4.404) 至 (4.407)，解为两个指数组合，式 (4.408) 至 (4.410)，$$z = 0$$ 处的解非随机，其余位置依赖统计。

Milne 问题是半空间无源问题，入射为零，允许解在无穷远增长，改在 $$z = 0$$ 处归一，负向强度 $$I^-(0)$$ 取 1，式 (4.411)。解是增长指数与衰减指数的组合，式 (4.412)、(4.413)。粒子数密度定义为两支强度之和 $$\langle \phi(z) \rangle = \langle I^+(z) \rangle + \langle I^-(z) \rangle$$，式 (4.415)，线性外推距离 (linear extrapolation distance) $$d$$ 按惯例定义为

$$
d = \frac{\left\langle \phi (0) \right\rangle}{\left\langle \phi' (0) \right\rangle} ,
\tag{4.414}
$$

分子是边界上的密度，分母是密度沿 $$z$$ 的导数在同一点的值。代入式 (4.412)、(4.413) 算出式 (4.416)，再用恒等式 (4.348)、(4.349)，两根的配重组合折回 $$\kappa \langle \sigma \rangle$$，结果干净得反常：

$$
d = \frac{1}{\langle \sigma \rangle} .
\tag{4.417}
$$

统计信息只通过平均截面进入，与 $$\omega$$ 无关，它是确定介质结果 $$d = 1/\sigma$$ 的直接推广。书在此处特意指出 Milne 问题在随机情境下定义非唯一：此处取的定义在 $$z = 0$$ 处归一，负向强度在该点非随机、在无穷远随机；另一种定义先解有限杆、让长度趋于无穷再在平均后归一，非随机性恰好互换。确定介质中两种定义同解，随机介质中给出定性不同的结果。第二种定义的解由 Pomraning (1989) 给出，下文照录。

平面几何 (planar geometry) 的四题照杆法重演，书中从略细节。方程是含角度余弦的输运方程，式 (4.418) 至 (4.420)，转入光学深度后按 Case 本征函数展开，式 (4.425)，含离散谱两项与连续谱积分，离散本征函数与色散关系 $$\nu_0 \omega \tanh^{-1}(1/\nu_0) = 1$$ 为式 (4.426) 至 (4.428)。系综平均的关键动作与杆情形相同，每个指数经式 (4.332) 一分为二，得式 (4.429)，连续谱项另需一组配对 $$\delta$$、$$N_\pm$$。反照率与发射率按角度积分定义为式 (4.430)、(4.431)，结论照旧：两者与统计无关，入射各向同性时基尔霍夫定律式 (4.402) 原样成立。第一种定义的 Milne 问题取渐近密度归一，外推距离为

$$
d = \frac{m}{\langle \sigma \rangle} ,
\tag{4.434}
$$

其中 $$m$$ 是确定介质平面 Milne 问题的线性外推距离，以粒子平均自由程计，从 $$\omega = 0$$ 纯吸收的 $$m = 1$$ 单调降到 $$\omega = 1$$ 纯散射的 $$m = 0.710446$$。统计又只以 $$\langle \sigma \rangle$$ 一参入场。

第二种 Milne 定义的计算从有限杆出发，杆光学厚度趋于无穷时入射强度 $$\Gamma$$ 同步放大，平均之后在 $$z = 0$$ 处把密度归一为 1。杆的解容易写出，式 (4.444) 至 (4.447)，取厚度无穷的极限得式 (4.448)。此处的难点与透射题不同：光学深度 $$\tau$$ 与光学厚度 $$T$$ 都是随机变量，平均要用联合概率密度 $$P(\tau, T; z, t)$$，即本节前半已经建立的式 (4.310)，双重积分按式 (4.451) 展开，换元后逐项落到指数平均上，式 (4.453)，衰减支只留较慢的一根 $$S = S_+$$，式 (4.456)。选好归一用的入射强度，式 (4.458)，最终结果为

$$
\left\langle \phi (z) \right\rangle = \frac{1 + \kappa}{2\kappa} e^{Sz} - \frac{1 - \kappa}{2\kappa} \left[ \Delta \, e^{-(s_+ - S)z} + \left( 1 - \Delta \right) e^{-(s_- - S)z} \right] ,
\tag{4.463}
$$

其中 $$\kappa = (1-\omega)^{1/2}$$；$$S$$ 由两根 $$S_\pm$$ 中的慢支充当，式 (4.456)；两支衰减指数的净衰减率是 $$s_+ - S$$ 与 $$s_- - S$$，$$s_\pm$$ 由式 (4.464) 给出；配重 $$\Delta$$ 由式 (4.465) 与两个系数 $$\xi_0$$、$$\xi_1$$ 组装，式 (4.466)、(4.467)。据式 (4.334) 下方的同一套讨论，$$S$$、$$s_\pm$$ 非负，稍加不等式运算还可证 $$s_\pm - S$$ 亦非负，于是整个解恰是一个增长指数带两个衰减指数。这与第一种定义的四指数结构形成对照，那边除一增长一衰减外，还有一支随 $$\lambda_c$$ 变号。两种统计 Milne 问题定义由此给出定性不同的解。

外推距离照式 (4.468) 的定义计算得式 (4.469)，配合恒等式 (4.470)，结果写成

$$
d = \frac{1}{\sigma_{eff}} ,
\tag{4.471}
$$

记法的动机是确定杆的对应结果为 $$d = 1/\sigma$$。有效截面的显式为

$$
\sigma_{eff} = S + \left( 1 - \kappa \right) \frac{\left[ \left( 1/\lambda_c \right) - S \right] \langle \sigma \rangle + \kappa \sigma_0 \sigma_1}{\left( 1/\lambda_c \right) - S + \kappa \left( p_1 \sigma_0 + p_0 \sigma_1 \right)} ,
\tag{4.472}
$$

外推距离这一回强依赖且复杂依赖全部统计参数，与第一种定义的式 (4.417) 恰成两极。三个极限可以读出：

$$
\sigma_{eff} \longrightarrow \langle \sigma \rangle , \qquad \lambda_c \to 0 ,
\tag{4.473}
$$

$$
\sigma_{eff} \longrightarrow \sigma_0 , \qquad \lambda_c \to \infty ,
\tag{4.474}
$$

$$
\sigma_{eff} \longrightarrow \langle \sigma \rangle , \qquad \omega \to 1 .
\tag{4.475}
$$

解读逐条给出。极限一又是原子混合，统计介质的一切输运行为在关联长度消失时都归于此。极限二中无穷长区间整段只含一种材料，$$\sigma_1 \geq \sigma_0$$ 时材料 1 里的输运衰减更快，有限 $$z$$ 处只剩材料 0 的辐射，故趋向下限截面。极限三稍费思量，纯散射介质里粒子要经无穷多次碰撞才能出射，等效于对半空间做了一次完备采样，而完备采样恰与原子混合描述等价，有限长纯散射杆的透射随长度趋于原子混合是同一现象。非极限情形的数值评估表明

$$
\sigma_{eff} \leq \langle \sigma \rangle ,
\tag{4.476}
$$

在所有算例中成立，于是按平均截面算外推距离会把 $$d$$ 低估，有时严重，因为 $$\sigma_{eff}$$ 可以比 $$\langle \sigma \rangle$$ 小得多。

平面几何的第二种 Milne 定义平行重演。Case 展开系数在厚度无穷时已有非随机显式，式 (4.490) 至 (4.492)，出自 McCormick 和 Mendelson (1964)，经联合密度平均后渐近密度为式 (4.498)，归一系数 $$\eta = e^{-2z_0/\nu_0}$$ 为式 (4.499)，$$z_0$$ 是确定介质问题的外推端点。外推距离的记法改为 $$d = m/\sigma_{eff}$$，式 (4.500)、(4.501)，有效截面为式 (4.502)，结构同杆式 (4.472)，把 $$\kappa$$ 换成 $$1/\nu_0$$，并经关系式 $$m = \nu_0 \tanh(z_0/\nu_0)$$，式 (4.493)，与经典外推距离换权。三个极限与杆情形相同，仍是式 (4.473) 至 (4.475)。数值趋势也一致，但平面值一致地小于杆值，书中给出的解释是平面问题约等于一个相关长度偏大的杆问题，而由式 (4.473)、(4.474) 可见 $$\lambda_c$$ 越大 $$\sigma_{eff}$$ 越小，注意 $$\sigma_0 < \langle \sigma \rangle$$。

至此第五节收束，本章的四条路线也在此会合。第二节的主方程模型给出可推广的近似框架，第三节的渐近极限钉住两个极端的一致行为，第四节的重整化方程在方程层面改进近似，本节的受限精确处理则在 $$\omega$$ 与 $$B$$ 非随机加上马尔可夫统计的限制下，把系综平均逐题解到闭式，是原书在本章给出的唯一一组解析精确解。它的价值不止于解本身：反照率、发射率与第一种 Milne 定义的外推距离给各种近似提供了不会跑偏的靶点，透射题与第二种 Milne 定义则当场暴露主方程模型在散射情形的失效与随机 Milne 问题定义的非唯一。原书写到式 (4.502) 的平面讨论即止，随后便是本章引文，马尔可夫混合的分析至此完整，更一般的非马尔可夫统计留给下一章。

## 六、两个手算算例

前五节把四条路线各自铺开，定量的成色要靠数字检验。本节做两个手算算例，计算式全部落纸，读者拿计算器即可逐步复核。两例有意都取纯吸收、无源、杆几何下的平板问题，这是全章唯一能闭式手算的场合。例一对照 LP 模型与原子混合方程，检验第三节所证原子混合渐近区间的定量边界，看 4.3 节的 $$O(\epsilon)$$ 论断在数字上如何表现；例二用第五节受限精确处理的指数平均闭式计算平均透射，再取相关长度趋于零，核对它回到原子混合值。两例的参数组合均为教学化构造，书内并无此二题。

**例一：原子混合极限的数值窗口**

构造如下。两相截面取 $$\sigma_0 = 0.5$$ 与 $$\sigma_1 = 2.0$$，份额取 $$p_0 = p_1 = 0.5$$，平均截面 $$\langle \sigma \rangle = 1.25$$，平板厚度取 $$t = 1$$，平均光学厚度 $$\langle \sigma \rangle t = 1.25$$ 在三组对比中固定不变。单位强度从 $$z = 0$$ 入射，边界条件按相内条件平均量写为 $$\psi_0 (0) = \psi_1 (0) = 1$$，于是 $$\langle \psi \rangle (0) = 1$$，涨落变量 $$\chi (0) = \left( p_0 p_1 \right)^{1/2} \left( \psi_0 - \psi_1 \right) = 0$$。待求量是出射端的系综平均强度 $$\langle \psi \rangle (1)$$，即平均透射率。

LP 方程组取第二节的 Eq. (4.105)，纯吸收、定常、杆几何下散射与源全部消失，方程组化成两个标量方程，

$$
\frac{d \langle \psi \rangle}{d z} = - \langle \sigma \rangle \langle \psi \rangle - \nu \chi , \qquad \frac{d \chi}{d z} = - \nu \langle \psi \rangle - \hat{\sigma} \chi ,
\tag{6.1}
$$

其中 $$\nu = \left( p_0 p_1 \right)^{1/2} \left( \sigma_0 - \sigma_1 \right) = -0.75$$，$$\hat{\sigma} = p_1 \sigma_0 + p_0 \sigma_1 + 1/\lambda_c = 1.25 + 1/\lambda_c$$。设两个变量按 $$e^{-\mu z}$$ 变化，得特征方程

$$
\mu^2 - \left( \langle \sigma \rangle + \hat{\sigma} \right) \mu + \left( \langle \sigma \rangle \hat{\sigma} - \nu^2 \right) = 0 ,
\tag{6.2}
$$

两根为 $$\mu_{\pm} = \left[ \langle \sigma \rangle + \hat{\sigma} \mp \left( \left( \langle \sigma \rangle - \hat{\sigma} \right)^2 + 4 \nu^2 \right)^{1/2} \right]/2$$。对称份额使交叉项消失，判别式化为 $$1/\lambda_c^2 + \left( \sigma_1 - \sigma_0 \right)^2$$，一次项系数化为 $$\left( \sigma_0 + \sigma_1 \right) + 1/\lambda_c$$，与式 (4.334) 在 $$\kappa = -1$$ 的两根逐项相同，$$\mu_{\pm} = -\kappa_{\pm}$$。第二节关于纯吸收精确性的论断在此当场兑现，解就是第五节的指数平均闭式，

$$
\langle \psi \rangle (z) = \gamma \, e^{\kappa_+ z} + \left( 1 - \gamma \right) e^{\kappa_- z} ,
\tag{6.3}
$$

配重 $$\gamma$$ 按 Eq. (4.333)，其中 $$\sigma' = p_1 \sigma_0 + p_0 \sigma_1 - 1/\left( \kappa \lambda_c \right)$$，在 $$\kappa = -1$$ 时恰等于 $$\hat{\sigma}$$，于是 $$\gamma = \left( \kappa_+ + 5/4 + 1/\lambda_c \right) / \left( \kappa_+ - \kappa_- \right)$$。原子混合一侧按第一篇的 Eq. (2.14)，单群定常纯吸收下为 $$d \langle \psi \rangle / dz = - \langle \sigma \rangle \langle \psi \rangle$$，本例给出

$$
\langle \psi \rangle_{am} (1) = e^{-1.25} = 0.286505 .
\tag{6.4}
$$

三组关联长度按小参数 $$\epsilon$$ 安排，$$\epsilon$$ 度量关联长度与两相中最短平均自由程 $$1/\sigma_1 = 0.5$$ 之比，即 $$\epsilon = \lambda_c \sigma_1$$。舒适档取 $$\lambda_c = 0.02$$，$$\lambda_c \sigma_0 = 0.01$$、$$\lambda_c \sigma_1 = 0.04$$，远小于 1；边缘档取 $$\lambda_c = 0.2$$，$$\lambda_c \sigma_0 = 0.1$$、$$\lambda_c \sigma_1 = 0.4$$，已接近 1；违背档取 $$\lambda_c = 2.0$$，$$\lambda_c \sigma_0 = 1.0$$、$$\lambda_c \sigma_1 = 4$$，小参数条件两相俱破。三档共用同一副计算骨架，由式 (4.334) 落到本例参数即得

$$
\kappa_{\pm} = \frac{1}{2} \left[ -\frac{5}{2} - \frac{1}{\lambda_c} \pm \left( \frac{9}{4} + \frac{1}{\lambda_c^2} \right)^{1/2} \right] , \qquad \gamma = \frac{\kappa_{+} + \frac{5}{4} + \frac{1}{\lambda_c}}{\left( \frac{9}{4} + \frac{1}{\lambda_c^2} \right)^{1/2}} .
\tag{6.5}
$$

舒适档从头算起。$$1/\lambda_c = 50$$，式 (6.5) 的根式为 $$\sqrt{2502.25} = 50.022495$$，于是 $$2\kappa_{\pm} = -52.5 \pm 50.022495$$，$$\kappa_+ = -1.238753$$、$$\kappa_- = -51.261247$$；配重 $$\gamma = 50.011247 / 50.022495 = 0.999775$$。指数借 $$e^{-1.25}$$ 折算，$$e^{-1.238753} = e^{-1.25} \times e^{0.011247} = 0.286505 \times 1.011311 = 0.289745$$，第二支 $$e^{-51.261247}$$ 在 $$10^{-23}$$ 量级，贡献为零。式 (6.3) 在 $$z = 1$$ 给出 $$\langle \psi \rangle (1) = 0.999775 \times 0.289745 = 0.289680$$，高出原子混合值 0.003175，相对误差 1.11%。

边缘档同法。$$1/\lambda_c = 5$$，根式 $$\sqrt{27.25} = 5.220153$$，$$2\kappa_{\pm} = -7.5 \pm 5.220153$$，$$\kappa_+ = -1.139923$$、$$\kappa_- = -6.360077$$，$$\gamma = 5.110077 / 5.220153 = 0.978913$$。$$e^{-1.139923} = 0.286505 \times e^{0.110077} = 0.286505 \times 1.116364 = 0.319844$$，$$e^{-6.360077} = 0.001729$$。式 (6.3) 给出 $$\langle \psi \rangle (1) = 0.978913 \times 0.319844 + 0.021087 \times 0.001729 = 0.313099 + 0.000036 = 0.313135$$，相对误差 9.30%。

违背档同法。$$1/\lambda_c = 0.5$$，根式 $$\sqrt{2.5} = 1.581139$$，$$2\kappa_{\pm} = -3 \pm 1.581139$$，$$\kappa_+ = -0.709431$$、$$\kappa_- = -2.290569$$，$$\gamma = 1.040569 / 1.581139 = 0.658114$$。$$e^{-0.709431} = 0.491924$$，$$e^{-2.290569} = 0.101208$$。式 (6.3) 给出 $$\langle \psi \rangle (1) = 0.658114 \times 0.491924 + 0.341886 \times 0.101208 = 0.323742 + 0.034602 = 0.358344$$，相对误差 25.07%。

三个数字并列，4.3 节的论断有了数值形象。误差沿 $$\lambda_c$$ 近似线性增长，$$\lambda_c$$ 扩大十倍，误差从 1.11% 走到 9.30%，约 8.4 倍；误差与 $$\epsilon$$ 之比在舒适档为 0.28，边缘档为 0.23，一阶系数稳定在四分之一附近，$$O(\epsilon)$$ 律在两档都清晰成立，舒适档的误差与 $$\epsilon$$ 同阶且更小。违背档的比值掉到 0.06，误差失控，不再由 $$\epsilon$$ 支配而趋向饱和：按式 (4.347)，$$\lambda_c \to \infty$$ 时 $$\langle \psi \rangle (1) = p_0 e^{-0.5} + p_1 e^{-2} = 0.303265 + 0.067668 = 0.370933$$，相对误差 29.47%，违背档的 25.07% 已贴近这个饱和值，渐近定理的前提既已撤去，数字自然失去分寸。方向上三档一致，原子混合一律低估透射，这层偏向出自凸性，$$e^{-\tau}$$ 是光学深度 $$\tau$$ 的凸函数，按平均光学深度走指数得到的是凸不等式的下界一端，统计涨落让部分视线穿过弱吸收相，平均透射必然高于原子混合值。本例的参数与档位为教学化构造，书内的对应内容是 4.3 节的渐近定理与第二节的 Adams、Larsen 与 Pomraning 基准检验，一个给理论保证，一个给误差量级，本例在两者之间补上可复核的数字。

**例二：受限精确处理的平均透射**

构造仍是纯吸收、无源的平板，杆几何，参数取 $$\sigma_0 = 1.0$$、$$\sigma_1 = 3.0$$、$$p_0 = p_1 = 0.5$$、$$\lambda_c = 0.1$$、$$t = 1$$，平均截面 $$\langle \sigma \rangle = 2$$。每条实现的透射为 $$\Delta = e^{-T}$$，$$T$$ 是该实现下平板的光学厚度，平均透射即第五节指数平均闭式在 $$\kappa = -1$$、$$z = t$$ 的取值，式 (4.364) 的纯散射杆透射正是对这个闭式再按光学厚度的分布积分一次，此处无散射，积分不需要。参数为教学化构造，声明同例一。

计算照式 (4.334) 与式 (4.333)。$$1/\lambda_c = 10$$，判别式为 $$\left( \sigma_1 - \sigma_0 \right)^2 \kappa^2 + 1/\lambda_c^2 = 4 + 100 = 104$$，根式 $$\sqrt{104} = 10.198039$$，$$2\kappa_{\pm} = -14 \pm 10.198039$$，两根为 $$\kappa_+ = -1.900980$$ 与 $$\kappa_- = -12.099020$$。$$\sigma' = p_1 \sigma_0 + p_0 \sigma_1 - 1/\left( \kappa \lambda_c \right) = 2 + 10 = 12$$，配重 $$\gamma = 10.099020 / 10.198039 = 0.990290$$，$$1 - \gamma = 0.009710$$。慢支指数借 $$e^{-2}$$ 折算，$$e^{-1.900980} = e^{-2} \times e^{0.099020} = 0.135335 \times 1.104088 = 0.149422$$，快支 $$e^{-12.099020} = 5.565 \times 10^{-6}$$。平均透射为

$$
\left\langle \Delta \right\rangle = 0.990290 \times 0.149422 + 0.009710 \times 5.565 \times 10^{-6} = 0.147971 + 5.4 \times 10^{-8} = 0.147971 ,
\tag{6.6}
$$

恒等式就地核对，$$\gamma \kappa_+ + \left( 1 - \gamma \right) \kappa_- = -1.882522 - 0.117478 = -2.000000$$，与式 (4.349) 的 $$\kappa \langle \sigma \rangle = -2$$ 相合。

极限核对按式 (4.345) 与式 (4.346)，$$\lambda_c \to 0$$ 时 $$\gamma \to 1$$、$$\kappa_+ \to \kappa \langle \sigma \rangle = -2$$、$$\kappa_- \to -\infty$$，平均透射收拢为原子混合值

$$
\left\langle \Delta \right\rangle \longrightarrow e^{-\langle \sigma \rangle t} = e^{-2} = 0.135335 .
\tag{6.7}
$$

两个数并列，$$0.147971$$ 对 $$0.135335$$，差 9.34%。$$\lambda_c = 0.1$$ 时 $$\lambda_c \sigma_1 = 0.3$$，处在渐近区间的边缘上，偏离仍然温和，方向与例一的凸性论证一致。把 $$\lambda_c$$ 压到 $$0.02$$，同一闭式给出 $$0.138013$$，与极限值只差 1.98%，渐近一致由数字当场兑现。

## 七、本篇收束与下一篇预告

本章四条路线的分工至此清楚。LP 一般近似模型是随手可用的工具，任何截面、份额与关联长度都给得出解，纯吸收马尔可夫混合下精确，散射问题保有约百分之十量级的误差，倾向是低估反射、高估透射。渐近极限是原子混合精确性的证明，关联长度远小于两相中最短自由程时，平均强度按平均截面满足标准输运方程，误差一阶小量；小份额强吸收相与近各向同性两个方向的标度另给出一族重整化有效量与扩散近似。重整化方程把折减升格为系统方法，按特定方式标度混合描述，厚薄分层的体制下统计效应折进有效系数，得到整族精度与复杂度一同折减的方程，Eq. (4.126) 是其中最简单的成员。受限精确处理在明确的限制集内把系综平均做到精确，光学深度变换把随机性收进光学深度与光学厚度的分布，单个指数经平均分裂成带配重的两支，反照率、发射率、两种 Milne 定义的外推距离与杆透射全部落到闭式，是本章唯一的解析精确解组。四条路线不是并列的备选项，而是同一问题在不同精度与代价之间的四种取舍，原子混合极限是它们共同的锚点。

本篇在系列中的位置一句话可以说定，继承第三篇的全部工具，把散射请回马尔可夫混合，给出从可用近似、渐近保证、系统折减到受限精确的完整梯度。

下一篇走向非马尔可夫混合。马尔可夫统计的核心假定是弦长服从指数分布，无记忆性撑起了主方程的全部推导，第五篇换掉这个假定，议程三项：交错更新过程方程，弦长序列按一般分布交替更新，输运方程在更新过程的框架下重写；特殊统计类，一族可解的非马尔可夫统计，充当精确解的对照样板；修正马尔可夫模型，把非马尔可夫效应折算成等效转移率，让马尔可夫方程组的形式继续运转。三项合起来回答一个问题，前四篇的结论有多少建立在指数弦长这一假定之上。

留给读者的接口仍是原子混合这条线。第一篇以物理条件给出它的地位，本篇第二节的基准检验在短杆端趋近它，第三节以式 (4.117) 证明它，第四节的重整化在零阶退化出它，第五节以式 (4.346) 把它收作指数平均的零关联极限，第六节的两个算例又把它按进误差窗口与透射数字里，同一极限在多处重合；下一篇走出马尔可夫统计之后，它依然是检验新模型的第一个落点。
