---
title: 'Pomraning随机混合物输运理论（六）：杂项结果与方差方程——系列终篇'
date: 2026-12-06
permalink: /posts/2026/06/pomraning-stochastic-mixtures-6/
categories: [随机介质与输运理论]
tags: [Pomraning, 通量限界扩散, 主方程, 方差]
series: Pomraning 随机混合物输运理论
series_no: 6
short: 杂项结果与方差方程——系列终篇
---

# Pomraning随机混合物输运理论（六）：杂项结果与方差方程——系列终篇

这是随机混合物输运理论系列的第六篇，也是最后一篇，进入原书第 6 章 Miscellaneous Results，杂项结果，全书以此章收尾。本篇覆盖 6.1 节与 6.2 节的全部内容，6.1 节是全章自带的摘要，内容并入第一节的导览；原书 6.3、6.4 两节与一条书外线留给后续各节。文中公式编号从 Eq. (6.1) 起保留原书编号，引用前几篇的公式按篇次随文注明，两相仍以 0 与 1 标记，系综平均记作 $$\langle \cdot \rangle$$，截面、份额、转移率与弦长的记号沿袭前五篇。

## 一、本章的任务：收拢散线

原书对最后一章的定位用了三个词，彼此关系不大。前五章是一条主线走到底，马尔可夫或非马尔可夫混合下输运方程的系综平均理论，平均方程怎么立、统计怎么进、极限怎么取，环环相扣。第 6 章换了姿态，三件事各有各的动机，各占一节，节与节之间互不依赖，对前文的引用也压到最低，每节大致都能独立读。本篇是系列的终点，正好借这一章把前面几篇留下的散线一并收拢，另外再补一条书外的线。

第一条散线在 6.2 节，通量限界扩散。第四篇把主方程模型 Eqs. (4.23) 与 (4.24)（第四篇）推到角分布近各向同性的体制，得到矩阵扩散方程 Eq. (4.149)（第四篇），那是经典扩散方程的二元混合版本。扩散方程好用，缺陷也与经典版本相同，传播速度无穷，陡空间梯度下不可信，通量可以算到物理上不可能的大。精确输运解有一条扩散方程不具备的性质，通量的大小不超过粒子速率与粒子密度的乘积，6.1 节把这条性质点名为通量限界（flux limiting）。通量限界扩散理论（flux-limited diffusion theory）的任务是修补这一点，让扩散系数不再是常数，随解的梯度自适应收缩，通量自动封顶。6.2 节把非随机情形已经成熟的这套构造（Levermore, 1979; Levermore 与 Pomraning, 1981）搬到二元马尔可夫混合，得到两条耦合的非线性扩散方程，第二节按原书全程走一遍。

第二条散线在 6.3 节，界面强度（interface intensities）。第四篇讲过主方程模型的另一种身份，它是一个精确平衡方程加一个闭合，闭合把界面条件下的系综平均强度用体点条件下的系综平均强度顶替，近似只有这一处。6.3 节把这个结构抬高一层，推导一组含界面强度的更高阶平衡型方程，在这层新方程里做闭合，原来的精确平衡方程原样保留，得到的模型更复杂，精度更高。

第三条散线在 6.4 节，主方程的解法。第三篇立起无散射马尔可夫混合的主方程，当时只解了最简情形。6.4 节讨论一般离散状态马尔可夫初值问题的 Liouville 主方程怎么解，数值方法基于矩处理，思路与 Galerkin 方法同源；受限的一类问题可以用标准 Laplace 变换得到解析解，数值方法靠与这些解析解对照来验证。

书外还有一条线，系综矩与方差方程，本篇单独设节，材料取自 Pomraning (1996) 的论文，原书没有这部分内容，特此注明。这条线的来历要回溯两篇。第一篇埋下了种子，随机介质问题里系综平均解与单个实现的解是两回事，这个分别从第一篇第一节起反复出现，涨落与两点关联的定义也在第一篇就位。第三篇露过头，主方程方法可以逐阶解出 n 阶矩方程 Eqs. (3.133) 与 (3.134)（第三篇），方差由 Eq. (3.138)（第三篇）定义，方差大说明单实现解散布大，均值不足以代表单个实现，只是当时没有展开。本篇把这条线正式收拢，6.4 节的矩方法提供求解这些矩的机器，方差一节把矩方程整理成均值与方差两组方程。

与前五篇的衔接可以一句话一篇地数。第一篇立系综平均方程与交叉关联项，原子混合是其最粗的近似；第二篇给马尔可夫统计与弦长分布；第三篇在无散射设定下解到底，平滑法、主方程、τ 分布与两指数精确解，矩方程也在那里露面；第四篇回到含散射的一般情形，LP 模型、渐近极限与重整化；第五篇撤掉马尔可夫假定，换成交错更新与修正马尔可夫模型。本章与这条主线的接口有三处，6.2 接第四篇的扩散极限，6.3 接第四篇的平衡方程闭合，6.4 接第三篇的主方程。方差这条线对蒙卡背景的读者有直接的分量，一个蒙卡样本对应随机介质的一个实现（realization），实现间方差量的是换一个实现，解会漂移多远。均值算得准不等于平均描述可用，判据在方差，方差大则系综平均不能代表单个实现。6.4 节与方差一节合起来是这条线的收拢，也是全系列的收拢。

## 二、通量限界扩散理论

扩散近似在第四篇的出场方式是渐近极限，Eq. (4.133)（第四篇）的标度把制造各向异性的项逐级压低，零阶与一阶的矩方程合并成 Eq. (4.149)（第四篇），平均标量通量与涨落标量通量联立满足矩阵扩散方程。这条路线定系数的办法是把渐近分析一次做完，系数由截面与统计参数定死，之后与解无关。这个性质在平缓问题里无关紧要，在陡梯度问题里立刻出事。Fick 型定律把通量写成系数乘梯度，梯度变大通量按比例放大，没有任何机制喊停。物理上通量有上限，粒子速率有限，单位时间穿过单位面积的粒子数至多是速率乘密度，用单群标量通量记就是 $$\lvert \langle \mathbf{F} \rangle \rvert \leq \langle \phi \rangle$$，密度与标量通量只差一个速度因子。6.1 节明确说这条性质为精确输运解所有，而为扩散近似所缺，扩散近似因此在陡梯度下给出物理上不可能的大通量，传播速度无穷是同一病根的另一面。

通量限界扩散理论的对策是让系数跟着解走，扩散系数乘一个限界因子，梯度平缓时限界因子取扩散极限的值，经典扩散理论原样恢复，梯度变陡时限界因子收缩，通量逼近上限而不越过。非随机输运的这套理论由 Levermore (1979) 与 Levermore、Pomraning (1981) 建立，处理各向同性相干散射，Pomraning (1983, 1984) 推广到各向异性散射的多群与 Fokker-Planck 形式。它在天体物理与等离子体物理的辐射传输计算中应用颇多，精度令人满意，一维问题尤其好。本节把它搬到二元马尔可夫混合，底层方程取主方程模型在相干各向同性散射下的形态，拟设沿用 Levermore 与 Pomraning (1981) 的归一化强度可分离形式，分析依 Sammartino 与 Pomraning (1991)。路线与全书一致，先在完全一般的几何下立框架，再进一维几何取显式结果，然后查极限行为，最后看数值结果并作结论。

模型方程先摆出来。相干各向同性散射的散射核在第一章已经给出，即原书 Eqs. (1.15) 与 (1.21) 的形态，

$$
\sigma_s \left( E' \rightarrow E , \boldsymbol{\Omega}' \cdot \boldsymbol{\Omega} \right) = \frac{\sigma_s (E)}{4 \pi} \delta \left( E' - E \right) ,
\tag{6.1}
$$

$$\sigma_s (E)$$ 是能量 $$E$$ 处的散射截面。把它代入 Eq. (4.13)（第四篇），再用于 Eqs. (4.23) 与 (4.24)（第四篇），第 4 章详细讨论过的随机输运模型成为

$$
\frac{1}{v} \frac{\partial \left( p_0 \psi_0 \right)}{\partial t} + \boldsymbol{\Omega} \cdot \nabla \left( p_0 \psi_0 \right) + \sigma_0 p_0 \psi_0 = \frac{\sigma_{s0}}{4 \pi} p_0 \phi_0 + p_0 S_0 + \frac{p_1 \psi_1}{\lambda_1} - \frac{p_0 \psi_0}{\lambda_0} ,
\tag{6.2}
$$

$$
\frac{1}{v} \frac{\partial \left( p_1 \psi_1 \right)}{\partial t} + \boldsymbol{\Omega} \cdot \nabla \left( p_1 \psi_1 \right) + \sigma_1 p_1 \psi_1 = \frac{\sigma_{s1}}{4 \pi} p_1 \phi_1 + p_1 S_1 + \frac{p_0 \psi_0}{\lambda_0} - \frac{p_1 \psi_1}{\lambda_1} ,
\tag{6.3}
$$

其中

$$
\phi_i = \int_{4 \pi} d \Omega \, \psi_i (\boldsymbol{\Omega}) .
\tag{6.4}
$$

Eqs. (6.2) 与 (6.3) 就是第四篇的 Eqs. (4.23) 与 (4.24) 在相干各向同性散射下的形态，最后两项是马尔可夫转移的得失项，本节全程以它们为底层输运描述。记号做一次简化，依 Sammartino 与 Pomraning (1991)，把份额并进角通量与源，

$$
\Psi_i = p_i \psi_i , \qquad Q_i = 4 \pi p_i S_i ,
\tag{6.5}
$$

$$
\Phi_i = \int_{4 \pi} d \Omega \, \Psi_i (\boldsymbol{\Omega}) ,
\tag{6.6}
$$

以下设 $$Q_i$$ 各向同性，不依赖方向。方程组成为

$$
\left( \frac{1}{v} \frac{\partial}{\partial t} + \boldsymbol{\Omega} \cdot \nabla \right) \Psi_0 + \left( \sigma_0 + \frac{1}{\lambda_0} \right) \Psi_0 - \frac{1}{\lambda_1} \Psi_1 = \frac{1}{4 \pi} \left( \sigma_{s0} \Phi_0 + Q_0 \right) ,
\tag{6.7}
$$

$$
\left( \frac{1}{v} \frac{\partial}{\partial t} + \boldsymbol{\Omega} \cdot \nabla \right) \Psi_1 + \left( \sigma_1 + \frac{1}{\lambda_1} \right) \Psi_1 - \frac{1}{\lambda_0} \Psi_0 = \frac{1}{4 \pi} \left( \sigma_{s1} \Phi_1 + Q_1 \right) .
\tag{6.8}
$$

对立体角积分，得每相标量通量的平衡方程

$$
\frac{1}{v} \frac{\partial \Phi_0}{\partial t} + \nabla \cdot \mathbf{F}_0 + \left( \sigma_{a0} + \frac{1}{\lambda_0} \right) \Phi_0 - \frac{1}{\lambda_1} \Phi_1 = Q_0 ,
\tag{6.9}
$$

$$
\frac{1}{v} \frac{\partial \Phi_1}{\partial t} + \nabla \cdot \mathbf{F}_1 + \left( \sigma_{a1} + \frac{1}{\lambda_1} \right) \Phi_1 - \frac{1}{\lambda_0} \Phi_0 = Q_1 ,
\tag{6.10}
$$

其中 $$\sigma_{ai} = \sigma_i - \sigma_{si}$$ 是吸收截面，

$$
\mathbf{F}_i = \int_{4 \pi} d \Omega \, \boldsymbol{\Omega} \, \Psi_i (\boldsymbol{\Omega})
\tag{6.11}
$$

是通量。积分时用了各向同性统计的假定，$$\lambda_i$$ 不依赖方向，方向依赖的一般情形可以同样处理，只是代数繁得多。

下一步把每相的角通量拆成标量与角形状两个因子，

$$
\Psi_i (\mathbf{r} , \boldsymbol{\Omega} , t) = \Phi_i (\mathbf{r} , t) \, g_i (\mathbf{r} , \boldsymbol{\Omega} , t) .
\tag{6.12}
$$

$$g_i$$ 称为归一化强度（normalized intensity），由 Eqs. (6.6) 与 (6.12) 立即有归一化条件

$$
\int_{4 \pi} d \Omega \, g_i (\mathbf{r} , \boldsymbol{\Omega} , t) = 1 ,
\tag{6.13}
$$

再定义归一化通量（normalized flux）

$$
\mathbf{f}_i (\mathbf{r} , t) = \int_{4 \pi} d \Omega \, \boldsymbol{\Omega} \, g_i (\mathbf{r} , \boldsymbol{\Omega} , t) ,
\tag{6.14}
$$

于是 $$\mathbf{F}_i = \Phi_i \mathbf{f}_i$$，通量等于标量通量乘平均方向。把 $$g_i$$ 读作方向 $$\boldsymbol{\Omega}$$ 上的概率密度，$$\mathbf{f}_i$$ 就是这个分布的均值，它的大小不超过 1，这一事实正是后文限界性质的来源。

FDT 的拟设是归一化强度在空间与时间上慢变，即 Levermore 与 Pomraning (1981) 的可分离形式，

$$
g_i \left( \mathbf{r} , \boldsymbol{\Omega} , t \right) = g_i' \left( \mathbf{r}' , \boldsymbol{\Omega} , t' \right) = g_i' \left( \epsilon \mathbf{r} , \boldsymbol{\Omega} , \epsilon t \right) ,
\tag{6.15}
$$

$$\epsilon$$ 是形式小参数，设 $$g_i'$$ 对 $$\mathbf{r}'$$ 与 $$t'$$ 的导数为 $$O (1)$$。取 $$\epsilon$$ 的最低阶，Eq. (6.15) 等价于设 $$g_i$$ 与位置、时间无关，

$$
g_i (\mathbf{r} , \boldsymbol{\Omega} , t) = g_i (\boldsymbol{\Omega}) .
\tag{6.16}
$$

角分布的形状当作局域平衡的形状，随位置的修正属于高一阶。误差为 $$O (\epsilon)$$ 时，Eqs. (6.7) 与 (6.9) 成为

$$
\left( \frac{1}{v} \frac{\partial}{\partial t} + \boldsymbol{\Omega} \cdot \nabla + \sigma_0 + \frac{1}{\lambda_0} \right) \Phi_0 g_0 - \frac{1}{\lambda_1} \Phi_1 g_1 = \frac{\sigma_0 \omega_0 \Phi_0}{4 \pi} ,
\tag{6.17}
$$

与

$$
\left( \frac{1}{v} \frac{\partial}{\partial t} + \mathbf{f}_0 \cdot \nabla + \sigma_{a0} + \frac{1}{\lambda_0} \right) \Phi_0 - \frac{1}{\lambda_1} \Phi_1 = Q_0 ,
\tag{6.18}
$$

其中

$$
\omega_i = \frac{\sigma_{si} \Phi_i + Q_i}{\sigma_i \Phi_i} .
\tag{6.19}
$$

$$\omega_i$$ 把散射源与外源合并成总源率，再除以总碰撞率，是一个无量纲的有效散射比，$$Q_i$$ 为零时退化为散射比 $$\sigma_{si} / \sigma_i$$。Eq. (6.17) 来自 Eq. (6.7)，去掉作用于 $$g_0$$ 的时空导数项；Eq. (6.18) 来自 Eq. (6.9)，散度项 $$\nabla \cdot \left( \Phi_0 \mathbf{f}_0 \right)$$ 只留 $$\mathbf{f}_0 \cdot \nabla \Phi_0$$，丢掉的 $$\nabla \cdot \mathbf{f}_0$$ 属于 $$O (\epsilon)$$。

现在是本节的关键一步，从 Eqs. (6.17) 与 (6.18) 消去时间导数。Eq. (6.18) 先对 $$\left( 1/v \right) \partial \Phi_0 / \partial t$$ 解出，代入 Eq. (6.17)，全式除以 $$\sigma_0 \omega_0 \Phi_0$$，$$g_0$$ 的系数合并后为

$$
\frac{Q_0 + \sigma_{s0} \Phi_0 + \left( \boldsymbol{\Omega} - \mathbf{f}_0 \right) \cdot \nabla \Phi_0 + \Phi_1 / \lambda_1}{\sigma_0 \omega_0 \Phi_0} = 1 + \mathbf{f}_0 \cdot \mathbf{R}_0 - \boldsymbol{\Omega} \cdot \mathbf{R}_0 + A_0 ,
$$

读法有三步，分子头两项经 Eq. (6.19) 折成 $$\sigma_0 \omega_0 \Phi_0$$，梯度项与转移项分别认出下面定义的 $$\mathbf{R}_0$$ 与 $$A_0$$。于是

$$
4 \pi \left[ \left( 1 + \mathbf{f}_0 \cdot \mathbf{R}_0 - \boldsymbol{\Omega} \cdot \mathbf{R}_0 + A_0 \right) g_0 - A_0 g_1 \right] = 1 ,
\tag{6.20}
$$

两个新量定义为

$$
\mathbf{R}_i = - \frac{\nabla \Phi_i}{\sigma_i \omega_i \Phi_i} , \qquad A_i = \frac{\Phi_j}{\lambda_j \sigma_i \omega_i \Phi_i} , \quad j \neq i ,
\tag{6.21}
$$

量纲都是 1。$$\mathbf{R}_i$$ 量的是梯度的缓急，等于梯度标长乘 $$\sigma_i \omega_i$$ 再取负号，梯度越陡 $$\lvert \mathbf{R}_i \rvert$$ 越大；$$A_i$$ 量的是相间转移与碰撞的强弱之比，耦合越强 $$A_i$$ 越大。同样的操作用于 Eqs. (6.8) 与 (6.10)，得

$$
4 \pi \left[ \left( 1 + \mathbf{f}_1 \cdot \mathbf{R}_1 - \boldsymbol{\Omega} \cdot \mathbf{R}_1 + A_1 \right) g_1 - A_1 g_0 \right] = 1 .
\tag{6.22}
$$

Eqs. (6.20) 与 (6.22) 是 $$g_0$$ 与 $$g_1$$ 的两个线性方程，对每个方向逐点成立，解为

$$
g_0 = \frac{1}{4 \pi} \left[ \frac{\left( 1 + \mathbf{f}_1 \cdot \mathbf{R}_1 - \boldsymbol{\Omega} \cdot \mathbf{R}_1 + A_1 \right) + A_0}{\left( 1 + \mathbf{f}_0 \cdot \mathbf{R}_0 - \boldsymbol{\Omega} \cdot \mathbf{R}_0 + A_0 \right) \left( 1 + \mathbf{f}_1 \cdot \mathbf{R}_1 - \boldsymbol{\Omega} \cdot \mathbf{R}_1 + A_1 \right) - A_0 A_1} \right] ,
\tag{6.23}
$$

$$
g_1 = \frac{1}{4 \pi} \left[ \frac{\left( 1 + \mathbf{f}_0 \cdot \mathbf{R}_0 - \boldsymbol{\Omega} \cdot \mathbf{R}_0 + A_0 \right) + A_1}{\left( 1 + \mathbf{f}_0 \cdot \mathbf{R}_0 - \boldsymbol{\Omega} \cdot \mathbf{R}_0 + A_0 \right) \left( 1 + \mathbf{f}_1 \cdot \mathbf{R}_1 - \boldsymbol{\Omega} \cdot \mathbf{R}_1 + A_1 \right) - A_0 A_1} \right] .
\tag{6.24}
$$

角形状至此有了显式表达式，除方向 $$\boldsymbol{\Omega}$$ 外，它只依赖两个梯度向量 $$\mathbf{R}_0$$ 与 $$\mathbf{R}_1$$、两个耦合参数 $$A_0$$ 与 $$A_1$$，以及两个尚未定出的归一化通量 $$\mathbf{f}_0$$ 与 $$\mathbf{f}_1$$。

限界扩散定律从 Eqs. (6.23) 与 (6.24) 里拉出来。$$\mathbf{f}_0$$ 是 $$g_0$$ 的角积分，即 Eq. (6.14)，而 $$g_0$$ 里除 $$\boldsymbol{\Omega}$$ 外只出现 $$\mathbf{R}_0$$ 与 $$\mathbf{R}_1$$ 两个向量，所以 $$\mathbf{f}_0$$ 必是这两个向量的线性组合，

$$
\mathbf{f}_0 = a \mathbf{R}_0 + b \mathbf{R}_1 .
\tag{6.25}
$$

与 $$\mathbf{R}_0$$、$$\mathbf{R}_1$$ 分别点乘，得两个标量方程 $$\mathbf{f}_0 \cdot \mathbf{R}_0 = a R_0^2 + b R_0 R_1 \xi$$ 与 $$\mathbf{f}_0 \cdot \mathbf{R}_1 = a R_0 R_1 \xi + b R_1^2$$，即原书 Eqs. (6.26) 与 (6.27)，其中

$$
R_i = \lvert \mathbf{R}_i \rvert , \qquad \xi = \frac{\mathbf{R}_0 \cdot \mathbf{R}_1}{R_0 R_1} ,
\tag{6.28}
$$

$$\xi$$ 是两个梯度向量夹角的余弦。解出 $$a$$ 与 $$b$$ 回代，得

$$
\mathbf{f}_0 = \left[ \frac{R_1 \alpha_{00} - \xi R_0 \alpha_{01}}{R_0^2 R_1 \left( 1 - \xi^2 \right)} \right] \mathbf{R}_0 + \left[ \frac{R_0 \alpha_{01} - \xi R_1 \alpha_{00}}{R_1^2 R_0 \left( 1 - \xi^2 \right)} \right] \mathbf{R}_1 ,
\tag{6.29}
$$

其中 $$\alpha_{ij} = \mathbf{f}_i \cdot \mathbf{R}_j$$。$$\mathbf{f}_1$$ 同法处理，

$$
\mathbf{f}_1 = \left[ \frac{R_0 \alpha_{11} - \xi R_1 \alpha_{10}}{R_1^2 R_0 \left( 1 - \xi^2 \right)} \right] \mathbf{R}_1 + \left[ \frac{R_1 \alpha_{10} - \xi R_0 \alpha_{11}}{R_0^2 R_1 \left( 1 - \xi^2 \right)} \right] \mathbf{R}_0 .
\tag{6.30}
$$

Eqs. (6.29) 与 (6.30) 就是随机设定下 Fick 扩散定律的形状，只要 $$\alpha_{ij}$$ 已知，$$\mathbf{F}_i = \Phi_i \mathbf{f}_i$$ 配合 Eq. (6.21) 的定义立刻给出每相通量作为 $$\nabla \Phi_0$$ 与 $$\nabla \Phi_1$$ 的线性组合，限界机制全部藏在待定的 $$\alpha_{ij}$$ 里。

求 $$\alpha_{ij}$$ 的办法是把 Eq. (6.14) 与 $$\mathbf{R}_0$$、$$\mathbf{R}_1$$ 点乘，$$g_i$$ 用 Eqs. (6.23) 与 (6.24) 代入，得四个积分方程

$$
\alpha_{00} = \frac{1}{4 \pi} \int_{4 \pi} d \Omega \, \frac{\left( \boldsymbol{\Omega} \cdot \mathbf{R}_0 \right) \left( 1 + \alpha_{11} - \boldsymbol{\Omega} \cdot \mathbf{R}_1 + A_0 + A_1 \right)}{\left( 1 + \alpha_{00} - \boldsymbol{\Omega} \cdot \mathbf{R}_0 + A_0 \right) \left( 1 + \alpha_{11} - \boldsymbol{\Omega} \cdot \mathbf{R}_1 + A_1 \right) - A_0 A_1} ,
\tag{6.31}
$$

其余三条同型，Eq. (6.32) 的分子换成 $$\left( \boldsymbol{\Omega} \cdot \mathbf{R}_1 \right) \left( 1 + \alpha_{11} - \boldsymbol{\Omega} \cdot \mathbf{R}_1 + A_0 + A_1 \right)$$，Eq. (6.33) 换成 $$\left( \boldsymbol{\Omega} \cdot \mathbf{R}_0 \right) \left( 1 + \alpha_{00} - \boldsymbol{\Omega} \cdot \mathbf{R}_0 + A_0 + A_1 \right)$$，Eq. (6.34) 换成 $$\left( \boldsymbol{\Omega} \cdot \mathbf{R}_1 \right) \left( 1 + \alpha_{00} - \boldsymbol{\Omega} \cdot \mathbf{R}_0 + A_0 + A_1 \right)$$，分母全部与 Eq. (6.31) 相同。四个方程四个未知数，而且 Eqs. (6.31) 与 (6.34) 自成封闭的一对，先解出 $$\alpha_{00}$$ 与 $$\alpha_{11}$$，$$\alpha_{01}$$ 与 $$\alpha_{10}$$ 再由 Eqs. (6.32) 与 (6.33) 直接算。做这些角积分并解非线性代数方程是一项繁重的代数工作，本节此后转向一维几何，那里 $$\mathbf{R}_0$$ 与 $$\mathbf{R}_1$$ 平行或反平行，$$\xi = \pm 1$$，可以走到相对显式的结果。

通量限界这条性质在求解之前就能陈述。按 Eqs. (6.6) 与 (6.11) 的定义，系综平均的标量通量与通量是

$$
\langle \phi \rangle = \int_{4 \pi} d \Omega \, \langle \psi (\boldsymbol{\Omega}) \rangle = \Phi_0 + \Phi_1 ,
\tag{6.35}
$$

$$\langle \mathbf{F} \rangle = \mathbf{F}_0 + \mathbf{F}_1$$，即原书 Eq. (6.36)，也可写成

$$
\langle \mathbf{F} \rangle = \Phi_0 \mathbf{f}_0 + \Phi_1 \mathbf{f}_1 .
\tag{6.37}
$$

设 $$\Phi_i \geq 0$$，则

$$
\lvert \langle \mathbf{F} \rangle \rvert \leq \left( \Phi_0 + \Phi_1 \right) f_m ,
\tag{6.38}
$$

$$f_m$$ 是 $$\lvert \mathbf{f}_0 \rvert$$ 与 $$\lvert \mathbf{f}_1 \rvert$$ 中较大的一个。于是只要 $$\lvert \mathbf{f}_i \rvert \leq 1$$，就有

$$
\lvert \langle \mathbf{F} \rangle \rvert \leq \langle \phi \rangle ,
\tag{6.39}
$$

这就是随机设定下的通量限界陈述（Levermore 与 Pomraning, 1981），换算回粒子密度正是 6.1 节那句话，通量大小不超过速率乘密度。限界的来源很干净，$$\boldsymbol{\Omega}$$ 是单位向量，Eqs. (6.13) 与 (6.14) 说明只要 $$g_i$$ 非负就有 $$\lvert \mathbf{f}_i \rvert \leq 1$$，归一化通量是单位向量在概率密度 $$g_i$$ 下的平均。由 Eq. (6.12) 定义的精确 $$g_i$$ 显然非负，因为 $$\Psi_i$$ 与对应的 $$\Phi_i$$ 都非负。模型的 $$g_i$$ 即 Eqs. (6.23) 与 (6.24) 是否非负，书内明言未能证明，但相信如此，后文的全部数值结果都表现出 $$\lvert \mathbf{f}_i \rvert \leq 1$$。

现在进一维几何。设 $$\mathbf{R}_0$$ 与 $$\mathbf{R}_1$$ 平行或反平行，$$\xi = \pm 1$$，此时 Eqs. (6.29) 与 (6.30) 的分母 $$1 - \xi^2$$ 为零，分子同时为零，式子不定。这正该如此，两个向量线性相关，Eq. (6.25) 里的 $$a$$ 与 $$b$$ 本就不唯一。改用沿自身向量的分量参数化，

$$
\mathbf{f}_0 = \left( \frac{\beta_0}{R_0^2} \right) \mathbf{R}_0 , \qquad \mathbf{f}_1 = \left( \frac{\beta_1}{R_1^2} \right) \mathbf{R}_1 ,
\tag{6.40}
$$

$$\beta_i = \mathbf{f}_i \cdot \mathbf{R}_i$$，角色相当于一般几何里的 $$\alpha_{ij}$$。定 $$\beta_i$$ 有两条等价的路，一条是重标号后的 Eqs. (6.31) 与 (6.34)，一条是归一化条件 Eq. (6.13)，书内取后者并说明两条路等价。把 Eqs. (6.23) 与 (6.24) 代入 Eq. (6.13)，得

$$
\frac{1}{4 \pi} \int_{4 \pi} d \Omega \, \frac{1 + \beta_1 - \boldsymbol{\Omega} \cdot \mathbf{R}_1 + A_0 + A_1}{\left( 1 + \beta_0 - \boldsymbol{\Omega} \cdot \mathbf{R}_0 + A_0 \right) \left( 1 + \beta_1 - \boldsymbol{\Omega} \cdot \mathbf{R}_1 + A_1 \right) - A_0 A_1} = 1 ,
\tag{6.41}
$$

$$
\frac{1}{4 \pi} \int_{4 \pi} d \Omega \, \frac{1 + \beta_0 - \boldsymbol{\Omega} \cdot \mathbf{R}_0 + A_0 + A_1}{\left( 1 + \beta_0 - \boldsymbol{\Omega} \cdot \mathbf{R}_0 + A_0 \right) \left( 1 + \beta_1 - \boldsymbol{\Omega} \cdot \mathbf{R}_1 + A_1 \right) - A_0 A_1} = 1 .
\tag{6.42}
$$

积分沿单位球面做，取 $$z$$ 轴沿 $$\mathbf{R}_1$$，设 $$\mathbf{k}$$ 是该方向的单位向量，

$$
\mathbf{R}_1 = R_1 \mathbf{k} , \qquad \mathbf{R}_0 = \xi R_0 \mathbf{k} ,
\tag{6.43}
$$

令 $$\mu = \boldsymbol{\Omega} \cdot \mathbf{k}$$，Eq. (6.41) 化为

$$
\frac{1}{2} \int_{- 1}^{1} d \mu \, \frac{1 + \beta_1 - \mu R_1 + A_0 + A_1}{\left( 1 + \beta_0 - \xi \mu R_0 + A_0 \right) \left( 1 + \beta_1 - \mu R_1 + A_1 \right) - A_0 A_1} = 1 .
\tag{6.44}
$$

分母是 $$\mu$$ 的二次式，引入它的两个根 $$r_{\pm}$$，

$$
2 \xi R_0 R_1 r_{\pm} = R_1 \left( 1 + \beta_0 + A_0 \right) + \xi R_0 \left( 1 + \beta_1 + A_1 \right) \pm \left\{ \left[ R_1 \left( 1 + \beta_0 + A_0 \right) - \xi R_0 \left( 1 + \beta_1 + A_1 \right) \right]^2 + 4 \xi R_0 R_1 A_0 A_1 \right\}^{1/2} ,
\tag{6.45}
$$

用这套记号做完 Eq. (6.44) 的积分，得

$$
\xi R_0 R_1 = \left( \frac{1 + \beta_1 + A_0 + A_1 - R_1 r_-}{r_+ - r_-} \right) \tanh^{- 1} \left( \frac{1}{r_-} \right) - \left( \frac{1 + \beta_1 + A_0 + A_1 - R_1 r_+}{r_+ - r_-} \right) \tanh^{- 1} \left( \frac{1}{r_+} \right) ,
\tag{6.46}
$$

Eq. (6.42) 同法化为

$$
\xi R_0 R_1 = \left( \frac{1 + \beta_0 + A_0 + A_1 - \xi R_0 r_-}{r_+ - r_-} \right) \tanh^{- 1} \left( \frac{1}{r_-} \right) - \left( \frac{1 + \beta_0 + A_0 + A_1 - \xi R_0 r_+}{r_+ - r_-} \right) \tanh^{- 1} \left( \frac{1}{r_+} \right) .
\tag{6.47}
$$

Eqs. (6.46) 与 (6.47) 是 $$\beta_0$$ 与 $$\beta_1$$ 的两个方程，解出它们，限界扩散定律就完全定了。具体形式用限界参数（flux-limiting parameters）$$\Lambda_i$$ 写出，

$$
\Lambda_i = \frac{\beta_i}{R_i^2} ,
\tag{6.48}
$$

由 Eq. (6.40) 得

$$
\mathbf{f}_i = \Lambda_i \mathbf{R}_i ,
\tag{6.49}
$$

再用 $$\mathbf{F}_i = \Phi_i \mathbf{f}_i$$ 与 Eq. (6.21) 的 $$\mathbf{R}_i$$ 定义，每相通量成为

$$
\mathbf{F}_0 = - \frac{\Lambda_0}{\sigma_0 \omega_0} \nabla \Phi_0 , \qquad \mathbf{F}_1 = - \frac{\Lambda_1}{\sigma_1 \omega_1} \nabla \Phi_1 ,
\tag{6.50}
$$

系综平均通量为

$$
\langle \mathbf{F} \rangle = - \frac{\Lambda_0}{\sigma_0 \omega_0} \nabla \left( p_0 \phi_0 \right) - \frac{\Lambda_1}{\sigma_1 \omega_1} \nabla \left( p_1 \phi_1 \right) ,
\tag{6.51}
$$

其中 $$\phi_i$$ 即 Eq. (6.4) 的每相标量通量，$$\phi_i = \int_{4 \pi} d \Omega \, \psi_i (\boldsymbol{\Omega})$$，原书编号 Eq. (6.52)。Eq. (6.51) 是本节的主产物，两条耦合的非线性扩散方程。说它非线性，限界参数 $$\Lambda_i$$ 经 $$\mathbf{R}_i$$ 与 $$A_i$$ 依赖 $$\Phi_i$$ 自身的梯度，系数随解变化；说它耦合，两相的份额与转移率互相出现在对方的系数里。Fick 定律的外形未变，扩散系数 $$\Lambda_i / \left( \sigma_i \omega_i \right)$$ 中的限界参数负责把通量按梯度陡缓自动收放。

模型成色的检验靠三个极限情形。第一个是转移率归零，$$\lambda_i$$ 无界增大，两相不再交换粒子，Eqs. (6.2) 与 (6.3) 解耦，各自的 $$p_i \psi_i$$ 满足普通的非随机输运方程，问题退化为两套互不相干的非随机问题，理应还原非随机的 FDT。此时 Eq. (6.21) 给 $$A_i = 0$$，Eq. (6.45) 退化为

$$
r_+ = \frac{1 + \beta_0}{\xi R_0} , \qquad r_- = \frac{1 + \beta_1}{R_1} ,
\tag{6.53}
$$

代回 Eqs. (6.46) 与 (6.47) 可以显式解出 $$\beta_i$$，经 Eq. (6.48) 得

$$
\Lambda_i = \frac{R_i \coth R_i - 1}{R_i^2} ,
\tag{6.54}
$$

这正是 Levermore 与 Pomraning (1981) 的非随机结果，而且容易验证它在一般三维分析里同样作为极限情形成立。限界函数的形状与两个极限由这一式完全定出。梯度平缓时 $$R_i$$ 小，用 $$\coth$$ 的展开，

$$
R_i \coth R_i - 1 = \frac{R_i^2}{3} - \frac{R_i^4}{45} + O \left( R_i^6 \right) ,
$$

于是 $$\Lambda_i = 1/3 + O \left( R_i^2 \right)$$，Eq. (6.50) 退回经典 Fick 定律，扩散系数为 $$1 / \left( 3 \sigma_i \omega_i \right)$$，各向同性散射的扩散极限原样恢复，这是限界函数的小梯度端。梯度陡峭时 $$R_i$$ 大，$$\coth R_i \rightarrow 1$$，$$\Lambda_i \approx 1 / R_i - 1 / R_i^2$$，归一化通量 $$f_i = \Lambda_i R_i \approx 1 - 1 / R_i$$ 趋于 1，通量摸到 Eq. (6.39) 的上限 $$\lvert \langle \mathbf{F} \rangle \rvert \rightarrow \langle \phi \rangle$$，进入自由流即自由分子极限（streaming limit），这是限界函数的大梯度端。限界函数在这两端之间过渡，梯度越陡系数越小，通量自动封顶。

第二个极限是某一相的梯度消失，设 $$R_1 = 0$$。Eq. (6.23) 的 $$g_0$$ 成为

$$
g_0 = \frac{1}{4 \pi} \left[ \frac{1 + A_0 + A_1}{\left( 1 + \beta_0 - \boldsymbol{\Omega} \cdot \mathbf{R}_0 + A_0 \right) \left( 1 + A_1 \right) - A_0 A_1} \right] ,
\tag{6.55}
$$

归一化条件 Eq. (6.13) 给出

$$
\tanh \left[ \frac{R_0 \left( 1 + A_1 \right)}{1 + A_0 + A_1} \right] = \frac{R_0 \left( 1 + A_1 \right)}{1 + A_0 + A_1 + \beta_0 \left( 1 + A_1 \right)} ,
\tag{6.56}
$$

解出 $$\beta_0$$，经 Eqs. (6.48) 与 (6.49) 得

$$
\lvert \mathbf{f}_0 \rvert = \frac{\beta_0}{R_0} = \frac{\tilde{R}_0 \coth \tilde{R}_0 - 1}{\tilde{R}_0} ,
\tag{6.57}
$$

其中有效梯度（effective gradient）定义为

$$
\tilde{R}_0 = \frac{R_0 \left( 1 + A_1 \right)}{1 + A_0 + A_1} .
\tag{6.58}
$$

Eq. (6.57) 在形式上与非随机情形的限界律全同，只是梯度换成有效梯度。由于 $$\tilde{R}_0 \leq R_0$$，材料 1 的梯度为零会把材料 0 的粒子通量压到低于材料 0 单独存在时的水平，邻相的平缓通量经相间转移拖拽本相通量。这个极限情形对一般三维几何同样成立。

第三个极限在代数上最繁，设 $$R_1$$ 无界增大。Eq. (6.47) 的左端随 $$R_1 \rightarrow \infty$$ 趋于无穷，右端要有同样的行为，三种可能：

$$
r_+ - r_- \rightarrow 0 , \qquad \lvert r_- \rvert \rightarrow 1 , \qquad \lvert r_+ \rvert \rightarrow 1 .
\tag{6.59}
$$

第一种可以排除，把 Eq. (6.47) 改写成

$$
\xi R_0 R_1 = \xi R_0 \tanh^{- 1} \left( \frac{1}{r_-} \right) - \left( 1 + \beta_0 + A_0 + A_1 - \xi R_0 r_+ \right) \cdot \left\{ \frac{1}{2 \left( r_+ - r_- \right)} \ln \left[ 1 - \frac{2 \left( r_+ - r_- \right)}{r_- r_+ + \left( r_+ - r_- \right) - 1} \right] \right\} ,
\tag{6.60}
$$

右端在 $$r_+ - r_- \rightarrow 0$$ 时保持有限。于是 $$\lvert r_- \rvert$$ 或 $$\lvert r_+ \rvert$$ 至少一个趋于 1。要使

$$
L_{\pm} = \lim_{R_1 \rightarrow \infty} \left[ \frac{1}{R_1} \tanh^{- 1} \left( \frac{1}{r_{\pm}} \right) \right]
\tag{6.61}
$$

保持有限，$$\lvert r_{\pm} \rvert$$ 趋于 1 的速度必须是指数阶。趋于 $$+1$$ 而非 $$-1$$ 的理由在物侧，把 Eq. (6.45) 改写为

$$
\beta_1 = \frac{A_0 A_1}{1 + \beta_0 + A_0 - \xi R_0 r_{\pm}} - \left( 1 + A_1 \right) + R_1 r_{\pm} ,
\tag{6.62}
$$

$$R_1$$ 充分大时 $$\mathbf{f}_1$$ 与 $$\mathbf{R}_1$$ 必然平行，由 Eq. (6.49) 这要求 $$\beta_1$$ 为正，可见 $$r_+$$ 或 $$r_-$$ 趋于 1 而非 $$-1$$。由 Eq. (6.62) 得 $$\beta_1$$ 的渐近式，指数阶精确，

$$
\beta_1 \approx R_1 + \frac{A_0 A_1}{1 + \beta_0 + A_0 - \xi R_0} - \left( 1 + A_1 \right) .
\tag{6.63}
$$

$$\beta_0$$ 的方程从 Eq. (6.46) 来。暂设 $$r_+ \rightarrow 1$$，由 Eq. (6.45)，误差 $$O \left( 1 / R_1 \right)$$ 地有

$$
r_+ - r_- = \frac{\xi R_0 - \left( 1 + \beta_0 + A_0 \right)}{\xi R_0} ,
\tag{6.64}
$$

代回 Eq. (6.47) 得

$$
\frac{1}{R_1} \tanh^{- 1} \left( \frac{1}{r_+} \right) \rightarrow \frac{1 + A_0 + \beta_0 - \xi R_0}{1 + A_0 + A_1 + \beta_0 - \xi R_0} ,
\tag{6.65}
$$

最后令 $$R_1 \rightarrow \infty$$，配合 Eqs. (6.62) 与 (6.65)，整理得

$$
\frac{A_0}{1 + A_0 + \beta_0 - \xi R_0} + \frac{1}{\xi R_0} \tanh^{- 1} \left( \frac{\xi R_0}{1 + A_0 + \beta_0} \right) = 1 .
\tag{6.66}
$$

假设 $$r_- \rightarrow 1$$ 重复同样的分析，结果与 Eq. (6.66) 全同，故它就是 $$R_1 \rightarrow \infty$$ 时 $$\beta_0$$ 的方程。总结这个极限，$$\beta_1$$ 由 Eq. (6.62) 显式给出，$$\beta_0$$ 满足超越方程 Eq. (6.66)，后者有唯一解，且满足两个不等式

$$
R_0 \coth R_0 - 1 - A_0 \leq \beta_0 \leq R_0 ,
\tag{6.67}
$$

$$
\lvert \beta_0 \rvert \leq R_0 .
\tag{6.68}
$$

$$R_0$$ 小时的展开为

$$
\beta_0 = \frac{A_0 \xi R_0}{1 + A_0} + O \left( R_0^2 \right) ,
\tag{6.69}
$$

$$R_0$$ 大时为

$$
\beta_0 = R_0 - 1 + O \left( \frac{1}{R_0} \right) , \qquad \xi = 1 ,
\tag{6.70}
$$

$$
\beta_0 = R_0 - \left( 1 + A_0 \right) + O \left( \frac{1}{R_0} \right) , \qquad \xi = - 1 .
\tag{6.71}
$$

平行情形 $$\xi = 1$$，Eq. (6.70) 与非随机理论的大梯度行为一致。反平行情形 $$\xi = -1$$，Eq. (6.71) 里的 $$A_0$$ 是材料 1 对材料 0 扩散的影响项，$$A_0 \geq 0$$，效果是压低通量。Eq. (6.69) 还预告了一件反常的事，$$\xi = -1$$ 且 $$R_0$$ 小时 $$\beta_0$$ 取负值，$$f_0 = \beta_0 / R_0$$ 随之为负，归一化通量与梯度反向，扩散系数为负。

数值结果出自 Sammartino 与 Pomraning (1991)，对 Eq. (6.66) 数值求解，给出 $$f_0 = \beta_0 / R_0$$ 随 $$R_0$$ 变化的曲线，覆盖三个耦合参数 $$A_0$$ 值。梯度平行时 $$\xi = 1$$，两相耦合较强时，无穷大梯度 $$R_1$$ 的效果是把 $$f_0$$ 几乎推到自由流极限，无论 $$R_0$$ 大小 $$f_0$$ 都接近 1；并且一切 $$A_0$$ 与 $$R_0$$ 组合下 $$f_0 > 0$$，$$\mathbf{f}_0$$ 与 $$\mathbf{R}_0$$ 平行，扩散系数为正，与非随机扩散理论的惯例相同。梯度反平行时 $$\xi = -1$$，出现值得注意的行为，$$f_0$$ 可以取负值，$$R_0$$ 小时尤其明显，与 Eq. (6.69) 的解析预告一致。$$f_0$$ 为负意味着 $$\mathbf{f}_0$$ 与 $$\mathbf{R}_0$$ 反平行，扩散系数为负。一个物理解释是，材料 0 里的粒子通量被从材料 1 进入材料 0 的粒子主导，这股通量沿 $$\mathbf{R}_1$$ 方向，与 $$\mathbf{R}_0$$ 相反。大梯度 $$R_1$$ 在 $$R_0$$ 小时强迫 $$\mathbf{f}_0$$ 与 $$\mathbf{f}_1$$ 同向，即沿 $$\mathbf{R}_1$$；$$R_0$$ 增大后本相梯度压过邻相影响，$$\mathbf{f}_0$$ 与 $$\mathbf{R}_0$$ 转回平行。$$A_0 = 3$$ 时 $$f_0 = 0$$ 的穿越点约在 $$R_0 = 4$$，耦合更弱即 $$A_0 < 3$$ 时穿越点移向更小的 $$R_0$$。全部算例都有 $$\lvert \mathbf{f}_0 \rvert \leq 1$$，正是 Eqs. (6.35) 至 (6.39) 附近的讨论所说的限界行为。

以上是极限情形，一般情形的 Eqs. (6.46) 与 (6.47) 还可以合并成一个变量的非线性方程，数值求解的工作量大减。定义

$$
\alpha_i = 1 + A_i + \beta_i ,
\tag{6.72}
$$

Eqs. (6.46) 与 (6.47) 成为

$$
\xi R_0 R_1 = \left( \frac{\alpha_1 + A_0 - R_1 r_-}{r_+ - r_-} \right) \tanh^{- 1} \left( \frac{1}{r_-} \right) - \left( \frac{\alpha_1 + A_0 - R_1 r_+}{r_+ - r_-} \right) \tanh^{- 1} \left( \frac{1}{r_+} \right) ,
\tag{6.73}
$$

$$
\xi R_0 R_1 = \left( \frac{\alpha_0 + A_1 - \xi R_0 r_-}{r_+ - r_-} \right) \tanh^{- 1} \left( \frac{1}{r_-} \right) - \left( \frac{\alpha_0 + A_1 - \xi R_0 r_+}{r_+ - r_-} \right) \tanh^{- 1} \left( \frac{1}{r_+} \right) .
\tag{6.74}
$$

Eq. (6.73) 两端乘 $$\alpha_0 + A_1 - \xi R_0 r_-$$，Eq. (6.74) 两端乘 $$\alpha_1 + A_0 - R_1 r_-$$，相减，得

$$
\left[ \left( \alpha_0 + A_1 \right) R_1 - \left( \alpha_1 + A_0 \right) \xi R_0 \right] \tanh^{- 1} \left( \frac{1}{r_+} \right) = \xi R_0 R_1 \left[ \alpha_0 + A_1 - \xi R_0 r_- - \left( \alpha_1 + A_0 - R_1 r_- \right) \right] ,
\tag{6.75}
$$

同法用 $$r_+$$ 版本的乘子相减得 Eq. (6.76)，两条新方程与原方程组完全等价。引入两个新变量

$$
2 \gamma = \alpha_0 R_1 + \xi \alpha_1 R_0 , \qquad 2 \eta = \alpha_0 R_1 - \xi \alpha_1 R_0 ,
\tag{6.77}
$$

根 $$r_{\pm}$$ 即 Eq. (6.45) 写成

$$
r_{\pm} = \frac{\gamma \pm \left( \eta^2 + \xi R_0 R_1 A_0 A_1 \right)^{1/2}}{\xi R_0 R_1} .
\tag{6.78}
$$

把 Eqs. (6.77) 与 (6.78) 代入 Eqs. (6.75) 与 (6.76)，$$\gamma$$ 只出现在两条新方程的左端，隔离出来得

$$
\gamma = - \left( \eta^2 + \xi R_0 R_1 A_0 A_1 \right)^{1/2} + \xi R_0 R_1 \coth \left[ h_- \left( \eta \right) \right] ,
\tag{6.79}
$$

$$
\gamma = \left( \eta^2 + \xi R_0 R_1 A_0 A_1 \right)^{1/2} + \xi R_0 R_1 \coth \left[ h_+ \left( \eta \right) \right] ,
\tag{6.80}
$$

其中函数 $$h_{\pm}$$ 为

$$
h_{\pm} = \xi R_0 R_1 \left\{ \frac{A_1 - A_0 + R_1^{- 1} + \xi R_0^{- 1} \pm \left[ \eta^2 + \xi R_0 R_1 A_0 A_1 \left( \xi R_0^{- 1} - R_1^{- 1} \right) \right]^{1/2}}{A_1 R_1 - A_0 \xi R_0 + 2 \eta} \right\} .
\tag{6.81}
$$

两条右端相等，得

$$
\xi R_0 R_1 \left\{ \coth \left[ h_- \left( \eta \right) \right] - \coth \left[ h_+ \left( \eta \right) \right] \right\} = 2 \left( \eta^2 + \xi R_0 R_1 A_0 A_1 \right)^{1/2} ,
\tag{6.82}
$$

这是 $$\eta$$ 单独一个变量的方程。数值解出 $$\eta$$，$$\gamma$$ 由 Eq. (6.79) 或 Eq. (6.80) 给出，$$\alpha_0$$ 与 $$\alpha_1$$ 经 Eq. (6.77) 反解，$$\beta_0$$ 与 $$\beta_1$$ 经 Eq. (6.72) 回来，归一化通量为

$$
f_0 = \frac{1}{R_0} \left[ \frac{\gamma + \eta}{R_1} - \left( 1 + A_0 \right) \right] , \qquad f_1 = \frac{1}{R_1} \left[ \frac{\gamma - \eta}{R_0} - \left( 1 + A_1 \right) \right] .
\tag{6.83}
$$

基于这条路线的代表性数值结果同样出自 Sammartino 与 Pomraning (1991)，细节书内从略，只记两条总体特征。$$\mathbf{R}_0$$ 与 $$\mathbf{R}_1$$ 平行时一切算例 $$f_i > 0$$，$$\mathbf{f}_i$$ 与 $$\mathbf{R}_i$$ 平行；反平行时某些参数组合下 $$f_i$$ 为负，$$\mathbf{f}_i$$ 与 $$\mathbf{R}_i$$ 可以反向，扩散系数可以为负。全部算例满足 $$\lvert f_i \rvert \leq 1$$。限界性质的形式证明始终没有做出，书内明言相信它成立，数值证据充分。

收拢本节的结论。1981 年的拟设（Levermore 与 Pomraning, 1981）在非随机情形给出经典输运方程的通量限界扩散近似，辐射输运是其特例，这套理论在实践中已经证明很有用。本节把同一拟设用于二元马尔可夫混合的输运模型，得到两条耦合的非线性扩散方程，分析在完全一般的几何下进行，显式结果给在一维。遗留问题书内开列了若干。限界性质的证明仍属空白，值得做。一维以外的显式构造需要更高效的代数程序。负扩散系数的定性效应有待研究，相关工作里它并不惹祸，第四篇 Eq. (4.133)（第四篇）那条弱梯度标度的扩散近似同样遇到负系数（Malvagi, Levermore 与 Pomraning, 1989, 1991），而且负系数是扩散近似性态良好所必需的，正是它们使 2 乘 2 的扩散系数矩阵正定，这是稳健扩散理论的条件。初始与边界条件本节没有处理，非随机情形的相应处理（Pomraning, 1988a; Sanchez 与 Pomraning, 1991）概念上可以直接推广，边界层分析可能需要 Chandrasekhar H 函数（Chandrasekhar, 1960）的 2 乘 2 矩阵推广。可推广的方向还有几处，更一般的散射过程，允许各向异性与能量交换，非随机情形已由 Pomraning (1983, 1984) 做过；源 $$S_i$$ 与马尔可夫转移函数 $$\lambda_i$$ 的各向异性；拟设本身 Eqs. (6.12) 与 (6.16) 的推广，非随机情形晚近已有建议（Pomraning, 1991a; Sanchez 与 Pomraning, 1991），能否成功用于二元随机马尔可夫混合留作将来。

限界因子修补的是体相内部扩散定律的形状，两相交界处强度如何连接是另一件事，下一节转向界面强度。

## 三、界面强度

第四篇讲过主方程模型的另一种身份，它是一条精确的平衡方程外加一个闭合，闭合把界面处受限的系综平均强度换成以点处于流体内部为条件的平均强度，全部近似只有这一处。6.3 节的任务就是换掉这一处近似，为此先要弄清材料界面上强度的系综平均为什么需要单独处理。二元混合的系综平均强度按份额分解为

$$
\langle \psi \rangle = p_0 \psi_0 + p_1 \psi_1 ,
\tag{6.84}
$$

$$p_i$$ 是位置 $$\mathbf{r}$$ 于时刻 $$t$$ 处在流体 $$i$$ 中的概率，$$\psi_i$$ 是以此为条件的系综平均强度。在相干各向同性散射的限制下，$$\psi_i$$ 满足的两组耦合输运方程即本篇 Eqs. (6.2) 与 (6.3)，书内把它们合并成一个带指标的表达式，

$$
\frac{1}{v} \frac{\partial \left( p_i \psi_i \right)}{\partial t} + \boldsymbol{\Omega} \cdot \nabla \left( p_i \psi_i \right) + \sigma_i p_i \psi_i = \frac{\sigma_{si}}{4 \pi} \int_{4 \pi} d \Omega' \, p_i \psi_i \left( \Omega' \right) + p_i S_i + \frac{p_j \psi_j}{\lambda_j} - \frac{p_i \psi_i}{\lambda_i} , \qquad i , j = 0 , 1 , \quad j \ne i ,
\tag{6.85}
$$

书内为 Eq. (6.85) 清点了五条推导路线，平滑法（Pomraning, 1986; Levermore 等, 1986）、Liouville 主方程（Levermore, Pomraning 与 Wong, 1989; Vanderhaegen, 1986）、粒子轨迹不相关假定（Sahni, 1989a）、反应堆噪声技术（Sahni, 1989b）与粒子平衡论证（Adams, Larsen 与 Pomraning, 1989）。已知它在无散射且与时间无关时精确，一般情形只是一个唯象模型。五条路线里粒子平衡论证独有一层结构，其余四条从出发点就带入近似，它却先推出一条精确的平衡方程，再补上唯一一步闭合，改进的余地因此留在这条路线里，原则上只需换一个更准的闭合。

得到 Eq. (6.85) 的那步闭合把界面处受限的系综平均强度等同于非界面条件的平均 $$\psi_i$$（Eq. (4.66)，第四篇），无时间依赖、无散射时精确，一般而言是低阶的。本节为界面强度建立更准的模型，先把那条精确平衡方程按纯代数的方式重推一遍，再依同样的代数为界面强度本身导出一条平衡型方程，闭合在新方程里做，旧精确方程原样保留。为压缩代数，推导全程设统计平稳，两种流体的空间分布在任何实现里都不随时间变化，$$p_i$$ 与时间无关。这套新模型在马尔可夫统计下保持全部已知的极限行为，本节末尾逐条核验。

推导从底层方程开始，对每个统计实现都成立的随机输运方程为

$$
\frac{1}{v} \frac{\partial \psi (\boldsymbol{\Omega})}{\partial t} + \boldsymbol{\Omega} \cdot \nabla \psi (\boldsymbol{\Omega}) + \sigma \psi (\boldsymbol{\Omega}) = \frac{\sigma_s}{4 \pi} \int_{4 \pi} d \Omega' \, \psi \left( \Omega' \right) + S (\boldsymbol{\Omega}) .
\tag{6.86}
$$

介质由两种互不相溶的流体组成。在介质内取体积 $$V$$，对每个实现取同一体积，$$V$$ 内一般同时有两种流体的包（packet），记内部界面全体的集合为 $$\Gamma$$，界面上每点配单位法向量 $$\mathbf{n}_i$$，指向流体 $$i$$ 的外部，显然有

$$
\mathbf{n}_j = - \mathbf{n}_i , \qquad j \ne i .
\tag{6.87}
$$

对给定方向 $$\boldsymbol{\Omega}$$ 把 $$\Gamma$$ 分成两块，$$\bar{\Gamma}_i$$ 是满足 $$\boldsymbol{\Omega} \cdot \mathbf{n}_i > 0$$ 的部分，由 Eq. (6.87)，$$\bar{\Gamma}_j$$ 是满足 $$\boldsymbol{\Omega} \cdot \mathbf{n}_i < 0$$ 的部分。引入特征函数（characteristic function）

$$
\theta_i (\mathbf{r}) = \left\{ \begin{array}{ll} 1 , & \mathbf{r} \text{ in fluid } i \\ 0 , & \text{otherwise} . \end{array} \right.
\tag{6.88}
$$

平稳统计下 $$\theta_i$$ 与时间无关。用 $$\theta_i$$ 乘 Eq. (6.86)，乘积只在流体 $$i$$ 内非零，截面随之换成材料 $$i$$ 的值，输运项里的乘积求导多出一项，

$$
\frac{1}{v} \frac{\partial \left( \theta_i \psi \right)}{\partial t} + \boldsymbol{\Omega} \cdot \nabla \left( \theta_i \psi \right) + \sigma_i \theta_i \psi = \frac{\sigma_{si}}{4 \pi} \int_{4 \pi} d \Omega' \, \theta_i \psi \left( \Omega' \right) + \theta_i S_i + \left( \boldsymbol{\Omega} \cdot \nabla \theta_i \right) \psi .
\tag{6.89}
$$

$$\theta_i$$ 取值零或一，只在界面处跳变，其空间导数除界面外处处为零，在界面处为 Dirac $$\delta$$ 函数。取 $$s$$ 为沿 $$\boldsymbol{\Omega}$$ 方向的空间坐标，$$s_*$$ 为其在界面上的取值，界面附近有

$$
\nabla \theta_i = - \mathbf{n}_i \delta (s - s_*) ,
\tag{6.90}
$$

代回 Eq. (6.89) 得

$$
\frac{1}{v} \frac{\partial \left( \theta_i \psi \right)}{\partial t} + \boldsymbol{\Omega} \cdot \nabla \left( \theta_i \psi \right) + \sigma_i \theta_i \psi = \frac{\sigma_{si}}{4 \pi} \int_{4 \pi} d \Omega' \, \theta_i \psi \left( \Omega' \right) + \theta_i S_i - \sum_{s_*} \left( \boldsymbol{\Omega} \cdot \mathbf{n}_i \right) \psi \, \delta (s - s_*) ,
\tag{6.91}
$$

求和跑遍 $$V$$ 内所有界面点。末项是界面条件的数学化身，界面的存在只通过这一项进入逐实现的方程，后面平均理论里的一切界面效应都从这里长出来。

对 $$V$$ 积分，

$$
\int_V d \mathbf{r} \left[ \frac{1}{v} \frac{\partial \left( \theta_i \psi \right)}{\partial t} + \boldsymbol{\Omega} \cdot \nabla \left( \theta_i \psi \right) + \sigma_i \theta_i \psi \right] = \int_V d \mathbf{r} \left[ \frac{\sigma_{si}}{4 \pi} \int_{4 \pi} d \Omega' \, \theta_i \psi \left( \Omega' \right) + \theta_i S_i \right] - \int_{\Gamma} d s \left( \boldsymbol{\Omega} \cdot \mathbf{n}_i \right) \psi ,
\tag{6.92}
$$

用 Eq. (6.87) 把界面项按 $$\bar{\Gamma}_i$$ 与 $$\bar{\Gamma}_j$$ 分解，

$$
\int_V d \mathbf{r} \left[ \frac{1}{v} \frac{\partial \left( \theta_i \psi \right)}{\partial t} + \boldsymbol{\Omega} \cdot \nabla \left( \theta_i \psi \right) + \sigma_i \theta_i \psi \right] = \int_V d \mathbf{r} \left[ \frac{\sigma_{si}}{4 \pi} \int_{4 \pi} d \Omega' \, \theta_i \psi \left( \Omega' \right) + \theta_i S_i \right] + \int_{\bar{\Gamma}_j} d s \left( \boldsymbol{\Omega} \cdot \mathbf{n}_j \right) \psi - \int_{\bar{\Gamma}_i} d s \left( \boldsymbol{\Omega} \cdot \mathbf{n}_i \right) \psi .
\tag{6.93}
$$

Eq. (6.93) 对任意给定的实现成立，下一步做系综平均。体积 $$V$$ 对所有实现相同，平均算符可以穿过体积分，穿不过面积分，界面 $$\Gamma$$ 本身随实现变动，面积分只能留在系综平均号内，

$$
\int_V d \mathbf{r} \left[ \frac{1}{v} \frac{\partial \left( p_i \psi_i \right)}{\partial t} + \boldsymbol{\Omega} \cdot \nabla \left( p_i \psi_i \right) + \sigma_i p_i \psi_i \right] = \int_V d \mathbf{r} \left[ \frac{\sigma_{si}}{4 \pi} \int_{4 \pi} d \Omega' \, p_i \psi_i \left( \Omega' \right) + p_i S_i \right] + \left\langle \int_{\bar{\Gamma}_j} d s \left( \boldsymbol{\Omega} \cdot \mathbf{n}_j \right) \psi \right\rangle - \left\langle \int_{\bar{\Gamma}_i} d s \left( \boldsymbol{\Omega} \cdot \mathbf{n}_i \right) \psi \right\rangle ,
\tag{6.94}
$$

其中定义了

$$
p_i = \langle \theta_i \rangle , \qquad \psi_i = \frac{\langle \theta_i \psi \rangle}{\langle \theta_i \rangle} .
\tag{6.95}
$$

$$p_i$$ 就是流体 $$i$$ 出现的概率，$$\psi_i$$ 是以它为条件的系综平均强度。这一步是全节结构上的关键，平均算符穿不过面积分，界面处的平均强度注定要作为独立对象进入理论。令 $$V \rightarrow 0$$，体积分收缩为被积函数，面积分不收缩，得

$$
\frac{1}{v} \frac{\partial \left( p_i \psi_i \right)}{\partial t} + \boldsymbol{\Omega} \cdot \nabla \left( p_i \psi_i \right) + \sigma_i p_i \psi_i = \frac{\sigma_{si}}{4 \pi} \int_{4 \pi} d \Omega' \, p_i \psi_i \left( \Omega' \right) + p_i S_i + \bar{A}_j - \bar{A}_i ,
\tag{6.96}
$$

耦合项定义为

$$
\bar{A}_i = \lim_{V \rightarrow 0} \left[ \frac{1}{V} \left\langle \psi \int_{\bar{\Gamma}_i} d s \left( \boldsymbol{\Omega} \cdot \mathbf{n}_i \right) \right\rangle \right] .
\tag{6.97}
$$

两项的物理身份清楚，$$- \bar{A}_i$$ 是粒子穿过 $$\bar{\Gamma}_i$$ 离开流体 $$i$$ 造成的损失，$$\bar{A}_j$$ 是粒子穿过 $$\bar{\Gamma}_j$$ 离开流体 $$j$$ 进入流体 $$i$$ 造成的增益，体方程之间全部的界面信息都集中在这两项。Eq. (6.96) 对 $$i = 0 , 1$$ 成立。

接着把耦合项拆成强度与面积两个因子，

$$
\bar{A}_i = \bar{\psi}_i \lim_{V \rightarrow 0} \left[ \frac{1}{V} \left\langle \int_{\bar{\Gamma}_i} d s \left( \boldsymbol{\Omega} \cdot \mathbf{n}_i \right) \right\rangle \right] ,
\tag{6.98}
$$

$$
\bar{\psi}_i = \lim_{V \rightarrow 0} \left[ \frac{\left\langle \psi \int_{\bar{\Gamma}_i} d s \left( \boldsymbol{\Omega} \cdot \mathbf{n}_i \right) \right\rangle}{\left\langle \int_{\bar{\Gamma}_i} d s \left( \boldsymbol{\Omega} \cdot \mathbf{n}_i \right) \right\rangle} \right] .
\tag{6.99}
$$

$$V \rightarrow 0$$ 时 $$\bar{\Gamma}_i$$ 收缩成小面片，近乎平面，$$\boldsymbol{\Omega} \cdot \mathbf{n}_i$$ 在其上为常数，可以提到积分之外。系综平均本对全部实现进行，微元体积里只有极少数实现含界面，对平均有贡献的只有这些实现，据此引入受限系综平均（restricted ensemble average）$$\langle \cdot \rangle'$$，撇号表示只对在 $$V$$ 内也就是位置 $$\mathbf{r}$$ 处含界面的实现平均，Eq. (6.99) 改写为

$$
\bar{\psi}_i = \lim_{V \rightarrow 0} \left[ \frac{\left\langle \psi \left( \boldsymbol{\Omega} \cdot \mathbf{n}_i \right) \int_{\bar{\Gamma}_i} d s \right\rangle'}{\left\langle \left( \boldsymbol{\Omega} \cdot \mathbf{n}_i \right) \int_{\bar{\Gamma}_i} d s \right\rangle'} \right] .
\tag{6.100}
$$

取 $$V$$ 为以 $$\mathbf{r}$$ 为球心、半径 $$\epsilon$$ 的球，$$\bar{\Gamma}_i$$ 成为半径 $$\epsilon$$ 的圆盘，对每个实现

$$
\int_{\bar{\Gamma}_i} d s = \pi \epsilon^2 ,
\tag{6.101}
$$

Eq. (6.100) 化为

$$
\bar{\psi}_i = \frac{\left\langle \left( \boldsymbol{\Omega} \cdot \mathbf{n}_i \right) \psi \right\rangle_{\boldsymbol{\Omega} \cdot \mathbf{n}_i > 0}^{\prime}}{\left\langle \boldsymbol{\Omega} \cdot \mathbf{n}_i \right\rangle_{\boldsymbol{\Omega} \cdot \mathbf{n}_i > 0}^{\prime}} .
\tag{6.102}
$$

再强调一遍记号，$$\langle \cdot \rangle'$$ 只对在 $$\mathbf{r}$$ 处含界面的实现平均，下标 $$\boldsymbol{\Omega} \cdot \mathbf{n}_i > 0$$ 把平均进一步限制在粒子沿 $$\boldsymbol{\Omega}$$ 从流体 $$i$$ 进入流体 $$j$$ 的界面上。权重取 $$\boldsymbol{\Omega} \cdot \mathbf{n}_i$$，所以 $$\bar{\psi}_i$$ 是通量加权的界面条件平均强度，这就是界面强度（interface intensity）一词的来历。分层平面几何（layered planar geometry）或杆几何里 $$\boldsymbol{\Omega} \cdot \mathbf{n}_i$$ 对所有实现同值，Eq. (6.102) 退化为

$$
\bar{\psi}_i = \langle \psi \rangle_{\boldsymbol{\Omega} \cdot \mathbf{n}_i > 0}^{\prime} .
\tag{6.103}
$$

剩下 Eq. (6.98) 方括号里的面积因子，据此定义 $$\bar{\lambda}_i$$，

$$
\frac{p_i}{\bar{\lambda}_i} = \lim_{V \rightarrow 0} \left[ \frac{1}{V} \left\langle \int_{\bar{\Gamma}_i} d s \left( \boldsymbol{\Omega} \cdot \mathbf{n}_i \right) \right\rangle \right] ,
\tag{6.104}
$$

于是

$$
\bar{A}_i = \frac{p_i \bar{\psi}_i}{\bar{\lambda}_i} ,
\tag{6.105}
$$

精确平衡方程取得最终形态

$$
\frac{1}{v} \frac{\partial \left( p_i \psi_i \right)}{\partial t} + \boldsymbol{\Omega} \cdot \nabla \left( p_i \psi_i \right) + \sigma_i p_i \psi_i = \frac{\sigma_{si}}{4 \pi} \int_{4 \pi} d \Omega' \, p_i \psi_i \left( \Omega' \right) + p_i S_i + \frac{p_j \bar{\psi}_j}{\bar{\lambda}_j} - \frac{p_i \bar{\psi}_i}{\bar{\lambda}_i} , \qquad j \ne i .
\tag{6.106}
$$

Eq. (6.106) 对任何平稳统计精确，得失项的形式与旧模型相同，差别只在把体强度换成了界面强度。它目前不可计算，未知量同时含界面强度 $$\bar{\psi}_i$$ 与体强度 $$\psi_i$$，方程组不封闭。

早先的工作（Adams, Larsen 与 Pomraning, 1989）借用双曲方程数值分析里迎风格式（upwind differencing）的类比提出闭合

$$
\bar{\psi}_i = \psi_i ,
\tag{6.107}
$$

代回后 Eq. (6.106) 还原为旧模型 Eq. (6.85)，条件是把 $$\bar{\lambda}_i$$ 认同为马尔可夫转移长度 $$\lambda_i$$。这个闭合对时间无关、纯吸收即 $$\sigma_{si} = 0$$、马尔可夫统计的混合精确，原因可以说清楚，无散射定常情形任意一点的解只依赖该点到系统边界与到各源点的光学厚度（optical depth），马尔可夫统计下两点之间的平均光学厚度不因其中一点取在界面上或随机取在某种材料内而不同，参见第二篇，界面平均与体平均自然重合。本节稍后证明马尔可夫统计下 Eq. (6.104) 定义的 $$\bar{\lambda}_i$$ 确实等于 $$\lambda_i$$。

继续给 $$\bar{\lambda}_i$$ 找物理身份。均匀统计即 $$p_i$$ 与 $$\bar{\lambda}_i$$ 与位置无关时，可以证明它是流体 $$i$$ 的包在方向 $$\boldsymbol{\Omega}$$ 上的平均弦长，这个认定第四章已有（Eq. (4.74)，第四篇），这里的论证更直白。记 Eq. (6.104) 右端为 $$T$$，

$$
T = \lim_{V \rightarrow 0} \left[ \left\langle \int_{\bar{\Gamma}_i} d s \left( \frac{\boldsymbol{\Omega} \cdot \mathbf{n}_i}{V} \right) \right\rangle \right] ,
\tag{6.108}
$$

取 $$V$$ 为厚 $$d x$$、横截面积 $$d A$$ 的微元，$$x$$ 沿 $$\boldsymbol{\Omega}$$ 方向。对平均有贡献的实现只有 $$V$$ 套住一个界面且 $$- \boldsymbol{\Omega}$$ 一侧为流体 $$i$$ 的那些，此时几何给出

$$
d A = \left( \boldsymbol{\Omega} \cdot \mathbf{n}_i \right) d s ,
\tag{6.109}
$$

$$
V = d A \, d x = \left( \boldsymbol{\Omega} \cdot \mathbf{n}_i \right) d s \, d x .
\tag{6.110}
$$

于是 Eq. (6.108) 成为

$$
T = \left\langle \int_{\bar{\Gamma}_i} \frac{d A}{V} \right\rangle ,
\tag{6.111}
$$

对有贡献的实现还有

$$
\int_{\bar{\Gamma}_i} \frac{d A}{V} = \frac{1}{d x} ,
\tag{6.112}
$$

完成平均需乘上发生的概率，

$$
T = \frac{P}{d x} ,
\tag{6.113}
$$

$$P$$ 是随机放到 $$x$$ 轴上的体积元 $$V$$ 套住一个 $$\boldsymbol{\Omega} \cdot \mathbf{n}_i > 0$$ 界面的概率。设均匀统计下流体 $$i$$ 的包在方向 $$\boldsymbol{\Omega}$$ 上的平均弦长为 $$\Lambda_i$$，沿 $$\boldsymbol{\Omega}$$ 每走过一段平均长度 $$\Lambda_i + \Lambda_j$$ 就遇到一次离开流体 $$i$$ 的界面，故

$$
P = \frac{d x}{\Lambda_i + \Lambda_j} ,
\tag{6.114}
$$

均匀统计下任意一点处在流体 $$i$$ 中的概率为

$$
p_i = \frac{\Lambda_i}{\Lambda_i + \Lambda_j} .
\tag{6.115}
$$

联立 Eqs. (6.113) 至 (6.115) 得

$$
T = \frac{p_i}{\Lambda_i} ,
\tag{6.116}
$$

与定义 Eq. (6.108) 对比重写为

$$
\frac{p_i}{\Lambda_i} = \lim_{V \rightarrow 0} \left[ \frac{1}{V} \left\langle \int_{\bar{\Gamma}_i} d s \left( \boldsymbol{\Omega} \cdot \mathbf{n}_i \right) \right\rangle \right] .
\tag{6.117}
$$

比较 Eqs. (6.104) 与 (6.117)，

$$
\bar{\lambda}_i = \Lambda_i .
\tag{6.118}
$$

均匀统计下 Eq. (6.106) 里的 $$\bar{\lambda}_i$$ 就是方向 $$\boldsymbol{\Omega}$$ 上的平均弦长，这一结论对任意均匀统计成立，不限于马尔可夫统计。

马尔可夫统计另有结论。一般非均匀马尔可夫统计即 $$p_i$$ 与 $$\bar{\lambda}_i$$ 依赖位置时，容易论证 $$\bar{\lambda}_i$$ 就是 Eq. (2.64)（第二篇）定义的马尔可夫转移长度 $$\lambda_i$$。论证分两步，其一，Eq. (6.106) 加闭合 Eq. (6.107) 对无时间依赖、无散射的马尔可夫混合精确，前提是 $$\bar{\lambda}_i$$ 取为转移长度（Pomraning, Levermore 与 Wong, 1989; Vanderhaegen, 1986）；其二，Eq. (6.104) 对 $$\bar{\lambda}_i$$ 的定义只用到统计本身，与输运过程是否含时间依赖、是否含散射无关。既然在这个受限情形它必须等于 $$\lambda_i$$，它在一切情形都等于 $$\lambda_i$$，马尔可夫统计不论均匀与否。

现在推第二条平衡型方程，闭合放在它里面做，旧精确方程原样保留，两组方程合成新的二元随机混合输运模型。想法是把每种流体的包切成更小的子包，专盯贴着界面的那一层。对给定方向 $$\boldsymbol{\Omega}$$，找出穿过流体 $$i$$ 各包的所有弦，每根弦等分成 $$N$$ 段，取粒子沿 $$\boldsymbol{\Omega}$$ 在流体 $$i$$ 中走完之前看到的最后一段即出射段，把所有弦上定义出射段的点连成一张人为曲面，它与流体 $$i$$、$$j$$ 之间的真实界面一起围出一个子包，称为流体 $$i$$ 的出射包（outgoing packet）。出射包的形状与取向一般依赖 $$\boldsymbol{\Omega}$$，$$N$$ 暂时任意，适当时候令 $$N \rightarrow \infty$$，出射包无限贴近界面并与之近乎平行。记 $$\mathbf{m}_i$$ 为出射包表面上指向外部的单位法向量，$$\hat{\Gamma}_i$$ 为满足 $$\boldsymbol{\Omega} \cdot \mathbf{m}_i > 0$$ 的部分，$$\tilde{\Gamma}_i$$ 为其余满足 $$\boldsymbol{\Omega} \cdot \mathbf{m}_i < 0$$ 的部分。$$\hat{\Gamma}_i$$ 必与 $$\bar{\Gamma}_i$$ 有公共部分，平板与球这类简单形状里二者相同，复杂形状未必，推导不假定它们相同。

对出射包立方程，定义特征函数

$$
\eta_i (\mathbf{r} , \boldsymbol{\Omega}) = \left\{ \begin{array}{ll} 1 , & \mathbf{r} \text{ in an outgoing packet of fluid } i \\ 0 , & \text{otherwise} . \end{array} \right.
\tag{6.119}
$$

重复与前面完全相同的四步手续，用 $$\eta_i$$ 乘 Eq. (6.86)，对 $$V$$ 积分，系综平均，取 $$V \rightarrow 0$$，省去代数细节，得精确的平衡型方程

$$
\frac{1}{v} \frac{\partial \left( q_i \dot{\psi}_i \right)}{\partial t} + \boldsymbol{\Omega} \cdot \nabla \left( q_i \dot{\psi}_i \right) + \sigma_i q_i \dot{\psi}_i = \frac{\sigma_{si}}{4 \pi} \int_{4 \pi} d \Omega' \, q_i (\boldsymbol{\Omega}) \bar{\psi}_i \left( \boldsymbol{\Omega} , \boldsymbol{\Omega}' \right) + q_i S_i + N q_i \left( \frac{\tilde{\psi}_i}{\tilde{\lambda}_i} - \frac{\hat{\psi}_i}{\hat{\lambda}_i} \right) .
\tag{6.120}
$$

其后的五个定义依次为

$$
q_i (\boldsymbol{\Omega}) = \langle \eta_i (\boldsymbol{\Omega}) \rangle ,
\tag{6.121}
$$

$$
\dot{\psi}_i (\boldsymbol{\Omega}) = \frac{\langle \eta_i (\boldsymbol{\Omega}) \psi (\boldsymbol{\Omega}) \rangle}{\langle \eta_i (\boldsymbol{\Omega}) \rangle} ,
\tag{6.122}
$$

$$
\bar{\psi}_i \left( \boldsymbol{\Omega} , \boldsymbol{\Omega}' \right) = \frac{\langle \eta_i (\boldsymbol{\Omega}) \psi (\boldsymbol{\Omega}') \rangle}{\langle \eta_i (\boldsymbol{\Omega}) \rangle} ,
\tag{6.123}
$$

$$
\tilde{\psi}_i (\boldsymbol{\Omega}) = \lim_{V \rightarrow 0} \left[ \frac{\left\langle \psi \int_{\tilde{\Gamma}_i} d s \left( \boldsymbol{\Omega} \cdot \mathbf{m}_i \right) \right\rangle}{\left\langle \int_{\tilde{\Gamma}_i} d s \left( \boldsymbol{\Omega} \cdot \mathbf{m}_i \right) \right\rangle} \right] ,
\tag{6.124}
$$

$$
\hat{\psi}_i (\boldsymbol{\Omega}) = \lim_{V \rightarrow 0} \left[ \frac{\left\langle \psi \int_{\hat{\Gamma}_i} d s \left( \boldsymbol{\Omega} \cdot \mathbf{m}_i \right) \right\rangle}{\left\langle \int_{\hat{\Gamma}_i} d s \left( \boldsymbol{\Omega} \cdot \mathbf{m}_i \right) \right\rangle} \right] .
\tag{6.125}
$$

$$q_i (\boldsymbol{\Omega})$$ 是出射包出现在 $$\mathbf{r}$$ 处的概率。很容易想当然令 $$q_i = p_i / N$$，但可以构造出它不成立的统计，均匀统计下它成立，

$$
q_i = \frac{p_i}{N} = \frac{\Lambda_i}{N \left( \Lambda_i + \Lambda_j \right)} ,
\tag{6.126}
$$

非均匀马尔可夫统计下它多半也成立，书内明言没有证明。Eqs. (6.122) 与 (6.123) 是体类平均，条件为点 $$\mathbf{r}$$ 落在流体 $$i$$ 的出射包内，其中 Eq. (6.123) 带两个方向变量，是给定粒子方向 $$\boldsymbol{\Omega}$$ 后按散射出射方向 $$\boldsymbol{\Omega}'$$ 分开平均的量，散射源用它表达恰好精确，恒等式 $$\langle \eta_i (\boldsymbol{\Omega}) \psi (\boldsymbol{\Omega}') \rangle = q_i (\boldsymbol{\Omega}) \bar{\psi}_i (\boldsymbol{\Omega} , \boldsymbol{\Omega}')$$ 成立。Eqs. (6.124) 与 (6.125) 定义界面系综平均强度，$$\tilde{\psi}_i$$ 取在入流面 $$\tilde{\Gamma}_i$$ 上，$$\hat{\psi}_i$$ 取在出流面 $$\hat{\Gamma}_i$$ 上。仿照 Eqs. (6.99) 与 (6.102) 的手续改写为

$$
\tilde{\psi}_i = \frac{\left\langle \left( \boldsymbol{\Omega} \cdot \mathbf{m}_i \right) \psi \right\rangle_{\boldsymbol{\Omega} \cdot \mathbf{m}_i < 0}^{\prime}}{\left\langle \boldsymbol{\Omega} \cdot \mathbf{m}_i \right\rangle_{\boldsymbol{\Omega} \cdot \mathbf{m}_i < 0}^{\prime}} ,
\tag{6.127}
$$

$$
\hat{\psi}_i = \frac{\left\langle \left( \boldsymbol{\Omega} \cdot \mathbf{m}_i \right) \psi \right\rangle_{\boldsymbol{\Omega} \cdot \mathbf{m}_i > 0}^{\prime}}{\left\langle \boldsymbol{\Omega} \cdot \mathbf{m}_i \right\rangle_{\boldsymbol{\Omega} \cdot \mathbf{m}_i > 0}^{\prime}} ,
\tag{6.128}
$$

记号含义照旧。分层平面或杆几何里仿照 Eq. (6.103) 再简化，

$$
\tilde{\psi}_i = \langle \psi \rangle_{\boldsymbol{\Omega} \cdot \mathbf{m}_i < 0}^{\prime} , \qquad \hat{\psi}_i = \langle \psi \rangle_{\boldsymbol{\Omega} \cdot \mathbf{m}_i > 0}^{\prime} .
\tag{6.129}
$$

平面或杆几何里出流面 $$\hat{\Gamma}_i$$ 与 $$\bar{\Gamma}_i$$ 重合，此时有等式

$$
\hat{\psi}_i = \bar{\psi}_i .
\tag{6.130}
$$

Eq. (6.120) 里的 $$\tilde{\lambda}_i$$ 与 $$\hat{\lambda}_i$$ 仿照 Eq. (6.104) 定义，

$$
\frac{N q_i}{\tilde{\lambda}_i} = \lim_{V \rightarrow 0} \left[ \frac{1}{V} \left\langle \int_{\tilde{\Gamma}_i} d s \, \lvert \boldsymbol{\Omega} \cdot \mathbf{m}_i \rvert \right\rangle \right] ,
\tag{6.131}
$$

$$
\frac{N q_i}{\hat{\lambda}_i} = \lim_{V \rightarrow 0} \left[ \frac{1}{V} \left\langle \int_{\hat{\Gamma}_i} d s \left( \boldsymbol{\Omega} \cdot \mathbf{m}_i \right) \right\rangle \right] ,
\tag{6.132}
$$

Eq. (6.131) 取绝对值是因为入流面上 $$\boldsymbol{\Omega} \cdot \mathbf{m}_i < 0$$。前面证明过均匀统计下 Eq. (6.104) 的 $$\bar{\lambda}_i$$ 等于平均弦长，同样的论证用于 $$\tilde{\lambda}_i$$ 与 $$\hat{\lambda}_i$$，得

$$
\bar{\lambda}_i = \tilde{\lambda}_i = \hat{\lambda}_i = \Lambda_i .
\tag{6.133}
$$

Eq. (6.120) 连同其后全部定义对出射包精确，是本节第二条未经近似的精确关系。现在取 $$N \rightarrow \infty$$ 并在这个极限里引入闭合。极限下出射包是贴着 $$\bar{\Gamma}_i$$ 的无限薄层，两张面 $$\tilde{\Gamma}_i$$ 与 $$\hat{\Gamma}_i$$ 与 $$\bar{\Gamma}_i$$ 基本重合，故设

$$
\tilde{\lambda}_i = \hat{\lambda}_i = \bar{\lambda}_i ,
\tag{6.134}
$$

再由同样的理由，$$\hat{\psi}_i$$、$$\dot{\psi}_i$$ 与 $$\bar{\psi}_i$$ 是同一点即界面处的平均，

$$
\hat{\psi}_i = \dot{\psi}_i = \bar{\psi}_i ,
\tag{6.135}
$$

这两步连同其前的极限论证都是精确的，近似尚未开始。代入 Eq. (6.120) 得

$$
\frac{1}{v} \frac{\partial \left( q_i \bar{\psi}_i \right)}{\partial t} + \boldsymbol{\Omega} \cdot \nabla \left( q_i \bar{\psi}_i \right) + \sigma_i q_i \bar{\psi}_i = \frac{\sigma_{si}}{4 \pi} \int_{4 \pi} d \Omega' \, q_i (\boldsymbol{\Omega}) \bar{\psi}_i \left( \boldsymbol{\Omega} , \boldsymbol{\Omega}' \right) + q_i S_i + \left( \frac{N q_i}{\bar{\lambda}_i} \right) \left( \tilde{\psi}_i - \bar{\psi}_i \right) .
\tag{6.136}
$$

$$N \rightarrow \infty$$ 时 $$q_i \rightarrow 0$$，但 Eq. (6.136) 对 $$q_i$$ 齐次，不成为困难，乘以 $$N$$ 后乘积 $$N q_i$$ 在极限下应有界。

下一处闭合是全节唯一的实质近似，把 $$q_i \tilde{\psi}_i / \bar{\lambda}_i$$ 写成对应界面量的加权线性组合，

$$
\frac{q_i \tilde{\psi}_i}{\bar{\lambda}_i} = \left( \frac{N - 1}{N} \right) \left( \frac{q_i \bar{\psi}_i}{\bar{\lambda}_i} \right) + \left( \frac{1}{N} \right) \left( \frac{q_j \bar{\psi}_j}{\bar{\lambda}_j} \right) ,
\tag{6.137}
$$

权重的几何依据是 $$\tilde{\Gamma}_i$$ 到 $$\bar{\Gamma}_i$$ 与 $$\bar{\Gamma}_j$$ 的距离，出射包的入流面贴着自己的界面，来自流体 $$i$$ 内部的贡献占绝对多数，混入少量对方界面的贡献。这个特定形式的动机是让模型在时间无关、纯吸收的马尔可夫混合里严格精确，本节后面核验这一点。代入 Eq. (6.136)，

$$
\frac{1}{v} \frac{\partial \left( q_i \bar{\psi}_i \right)}{\partial t} + \boldsymbol{\Omega} \cdot \nabla \left( q_i \bar{\psi}_i \right) + \sigma_i q_i \bar{\psi}_i = \frac{\sigma_{si}}{4 \pi} \int_{4 \pi} d \Omega' \, q_i (\boldsymbol{\Omega}) \bar{\psi}_i \left( \boldsymbol{\Omega} , \boldsymbol{\Omega}' \right) + q_i S_i + \frac{q_j \bar{\psi}_j}{\bar{\lambda}_j} - \frac{q_i \bar{\psi}_i}{\bar{\lambda}_i} ,
\tag{6.138}
$$

无限整数 $$N$$ 从方程里消失。

最后处理散射项，即 $$\bar{\psi}_i (\boldsymbol{\Omega} , \boldsymbol{\Omega}')$$ 的闭合。取分层平面系统，$$z$$ 为垂直于平板的坐标，散射项记作 $$T$$，

$$
T \equiv \int_{4 \pi} d \Omega' \, q_i (\boldsymbol{\Omega}) \bar{\psi}_i \left( \boldsymbol{\Omega} , \boldsymbol{\Omega}' \right) = 2 \pi \int_{-1}^{1} d \mu' \, \langle \eta_i (\mu) \psi (\mu') \rangle ,
\tag{6.139}
$$

$$\mu = \boldsymbol{\Omega} \cdot \mathbf{k}$$，$$\mathbf{k}$$ 为沿 $$z$$ 轴的单位向量。按 $$\mu'$$ 的正负拆开，

$$
T = 2 \pi \int_{-1}^{0} d \mu' \, \langle \eta_i (\mu) \psi (\mu') \rangle + 2 \pi \int_{0}^{1} d \mu' \, \langle \eta_i (\mu) \psi (\mu') \rangle .
\tag{6.140}
$$

先看 $$\mu > 0$$。出射包无限贴近界面，包内 $$\mu' > 0$$ 的粒子就是正要离开流体 $$i$$ 进入流体 $$j$$ 的粒子，$$\mu' < 0$$ 的粒子就是正离开流体 $$j$$ 进入流体 $$i$$ 的粒子，不加近似可以改写为

$$
T = 2 \pi \int_{-1}^{0} d \mu' \, q_i \bar{\psi}_j \left( \mu' \right) + 2 \pi \int_{0}^{1} d \mu' \, q_i \bar{\psi}_i \left( \mu' \right) , \qquad \mu > 0 ,
\tag{6.141}
$$

同理 $$\mu < 0$$，

$$
T = 2 \pi \int_{-1}^{0} d \mu' \, q_i \bar{\psi}_i \left( \mu' \right) + 2 \pi \int_{0}^{1} d \mu' \, q_i \bar{\psi}_j \left( \mu' \right) , \qquad \mu < 0 .
\tag{6.142}
$$

用 Eqs. (6.141) 与 (6.142) 封闭平面几何下的 Eq. (6.138)，得界面强度的封闭方程组

$$
\frac{1}{v} \frac{\partial \left( q_i \bar{\psi}_i \right)}{\partial t} + \mu \frac{\partial \left( q_i \bar{\psi}_i \right)}{\partial z} + \sigma_i q_i \bar{\psi}_i = \frac{\sigma_{si}}{2} \int_{-1}^{0} d \mu' \, q_i \bar{\psi}_j \left( \mu' \right) + \frac{\sigma_{si}}{2} \int_{0}^{1} d \mu' \, q_i \bar{\psi}_i \left( \mu' \right) + q_i S_i + \frac{q_j \bar{\psi}_j}{\bar{\lambda}_j} - \frac{q_i \bar{\psi}_i}{\bar{\lambda}_i} , \qquad \mu > 0 ,
\tag{6.143}
$$

$$
\frac{1}{v} \frac{\partial \left( q_i \bar{\psi}_i \right)}{\partial t} + \mu \frac{\partial \left( q_i \bar{\psi}_i \right)}{\partial z} + \sigma_i q_i \bar{\psi}_i = \frac{\sigma_{si}}{2} \int_{-1}^{0} d \mu' \, q_i \bar{\psi}_i \left( \mu' \right) + \frac{\sigma_{si}}{2} \int_{0}^{1} d \mu' \, q_i \bar{\psi}_j \left( \mu' \right) + q_i S_i + \frac{q_j \bar{\psi}_j}{\bar{\lambda}_j} - \frac{q_i \bar{\psi}_i}{\bar{\lambda}_i} , \qquad \mu < 0 .
\tag{6.144}
$$

值得注意散射源里的交叉耦合，每条方程各从对方流体借半个角度区间的散射来源，粒子在界面两侧的角分布通过这一项显式相连。这步散射闭合在分层平面几何里精确，书内明言没有找到非平面几何里的对应物。

Eqs. (6.106), (6.143) 与 (6.144) 构成分层平面几何下二元随机混合输运的新模型。对每个方向 $$\mu$$，四个方程解四个未知量 $$\psi_i$$、$$\psi_j$$、$$\bar{\psi}_i$$、$$\bar{\psi}_j$$。界面强度的两条方程不含 $$\psi_i$$ 与 $$\psi_j$$，可以先按二乘二方程组独立解出，其结果作为已知驱动项进入体强度方程。书内强调，从精确的平衡型方程 Eq. (6.120) 走到近似模型 Eqs. (6.143) 与 (6.144)，引入的近似只有 Eq. (6.137) 一处，其余全部强度闭合都是精确的。限制也摆在那里，Eqs. (6.143) 与 (6.144) 只在分层平面几何下成立，一般非分层统计的散射项闭合当时没有策略。平面几何的独有性质是 $$q_i (\mu)$$ 在 $$- 1 \leq \mu < 0$$ 与 $$0 < \mu \leq 1$$ 两个半区间内都与 $$\mu$$ 无关，Eqs. (6.141) 与 (6.142) 的简单精确闭合靠的正是它。

转入一般非均匀马尔可夫统计。此时设 $$q_i = p_i / N$$，并把 $$\bar{\lambda}_i$$ 解释为马尔可夫转移长度 $$\lambda_i$$（Eq. (2.64)，第二篇）。马尔可夫统计下 $$p_i$$ 与 $$\bar{\lambda}_i$$ 满足的关系见 Eqs. (3.103) 与 (3.104)（第三篇），

$$
\frac{d p_i}{d s} = \frac{p_j}{\bar{\lambda}_j} - \frac{p_i}{\bar{\lambda}_i} , \qquad j \ne i ,
\tag{6.145}
$$

$$s$$ 为沿 $$\boldsymbol{\Omega}$$ 方向的空间坐标。在 Eqs. (6.143) 与 (6.144) 里令 $$q_i = p_i / N$$，

$$
\frac{1}{v} \frac{\partial \left( p_i \bar{\psi}_i \right)}{\partial t} + \mu \frac{\partial \left( p_i \bar{\psi}_i \right)}{\partial z} + \sigma_i p_i \bar{\psi}_i = \frac{\sigma_{si}}{2} \int_{-1}^{0} d \mu' \, p_i \bar{\psi}_j \left( \mu' \right) + \frac{\sigma_{si}}{2} \int_{0}^{1} d \mu' \, p_i \bar{\psi}_i \left( \mu' \right) + p_i S_i + \frac{p_j \bar{\psi}_j}{\bar{\lambda}_j} - \frac{p_i \bar{\psi}_i}{\bar{\lambda}_i} , \qquad \mu > 0 ,
\tag{6.146}
$$

$$
\frac{1}{v} \frac{\partial \left( p_i \bar{\psi}_i \right)}{\partial t} + \mu \frac{\partial \left( p_i \bar{\psi}_i \right)}{\partial z} + \sigma_i p_i \bar{\psi}_i = \frac{\sigma_{si}}{2} \int_{-1}^{0} d \mu' \, p_i \bar{\psi}_i \left( \mu' \right) + \frac{\sigma_{si}}{2} \int_{0}^{1} d \mu' \, p_i \bar{\psi}_j \left( \mu' \right) + p_i S_i + \frac{p_j \bar{\psi}_j}{\bar{\lambda}_j} - \frac{p_i \bar{\psi}_i}{\bar{\lambda}_i} , \qquad \mu < 0 .
\tag{6.147}
$$

它们与 Eq. (6.106) 的平面几何形态联用，后者为

$$
\frac{1}{v} \frac{\partial \left( p_i \psi_i \right)}{\partial t} + \mu \frac{\partial \left( p_i \psi_i \right)}{\partial z} + \sigma_i p_i \psi_i = \frac{\sigma_{si}}{2} \int_{-1}^{1} d \mu' \, p_i \psi_i \left( \mu' \right) + p_i S_i + \frac{p_j \bar{\psi}_j}{\bar{\lambda}_j} - \frac{p_i \bar{\psi}_i}{\bar{\lambda}_i} .
\tag{6.148}
$$

分层平面几何里 $$\bar{\lambda}_i$$ 依赖 $$\mu$$，

$$
\bar{\lambda}_i = \frac{\Lambda_i}{\lvert \mu \rvert} ,
\tag{6.149}
$$

$$\Lambda_i$$ 与 $$\mu$$ 无关，此式来自沿 $$\boldsymbol{\Omega}$$ 的微分 $$d s$$ 与垂直于平板的微分 $$d z$$ 相差一个余弦因子 $$\lvert \mu \rvert$$。

书内随后逐条核验 Eqs. (6.146) 至 (6.148) 保持系综平均强度 $$\langle \psi \rangle$$ 的全部已知极限。第一条是一致性检查，把 Eq. (6.148) 按指标相加并用 Eq. (6.84)，

$$
\frac{1}{v} \frac{\partial \langle \psi \rangle}{\partial t} + \mu \frac{\partial \langle \psi \rangle}{\partial z} + \langle \sigma \psi \rangle = \frac{1}{2} \int_{-1}^{1} d \mu' \, \langle \sigma_s \psi (\mu') \rangle + \langle S \rangle ,
\tag{6.150}
$$

这正是平面几何下 Eq. (6.86) 的直接系综平均，任何随机输运模型至少要做到这一步。

时间无关且无散射的情形，逐项查看可知 Eqs. (6.146) 至 (6.148) 有公共解

$$
\bar{\psi}_i = \psi_i ,
\tag{6.151}
$$

且该解满足

$$
\mu \frac{\partial \left( p_i \psi_i \right)}{\partial z} + \sigma_i p_i \psi_i = p_i S_i + \frac{p_j \psi_j}{\bar{\lambda}_j} - \frac{p_i \psi_i}{\bar{\lambda}_i} .
\tag{6.152}
$$

Eqs. (6.151) 与 (6.152) 在这个极限里是精确描述（Eqs. (3.116) 与 (3.117)，第三篇），闭合 Eq. (6.137) 的动机正是保住这条极限。

无限介质、时间无关、源取

$$
S_i (z , \mu) = \sigma_{ai} (z) B ,
\tag{6.153}
$$

$$B$$ 与 $$z$$、$$\mu$$ 均无关，辐射传输里是空间均匀温度下的 Planck 函数。每个实现的解都是热力学平衡解 $$\psi (z , \mu) = B$$，合格的模型应当给出

$$
\psi_i = \bar{\psi}_i = B .
\tag{6.154}
$$

把 Eqs. (6.153) 与 (6.154) 代入 Eqs. (6.146) 至 (6.148)，共同的结果是

$$
\mu \frac{d p_i}{d z} + \sigma_i p_i = \frac{\sigma_{si}}{2} \int_{-1}^{1} d \mu' \, p_i + p_i \sigma_{ai} + \frac{p_j}{\bar{\lambda}_j} - \frac{p_i}{\bar{\lambda}_i} ,
\tag{6.155}
$$

截面各项相消，只剩

$$
\mu \frac{d p_i}{d z} = \frac{p_j}{\bar{\lambda}_j} - \frac{p_i}{\bar{\lambda}_i} .
\tag{6.156}
$$

认出 $$\mu \, d / d z = d / d s$$，Eq. (6.156) 就是马尔可夫关系 Eq. (6.145)，自动成立，模型给出正确的解 Eq. (6.154)。

原子混合极限，两个 $$\bar{\lambda}_i$$ 都小，$$\sigma_i \bar{\lambda}_i \ll 1$$（Eq. (2.14)，第一篇）。物理上应当如此，第四章的渐近分析给出过正式证明，$$\langle \psi \rangle$$ 应满足

$$
\frac{1}{v} \frac{\partial \langle \psi \rangle}{\partial t} + \mu \frac{\partial \langle \psi \rangle}{\partial z} + \langle \sigma \rangle \langle \psi \rangle = \frac{\langle \sigma_s \rangle}{2} \int_{-1}^{1} d \mu' \, \langle \psi (\mu') \rangle + \langle S \rangle .
\tag{6.157}
$$

验证如下。$$\bar{\lambda}_i$$ 趋于零时 Eq. (6.145) 给出

$$
\frac{p_j}{\bar{\lambda}_j} \rightarrow \frac{p_i}{\bar{\lambda}_i} \rightarrow \infty ,
\tag{6.158}
$$

由 Eqs. (6.146) 至 (6.148) 推出

$$
\bar{\psi}_i = \bar{\psi}_j .
\tag{6.159}
$$

代回 Eqs. (6.146) 与 (6.147)，

$$
\frac{1}{v} \frac{\partial \left( p_i \bar{\psi}_i \right)}{\partial t} + \mu \frac{\partial \left( p_i \bar{\psi}_i \right)}{\partial z} + \sigma_i p_i \bar{\psi}_i = \frac{\sigma_{si}}{2} \int_{-1}^{1} d \mu' \, p_i \bar{\psi}_i \left( \mu' \right) + p_i S_i + \frac{p_j \bar{\psi}_j}{\bar{\lambda}_j} - \frac{p_i \bar{\psi}_i}{\bar{\lambda}_i} .
\tag{6.160}
$$

与 Eq. (6.148) 比较得

$$
\bar{\psi}_i = \psi_i .
\tag{6.161}
$$

结合 Eqs. (6.84)、(6.159) 与 (6.161)，四个平均强度全部相等，

$$
\bar{\psi}_i = \bar{\psi}_j = \psi_i = \psi_j = \langle \psi \rangle .
\tag{6.162}
$$

把 Eq. (6.148) 按指标相加并用 Eq. (6.162)，得到原子混合结果 Eq. (6.157)。这是任何随机输运模型都必须保持的另一条极限。

转移长度只趋零一个的情形，设 $$\bar{\lambda}_0 \rightarrow 0$$ 而 $$\bar{\lambda}_1$$ 有限，Eq. (6.145) 给出

$$
p_0 = 0 , \qquad p_1 = 1 ,
\tag{6.163}
$$

于是

$$
\langle \psi \rangle = \psi_1 ,
\tag{6.164}
$$

相加两条 Eq. (6.148) 得

$$
\frac{1}{v} \frac{\partial \langle \psi \rangle}{\partial t} + \mu \frac{\partial \langle \psi \rangle}{\partial z} + \sigma_1 \langle \psi \rangle = \frac{\sigma_{s1}}{2} \int_{-1}^{1} d \mu' \, \langle \psi (\mu') \rangle + S_1 .
\tag{6.165}
$$

$$\langle \psi \rangle$$ 满足流体 1 自己的输运方程，流体 0 已不存在，极限正确。

转移长度一个无限的情形，设 $$\bar{\lambda}_0 \rightarrow \infty$$ 而 $$\bar{\lambda}_1$$ 有限。Eq. (6.145) 取 $$i = 1$$，

$$
\frac{d p_1 (s)}{d s} = - \frac{p_1 (s)}{\bar{\lambda}_1 (s)} ,
\tag{6.166}
$$

解为

$$
p_1 (s) = p_1 (z = - \infty) \exp \left[ - \int_{- \infty}^{s} d s' \left( \frac{1}{\bar{\lambda}_1 (s')} \right) \right] .
\tag{6.167}
$$

由此

$$
p_1 = 0 , \qquad p_0 = 1 ,
\tag{6.168}
$$

以及

$$
\langle \psi \rangle = \psi_0 .
\tag{6.169}
$$

相加得

$$
\frac{1}{v} \frac{\partial \langle \psi \rangle}{\partial t} + \mu \frac{\partial \langle \psi \rangle}{\partial z} + \sigma_0 \langle \psi \rangle = \frac{\sigma_{s0}}{2} \int_{-1}^{1} d \mu' \, \langle \psi (\mu') \rangle + S_0 .
\tag{6.170}
$$

$$\langle \psi \rangle$$ 满足流体 0 的输运方程，流体 1 已不存在，极限同样正确。

两种流体截面与源全同，

$$
\sigma_0 = \sigma_1 \equiv \sigma , \qquad \sigma_{s0} = \sigma_{s1} \equiv \sigma_s , \qquad S_0 = S_1 \equiv S ,
\tag{6.171}
$$

相加得

$$
\frac{1}{v} \frac{\partial \langle \psi \rangle}{\partial t} + \mu \frac{\partial \langle \psi \rangle}{\partial z} + \sigma \langle \psi \rangle = \frac{\sigma_s}{2} \int_{-1}^{1} d \mu' \, \langle \psi (\mu') \rangle + S .
\tag{6.172}
$$

$$\langle \psi \rangle$$ 满足以共同参数表征的普通输运方程，极限正确。

两个转移长度都无限的情形，Eq. (6.148) 退化为

$$
\frac{1}{v} \frac{\partial \left( p_i \psi_i \right)}{\partial t} + \mu \frac{\partial \left( p_i \psi_i \right)}{\partial z} + \sigma_i p_i \psi_i = \frac{\sigma_{si}}{2} \int_{-1}^{1} d \mu' \, p_i \psi_i \left( \mu' \right) + p_i S_i ,
\tag{6.173}
$$

此时 Eq. (6.145) 给出

$$
p_i = \text{constant} ,
\tag{6.174}
$$

Eq. (6.173) 随之变为

$$
\frac{1}{v} \frac{\partial \psi_i}{\partial t} + \mu \frac{\partial \psi_i}{\partial z} + \sigma_i \psi_i = \frac{\sigma_{si}}{2} \int_{-1}^{1} d \mu' \, \psi_i \left( \mu' \right) + S_i .
\tag{6.175}
$$

每个 $$\psi_i$$ 满足流体 $$i$$ 自己的输运方程，与流体 $$j$$ 的方程解耦，系综平均按 Eq. (6.84) 把两个独立解加权平均。转移长度无限意味着每种流体里弦长无限，解耦正是应有的行为。至此平面几何模型 Eqs. (6.146) 至 (6.148) 通过全部已知极限的核验。

极限之外的检验靠数值对照，做法依 Pomraning (1991b)，对照对象是文献里有基准结果的杆几何（rod geometry）问题（Adams, Larsen 与 Pomraning, 1989）。杆几何里粒子只能沿一条直线运动，取为 $$z$$ 轴，考虑时间无关、无内源即 $$S_i = 0$$ 的杆输运，各向同性散射在杆模型里的含义是散射后粒子各以二分之一的概率保持或反转方向。随机输运描述为两条耦合方程

$$
\frac{d \psi^{+} (z)}{d z} + \sigma (z) \psi^{+} (z) = \frac{\sigma_s (z)}{2} \left[ \psi^{+} (z) + \psi^{-} (z) \right] ,
\tag{6.176}
$$

$$
- \frac{d \psi^{-} (z)}{d z} + \sigma (z) \psi^{-} (z) = \frac{\sigma_s (z)}{2} \left[ \psi^{+} (z) + \psi^{-} (z) \right] ,
\tag{6.177}
$$

$$\psi^{\pm} (z)$$ 是沿 $$\pm z$$ 方向运动的强度。杆长为 $$s$$，非随机边界条件取

$$
\psi^{+} (0) = 1 , \qquad \psi^{-} (s) = 0 ,
\tag{6.178}
$$

即单位强度从 $$z = 0$$ 端入射，$$z = s$$ 端无入射。杆由两类材料 0 与 1 交替组成，统计为均匀马尔可夫过程，转移函数 $$\bar{\lambda}_0$$ 与 $$\bar{\lambda}_1$$，任意一点找到材料 $$i$$ 的概率见 Eqs. (6.115) 与 (6.118)，

$$
p_i = \frac{\bar{\lambda}_i}{\bar{\lambda}_0 + \bar{\lambda}_1} .
\tag{6.179}
$$

反射与透射概率为

$$
R = \psi^{-} (0) , \qquad T = \psi^{+} (s) .
\tag{6.180}
$$

基准结果的做法是用蒙特卡洛方法生成大量统计实现，对每个实现数值求解 Eqs. (6.176) 至 (6.178)，再对实现取平均（Larsen, Adams 与 Pomraning, 1989），方法细节书内指向第 4 章即第四篇的交代。$$10^5$$ 个实现的平均给出基准 $$\langle R \rangle$$ 与 $$\langle T \rangle$$，精度约百分之一，共 27 组 $$\sigma_i$$、$$\sigma_{si}$$、$$\bar{\lambda}_i$$ 与 $$s$$ 的参数组合。

杆几何下 Eq. (6.106) 成为

$$
\frac{d \psi_i^{+}}{d z} + \sigma_i \psi_i^{+} = \frac{\sigma_{si}}{2} \left( \psi_i^{+} + \psi_i^{-} \right) + \frac{\bar{\psi}_j^{+} - \bar{\psi}_i^{+}}{\bar{\lambda}_i} ,
\tag{6.181}
$$

$$
- \frac{d \psi_i^{-}}{d z} + \sigma_i \psi_i^{-} = \frac{\sigma_{si}}{2} \left( \psi_i^{+} + \psi_i^{-} \right) + \frac{\bar{\psi}_j^{-} - \bar{\psi}_i^{-}}{\bar{\lambda}_i} .
\tag{6.182}
$$

低阶模型用旧闭合，见 Eq. (6.107)，

$$
\bar{\psi}_i^{\pm} = \psi_i^{\pm} .
\tag{6.183}
$$

本节新模型把 Eq. (6.183) 换成追加的两条输运方程，见 Eqs. (6.146) 与 (6.147)，

$$
\frac{d \bar{\psi}_i^{+}}{d z} + \sigma_i \bar{\psi}_i^{+} = \frac{\sigma_{si}}{2} \left( \bar{\psi}_j^{-} + \bar{\psi}_i^{+} \right) + \frac{\bar{\psi}_j^{+} - \bar{\psi}_i^{+}}{\bar{\lambda}_i} ,
\tag{6.184}
$$

$$
- \frac{d \bar{\psi}_i^{-}}{d z} + \sigma_i \bar{\psi}_i^{-} = \frac{\sigma_{si}}{2} \left( \bar{\psi}_i^{-} + \bar{\psi}_j^{+} \right) + \frac{\bar{\psi}_j^{-} - \bar{\psi}_i^{-}}{\bar{\lambda}_i} .
\tag{6.185}
$$

两组方程共用的边界条件为

$$
\psi_i^{+} (0) = \bar{\psi}_i^{+} (0) = 1 , \qquad \psi_i^{-} (s) = \bar{\psi}_i^{-} (s) = 0 .
\tag{6.186}
$$

系综平均的反射率与透射率由模型解给出，

$$
\langle R \rangle = p_0 \psi_0^{-} (0) + p_1 \psi_1^{-} (0) ,
\tag{6.187}
$$

$$
\langle T \rangle = p_0 \psi_0^{+} (s) + p_1 \psi_1^{+} (s) .
\tag{6.188}
$$

Pomraning (1991b) 对 27 组有基准结果的算例逐一计算了 $$\langle R \rangle$$ 与 $$\langle T \rangle$$。总体结论是新模型即 Eqs. (6.181)、(6.182)、(6.184) 与 (6.185) 一般明显比低阶模型即 Eqs. (6.181) 至 (6.183) 准确。书内同时指出新模型的两个明显缺陷，一是只适用于分层平面或杆几何，向一般几何的扩展当时没有思路；二是它不在一个按阶次递进的模型层级里，精度不够时没有系统的提阶路径。两条缺陷都列为后续工作。

界面强度的推导到此收束，闭合搬进界面方程换来了精度，代价是几何被锁死在分层平面与杆。下一节转入 6.4 节，回到主方程本身，讨论一般马尔可夫初值问题的解法。

## 四、主方程的解法：数值框架与显式结果

6.4 节回到第三篇立起的 Liouville 主方程。第三篇里它是一条精确方程，状态包含材料身份与强度两重内容，方程组无限维，此后各篇对它做的都是近似，把无限维问题压成少数矩的封闭方程组。本节处理另一件事，这条精确方程本身如何求解。原书由 Vanderhaegen 与 Deutsch (1989)（下文按原书简称 VD）的问题引入，他们考虑有限杆的辐射平衡，杆由两种统计混合的材料组成，混合统计取平稳马尔可夫型，辐射与每种组分的相互作用截面与空间无关。VD 用不变嵌入法（invariant imbedding）把这个边值问题改造成初值问题，改造的核心是 Riccati 变换（Riccati transformation）(Wing, 1962)，改造出的随机马尔可夫初值问题用 Liouville 主方程处理 (Kubo, 1963)。这一具体主方程足够简单，能解析求解，VD 从解析解出发，对感兴趣的量即杆的系综平均透射率做一次数值积分。同一问题另有一条独立的分析路线 (Pomraning, 1988b)，方法与主方程完全不同，结果证实了 VD 的报告。

本节考虑的类比 VD 的问题宽得多，两态马尔可夫混合的一般非线性标量初值问题，混合统计允许非平稳，动力学方程允许任意非线性。这类问题一般过于复杂而无法解析求解，于是发展一套数值方法，计算问题中任意感兴趣量的系综平均。VD 的问题属于这个类，其解析结果正好用来检验数值方法。书中指出，这里的全部讨论可以推广到多方程的矩阵初值问题与 M 态马尔可夫统计（M > 2），增加的只是代数复杂度，没有概念上的新东西。Liouville 主方程在第三篇已经介绍过，本节重新立一遍，免得来回翻前文。本节内容依 Boffi, Malvagi 与 Pomraning (1990)。

先立问题。考虑一个动力学系统，任一时刻 $$t$$ 处于两个状态之一，状态标为 0 与 1。系统处于哪个状态是统计过程，取为马尔可夫型。若系统在时刻 $$t$$ 处于状态 $$i$$，它在 $$t + dt$$ 处于状态 $$j \neq i$$ 的概率由无记忆（no-memory）陈述给出

$$
\operatorname{Prob} (i \rightarrow j) = \frac{dt}{\lambda_i (t)} , \qquad i = 0, 1 ; \quad j \neq i ,
\tag{6.189}
$$

$$\lambda_i (t)$$ 是给定的转移函数，量纲是时间，倒数 $$1 / \lambda_i (t)$$ 是单位时间的状态跳变率，输运问题里它就是组分的平均弦长倒数，跳变对应粒子穿越材料界面。任取一个统计实现，系统的动力学设为

$$
\frac{d \rho (t)}{dt} + F (\rho , t) = 0 , \qquad 0 \leq t < \infty ,
\tag{6.190}
$$

$$\rho (t)$$ 是标量动力学变量，$$F$$ 在状态指定后是非随机的已知函数，记 $$F_i (\rho , t)$$（$$i = 0, 1$$）为状态 $$i$$ 对应的那个函数。$$t = 0$$ 处赋随机初条件

$$
\rho (0) = \left\{ \begin{array}{ll} \hat{\rho}_0 , & \text{if the system is in state 0 at } t = 0 , \\ \hat{\rho}_1 , & \text{if the system is in state 1 at } t = 0 . \end{array} \right.
\tag{6.191}
$$

初值只有两个可能取值，取哪个由初始状态决定。

与 Eqs. (6.189) 与 (6.190) 相伴的是联合概率密度（joint probability density）$$P_i (\rho , t)$$ 的 Liouville 主方程 (Kubo, 1963; Van Kampen, 1981)，$$P_i (\rho , t) \, d\rho$$ 定义为时刻 $$t$$ 系统处于状态 $$i$$ 且随机解落在 $$\rho$$ 与 $$\rho + d\rho$$ 之间的联合概率。主方程是两条耦合方程，

$$
\frac{\partial P_0}{\partial t} - \frac{\partial}{\partial \rho} \left( F_0 P_0 \right) = \frac{P_1}{\lambda_1} - \frac{P_0}{\lambda_0} ,
\tag{6.192}
$$

$$
\frac{\partial P_1}{\partial t} - \frac{\partial}{\partial \rho} \left( F_1 P_1 \right) = \frac{P_0}{\lambda_0} - \frac{P_1}{\lambda_1} .
\tag{6.193}
$$

逐项看 Eq. (6.192)。左侧第一项是概率密度在固定 $$\rho$$ 处的时间变化率，第二项是概率沿确定性轨道的输运，$$F_0$$ 随 $$\rho$$ 变化时这一项同时承担概率分布的压缩与拉伸。右侧是马尔可夫跳变的源汇，$$P_1 / \lambda_1$$ 是从状态 1 跳入状态 0 的增益，$$P_0 / \lambda_0$$ 是跳出去的损失，跳变率来自 Eq. (6.189)。Eq. (6.193) 完全对称。初条件为

$$
P_i (\rho , 0) = p_i (0) \delta \left( \rho - \hat{\rho}_i \right) , \qquad i = 0, 1 ,
\tag{6.194}
$$

$$\delta$$ 函数表达确定性，$$t = 0$$ 系统处于状态 $$i$$ 时解必然等于 $$\hat{\rho}_i$$。这里的 $$p_i (t)$$ 是系统处于状态 $$i$$ 的概率，

$$
p_i (t) = \int_{-\infty}^{\infty} d\rho \, P_i (\rho , t) .
\tag{6.195}
$$

把 Eqs. (6.192) 与 (6.193) 对全部 $$\rho$$ 积分，输运项在无穷远边界消失，得到前向 Chapman-Kolmogorov 方程，

$$
\frac{d p_0}{dt} = \frac{p_1}{\lambda_1} - \frac{p_0}{\lambda_0} ,
\tag{6.196}
$$

$$
\frac{d p_1}{dt} = \frac{p_0}{\lambda_0} - \frac{p_1}{\lambda_1} ,
\tag{6.197}
$$

它们把状态概率 $$p_i (t)$$ 与马尔可夫转移函数 $$\lambda_i (t)$$ 联系起来，容易解出，

$$
p_i (t) = p_i (0) \exp \left[ - \int_0^t \frac{dt''}{\lambda (t'')} \right] + \int_0^t \frac{dt'}{\lambda_j (t')} \exp \left[ - \int_{t'}^t \frac{dt''}{\lambda (t'')} \right] , \qquad j \neq i ,
\tag{6.198}
$$

其中

$$
\frac{1}{\lambda (t)} = \frac{1}{\lambda_0 (t)} + \frac{1}{\lambda_1 (t)} .
\tag{6.199}
$$

Eq. (6.198) 的推导只需一步，用归一化 $$p_0 + p_1 = 1$$ 把对侧概率换掉，两条方程合并成 $$p_i$$ 的一阶线性方程。右端第一项是初始概率按总跳变率的指数衰减，第二项沿时间累积从对侧状态流入的贡献。

任意解函数 $$G (\rho)$$ 的系综平均为

$$
\langle G (\rho) \rangle = \int_{-\infty}^{\infty} d\rho \, G (\rho) \left[ P_0 (\rho , t) + P_1 (\rho , t) \right] .
\tag{6.200}
$$

于是这个统计问题的全部结果都归结为一件事，解出 Eqs. (6.192) 至 (6.194) 定义的 $$P_i (\rho , t)$$。

VD 处理的问题对应

$$
F_i (\rho , t) = a_i \rho^2 , \qquad G (\rho) = \rho ,
\tag{6.201}
$$

$$a_i$$ 是常数，动力学是非线性的。更早一篇 Vanderhaegen (1986) 处理过线性情形

$$
F_i (\rho , t) = a_i + b_i \rho , \qquad G (\rho) = \rho .
\tag{6.202}
$$

线性情形特别简单，不必解 $$P_i$$ 的偏微分方程就能得到 $$\rho$$ 任意非负整数次幂的系综平均。定义

$$
p_i \langle \rho_i^n \rangle = \int_{-\infty}^{\infty} d\rho \, \rho^n P_i (\rho , t) ,
\tag{6.203}
$$

即状态 $$i$$ 条件下的 $$n$$ 阶矩乘状态概率，立即可得

$$
\langle \rho^n \rangle = p_0 \langle \rho_0^n \rangle + p_1 \langle \rho_1^n \rangle .
\tag{6.204}
$$

把 Eqs. (6.192) 与 (6.193) 乘 $$\rho^n$$ 再对 $$\rho$$ 积分，得矩方程

$$
\frac{d}{dt} \left( p_0 \langle \rho_0^n \rangle \right) + n p_0 \left( a_0 \langle \rho_0^{n-1} \rangle + b_0 \langle \rho_0^n \rangle \right) = \frac{p_1 \langle \rho_1^n \rangle}{\lambda_1} - \frac{p_0 \langle \rho_0^n \rangle}{\lambda_0} , \qquad n \geq 0 ,
\tag{6.205}
$$

$$
\frac{d}{dt} \left( p_1 \langle \rho_1^n \rangle \right) + n p_1 \left( a_1 \langle \rho_1^{n-1} \rangle + b_1 \langle \rho_1^n \rangle \right) = \frac{p_0 \langle \rho_0^n \rangle}{\lambda_0} - \frac{p_1 \langle \rho_1^n \rangle}{\lambda_1} , \qquad n \geq 0 .
\tag{6.206}
$$

初条件由 Eq. (6.194) 给出，

$$
\langle \rho_i^n (0) \rangle = \hat{\rho}_i^n , \qquad i = 0, 1 .
\tag{6.207}
$$

Eqs. (6.205) 至 (6.207) 可以逐阶求解。$$n = 0$$ 的两条就是 Eqs. (6.196) 与 (6.197) 的重述，$$n = 1$$ 的两条对 $$\langle \rho_i \rangle$$ 自封闭，系数与时无关的解早有报道 (Vanderhaegen, 1986; Levermore 等, 1986)。任意更高阶 $$n$$ 的方程只依赖低一阶的矩，低阶解出后高阶概念上已知。只关心系综平均解 $$\langle \rho \rangle$$ 时，高阶方程根本不必碰。

一般的 $$F_i (\rho , t)$$ 没有这种便利。VD 的二次情形 Eq. (6.201) 已经必须真正解出联合概率函数 $$P_i (\rho , t)$$，再对 $$\rho$$ 数值积分得 $$\langle \rho \rangle$$ 或任何其他系综平均。VD 对该问题用经典格林函数（Green's function）技巧得到过 Bessel 函数表示的解析解，一般函数 $$F_i (\rho , t)$$ 则没有这样的解析解。这个局面引出本节的主线，构造一个对任意 $$F_i (\rho , t)$$ 有效、求 $$P_i (\rho , t)$$ 的一般数值方法。书中同时考虑一类受限的 $$F_i (\rho , t)$$，对它 Eqs. (6.192) 至 (6.194) 可用标准 Laplace 变换方法解析求解，VD 的情形 Eq. (6.201) 恰好落在这个可解析处理的类里。

数值方法先在两个简化假设下搭起来，完全一般的处理放在本节后面。第一个假设是平稳统计（stationary statistics），转移函数 $$\lambda_i$$ 是常数，此时 Eq. (6.198) 给出简单结果

$$
p_i = \frac{\lambda_i}{\lambda_0 + \lambda_1} .
\tag{6.208}
$$

第二个假设要借助函数 $$\rho_0 (t)$$ 与 $$\rho_1 (t)$$ 来陈述，它们是非随机方程

$$
\frac{d \rho_i (t)}{dt} + F_i \left( \rho_i , t \right) = 0 , \qquad i = 0, 1 ,
\tag{6.209}
$$

$$
\rho_i (0) = \hat{\rho}_i , \qquad i = 0, 1
\tag{6.210}
$$

的解。$$\rho_i (t)$$ 的物理意义是，系统全程停留在状态 $$i$$ 的那条统计实现所对应的动力学。第二个假设是，任意统计实现下的解 $$\rho (t)$$ 被两条界轨夹住，

$$
\rho_0 (t) \leq \rho (t) \leq \rho_1 (t) .
\tag{6.211}
$$

全程状态 0 的实现给其他任何实现的解垫底，全程状态 1 的实现封顶。这种情形实践中常见，Eqs. (6.201) 与 (6.202) 对应的解析解都属于此类。Eq. (6.211) 若成立，联合概率函数必然有紧支集（compact support），

$$
P_i (\rho , t) = 0 , \qquad \rho < \rho_0 (t) \ \text{and} \ \rho > \rho_1 (t) .
\tag{6.212}
$$

支集是随时间移动的区间。

搭数值方案前先收集三条观察。若 $$t = 0$$ 系统处于状态 $$i$$，它在整个区间 $$(0, t)$$ 停在状态 $$i$$ 的概率是 $$e^{-t/\lambda_i}$$。系统在 $$t = 0$$ 处于状态 $$i$$ 的概率就是 Eq. (6.208) 的 $$p_i$$。全程停在状态 $$i$$ 的实现里解就是 $$\rho_i (t)$$，故 $$P_i (\rho , t)$$ 必含一个以 $$\rho - \rho_i (t)$$ 为宗量的 Dirac $$\delta$$ 函数。三条观察提示做变量替换，把 $$P_i (\rho , t)$$ 换成 $$Q_i (\rho , t)$$，

$$
P_i (\rho , t) = p_i e^{-t/\lambda_i} \delta \left[ \rho - \rho_i (t) \right] + Q_i (\rho , t) H \left[ \rho_1 (t) - \rho \right] H \left[ \rho - \rho_0 (t) \right] ,
\tag{6.213}
$$

$$H (z)$$ 是 Heaviside 阶跃函数（Heaviside step function），两个 $$H$$ 相乘把 $$Q_i$$ 限制在移动区间 $$\rho_0 (t) < \rho < \rho_1 (t)$$ 内，对应 Eq. (6.212) 的紧支集。Eq. (6.213) 右侧两项各有身份，$$\delta$$ 项是全程未跳变实现贡献的集中概率，权重 $$p_i e^{-t/\lambda_i}$$ 是初始处于状态 $$i$$ 且一路未跳的概率，随时间衰减；$$Q_i$$ 承载所有中途跳变过的实现，把概率摊在区间内部。

Eq. (6.213) 代入 Eqs. (6.192) 与 (6.193)，$$Q_i$$ 满足

$$
\frac{\partial Q_0}{\partial t} - \frac{\partial}{\partial \rho} \left( F_0 Q_0 \right) = \frac{Q_1}{\lambda_1} - \frac{Q_0}{\lambda_0} ,
\tag{6.214}
$$

$$
\frac{\partial Q_1}{\partial t} - \frac{\partial}{\partial \rho} \left( F_1 Q_1 \right) = \frac{Q_0}{\lambda_0} - \frac{Q_1}{\lambda_1} ,
\tag{6.215}
$$

两条方程形式上与主方程相同，成立范围是移动区间 $$\rho_0 (t) < \rho < \rho_1 (t)$$。初条件齐次，

$$
Q_i (\rho , 0) = 0 .
\tag{6.216}
$$

换元同时带来跳变条件（jump conditions），在区间两条边界 $$\rho = \rho_0 (t)$$ 与 $$\rho = \rho_1 (t)$$ 上成立，它们是解的驱动项，

$$
Q_0 (\rho_1 , t) = \frac{p_1 e^{-t/\lambda_1}}{\lambda_1 \left[ F_0 (\rho_1 , t) - F_1 (\rho_1 , t) \right]} ,
\tag{6.217}
$$

$$
Q_1 (\rho_0 , t) = \frac{p_0 e^{-t/\lambda_0}}{\lambda_0 \left[ F_0 (\rho_0 , t) - F_1 (\rho_0 , t) \right]} .
\tag{6.218}
$$

物理图像值得停一下。马尔可夫跳变把概率从一条确定性轨道搬到另一条，全程状态 1 的实现沿界轨 $$\rho_1$$ 演化，每一分被跳变削掉的概率转入状态 0，注入位置恰在区间上端 $$\rho_1 (t)$$，Eq. (6.217) 右侧正是这份从边界注入的概率流，分母是两条界轨动力学在边界处的差。反向的跳变在区间下端 $$\rho_0 (t)$$ 注入状态 1 的分布，即 Eq. (6.218)。

Eqs. (6.217) 与 (6.218) 从 $$P_i$$ 到 $$Q_i$$ 换元在区间边缘的行为读出，也可以由 $$P_i$$ 的归一化条件 Eq. (6.195) 推出。平稳统计下 Eqs. (6.195) 与 (6.213) 结合，给出 $$Q_i$$ 的归一化条件，

$$
\int_{\rho_0 (t)}^{\rho_1 (t)} d\rho \, Q_i (\rho , t) = p_i \left( 1 - e^{-t/\lambda_i} \right) .
\tag{6.219}
$$

右端是初始处于状态 $$i$$、到时刻 $$t$$ 为止至少跳变过一次的概率。把 Eqs. (6.214) 与 (6.215) 在区间上对 $$\rho$$ 积分再用 Eq. (6.219)，重新得到 Eqs. (6.217) 与 (6.218)。给定 $$Q_i$$ 的微分方程 Eqs. (6.214) 与 (6.215)，两条跳变条件与两条归一化条件互不独立，丢掉任何一组不损失信息。

下一步把 Eqs. (6.214) 与 (6.215) 化成弱形式（weak form），办法是在 $$\rho$$ 上取矩。先处理 $$Q_0 (\rho , t)$$，取无穷函数族 $$w_m^{(0)} (\rho , t)$$（$$m \geq 1$$），要求对每个时刻 $$t$$ 它们关于 $$\rho$$ 完备（complete）。用 $$w_m^{(0)}$$ 乘 Eq. (6.214) 再在 $$\rho_0 (t) < \rho < \rho_1 (t)$$ 上积分，这无穷多条矩方程与 Eq. (6.214) 信息等价，依据正是权函数（weight function）族的完备性。整理时间导数项，得

$$
\frac{d}{dt} \int_{\rho_0}^{\rho_1} d\rho \, w_m^{(0)} (\rho) Q_0 (\rho) - w_m^{(0)} (\rho_1) Q_0 (\rho_1) \frac{d \rho_1}{dt} + w_m^{(0)} (\rho_0) Q_0 (\rho_0) \frac{d \rho_0}{dt} = \int_{\rho_0}^{\rho_1} d\rho \, w_m^{(0)} (\rho) \left[ \frac{Q_1 (\rho)}{\lambda_1} - \frac{Q_0 (\rho)}{\lambda_0} \right] + \int_{\rho_0}^{\rho_1} d\rho \left\{ Q_0 (\rho) \frac{\partial w_m^{(0)} (\rho)}{\partial t} + w_m^{(0)} (\rho) \frac{\partial}{\partial \rho} \left[ F_0 (\rho) Q_0 (\rho) \right] \right\} , \qquad m \geq 1 .
\tag{6.220}
$$

写 Eq. (6.220) 时省略了各量的时间宗量。左侧对时间的全导数按 Leibniz 规则展开，积分限随时间移动，多出两条边界贡献。用 Eq. (6.209) 消去边界速度 $$d\rho_i / dt$$，边界项收敛成一条，形式简化为

$$
\frac{d}{dt} \int_{\rho_0}^{\rho_1} d\rho \, w_m^{(0)} (\rho) Q_0 (\rho) + \left[ F_1 (\rho_1) - F_0 (\rho_1) \right] w_m^{(0)} (\rho_1) Q_0 (\rho_1) + \int_{\rho_0}^{\rho_1} d\rho \left[ F_0 (\rho) \frac{\partial w_m^{(0)} (\rho)}{\partial \rho} - \frac{\partial w_m^{(0)} (\rho)}{\partial t} \right] Q_0 (\rho) = \int_{\rho_0}^{\rho_1} d\rho \, w_m^{(0)} (\rho) \left[ \frac{Q_1 (\rho)}{\lambda_1} - \frac{Q_0 (\rho)}{\lambda_0} \right] , \qquad m \geq 1 .
\tag{6.221}
$$

再代入跳变条件 Eq. (6.217)，边界项化成显式源，

$$
\frac{d}{dt} \int_{\rho_0}^{\rho_1} d\rho \, w_m^{(0)} (\rho) Q_0 (\rho) + \int_{\rho_0}^{\rho_1} d\rho \left[ F_0 (\rho) \frac{\partial w_m^{(0)} (\rho)}{\partial \rho} - \frac{\partial w_m^{(0)} (\rho)}{\partial t} \right] Q_0 (\rho) = \int_{\rho_0}^{\rho_1} d\rho \, w_m^{(0)} (\rho) \left[ \frac{Q_1 (\rho)}{\lambda_1} - \frac{Q_0 (\rho)}{\lambda_0} \right] + \frac{p_1}{\lambda_1} w_m^{(0)} (\rho_1) e^{-t/\lambda_1} , \qquad m \geq 1 .
\tag{6.222}
$$

对 $$Q_1 (\rho , t)$$ 用完备权函数族 $$w_m^{(1)} (\rho , t)$$（$$m \geq 1$$）做同样的操作，同样用 Eq. (6.209) 与跳变条件 Eq. (6.218)，得

$$
\frac{d}{dt} \int_{\rho_0}^{\rho_1} d\rho \, w_m^{(1)} (\rho) Q_1 (\rho) + \int_{\rho_0}^{\rho_1} d\rho \left[ F_1 (\rho) \frac{\partial w_m^{(1)} (\rho)}{\partial \rho} - \frac{\partial w_m^{(1)} (\rho)}{\partial t} \right] Q_1 (\rho) = \int_{\rho_0}^{\rho_1} d\rho \, w_m^{(1)} (\rho) \left[ \frac{Q_0 (\rho)}{\lambda_0} - \frac{Q_1 (\rho)}{\lambda_1} \right] + \frac{p_0}{\lambda_0} w_m^{(1)} (\rho_0) e^{-t/\lambda_0} , \qquad m \geq 1 .
\tag{6.223}
$$

概括地说，矩方程 Eqs. (6.222) 与 (6.223) 是微分方程 Eqs. (6.214) 与 (6.215) 的弱形式，跳变条件 Eqs. (6.217) 与 (6.218) 已经吸收在内。取弱形式的动机到此已经清楚，微分方程在移动区间上逐点成立的要求被一族积分检验替代，边界上的跳变条件顺势变成方程组里的源项，为离散化铺平了道路。

往下走，把 $$Q_i (\rho , t)$$ 按指定的展开函数（expansion functions）$$\phi_n^{(i)} (\rho , t)$$ 展开，

$$
Q_0 (\rho , t) = \sum_{n=1}^{\infty} c_n^{(0)} (t) \phi_n^{(0)} (\rho , t) ,
\tag{6.224}
$$

$$
Q_1 (\rho , t) = \sum_{n=1}^{\infty} c_n^{(1)} (t) \phi_n^{(1)} (\rho , t) ,
\tag{6.225}
$$

$$\phi_n^{(i)} (\rho , t)$$（$$n \geq 1$$）对每个 $$i = 0, 1$$ 在任意时刻 $$t$$ 都是 $$\rho$$ 的完备函数族，$$c_n^{(i)} (t)$$ 是待定展开系数。不失一般性，设展开函数已对权函数正交化，且归一化为

$$
\int_{\rho_0 (t)}^{\rho_1 (t)} d\rho \, w_m^{(i)} (\rho , t) \phi_n^{(i)} (\rho , t) = \delta_{mn} , \qquad i = 0, 1 ,
\tag{6.226}
$$

$$\delta_{mn}$$ 是 Kronecker $$\delta$$ 符号，权函数族与展开函数族构成一对双正交（biorthogonal）基。Eqs. (6.224) 与 (6.225) 代入 Eqs. (6.222) 与 (6.223)，用 Eq. (6.226)，得展开系数的耦合常微分方程组，

$$
\frac{d c_m^{(0)} (t)}{dt} + \frac{1}{\lambda_0} c_m^{(0)} (t) + \sum_{n=1}^{\infty} A_{mn}^{(0)} (t) c_n^{(0)} (t) = \sum_{n=1}^{\infty} B_{mn}^{(1)} (t) c_n^{(1)} (t) + S_m^{(0)} (t) ,
\tag{6.227}
$$

$$
\frac{d c_m^{(1)} (t)}{dt} + \frac{1}{\lambda_1} c_m^{(1)} (t) + \sum_{n=1}^{\infty} A_{mn}^{(1)} (t) c_n^{(1)} (t) = \sum_{n=1}^{\infty} B_{mn}^{(0)} (t) c_n^{(0)} (t) + S_m^{(1)} (t) , \qquad m \geq 1 .
\tag{6.228}
$$

矩阵元与源为

$$
A_{mn}^{(i)} (t) = \int_{\rho_0}^{\rho_1} d\rho \left[ F_i (\rho) \frac{\partial w_m^{(i)} (\rho)}{\partial \rho} - \frac{\partial w_m^{(i)} (\rho)}{\partial t} \right] \phi_n^{(i)} (\rho) ,
\tag{6.229}
$$

$$
B_{mn}^{(i)} (t) = \frac{1}{\lambda_i} \int_{\rho_0}^{\rho_1} d\rho \, w_m^{(j)} (\rho) \phi_n^{(i)} (\rho) , \qquad j \neq i ,
\tag{6.230}
$$

$$
S_m^{(i)} (t) = \frac{p_j}{\lambda_j} w_m^{(i)} (\rho_j) e^{-t/\lambda_j} , \qquad j \neq i .
\tag{6.231}
$$

Eqs. (6.229) 至 (6.231) 右侧的时间宗量同样省略。逐项辨认这组方程。左侧 $$c_m^{(i)} / \lambda_i$$ 是本状态向外跳变的损失率，来自矩方程右端的 $$- Q_i / \lambda_i$$，跳入与跳出两路合起来保持总概率。矩阵 $$A^{(i)}$$ 把确定性动力学 $$F_i$$ 编码进系数空间，$$F_i \, \partial w_m^{(i)} / \partial \rho$$ 一项来自非线性输运的分部积分，$$\partial w_m^{(i)} / \partial t$$ 一项来自权函数自身随时间的漂移，移动区间与非线性的效应都收在这里。矩阵 $$B^{(i)}$$ 是状态间的跳变耦合，以 Eq. (6.227) 用到的 $$B_{mn}^{(1)}$$ 为例，按 Eq. (6.230) 它是 $$1 / \lambda_1$$ 乘 $$w_m^{(0)}$$ 与 $$\phi_n^{(1)}$$ 的重叠积分，$$1 / \lambda_1$$ 正是从状态 1 跳出的速率，权函数取自接收方，展开函数取自发出方。源 $$S_m^{(i)}$$ 携带对侧界轨注入的概率流，它是对侧跳变率 $$1 / \lambda_j$$ 乘对侧概率 $$p_j$$，再乘对侧实现一路未跳的存活因子 $$e^{-t/\lambda_j}$$，权函数在对侧注入点 $$\rho_j$$ 取值。

Eqs. (6.224) 与 (6.225) 要满足 Eq. (6.216) 的零初条件，需要

$$
c_m^{(0)} (0) = c_m^{(1)} (0) = 0 ,
\tag{6.232}
$$

这就是 Eqs. (6.227) 与 (6.228) 的初条件。

到此框架闭合，清点性质。这里发展的无穷矩-展开方程组是精确的，其解与 $$Q_i (\rho , t)$$ 微分方程的解等价，唯一的近似一步是人为加上的截断：把 Eqs. (6.227) 与 (6.228) 的求和上限换成有限整数 $$N$$，矩方程只保留 $$1 \leq m \leq N$$，得到关于展开系数 $$c_m^{(0)} (t)$$ 与 $$c_m^{(1)} (t)$$ 的 $$2N$$ 条耦合常微分方程，可用多种标准求解器数值求解。$$N$$ 阶近似的精度显然随 $$N$$ 增大而提高，同一 $$N$$ 下的精度还取决于展开函数 $$\phi_n^{(i)} (\rho , t)$$ 与权函数 $$w_m^{(i)} (\rho , t)$$ 的具体选取。若展开函数吸收了关于 $$Q_i (\rho , t)$$ 的 $$\rho$$ 依赖的先验认识，可以预期低 $$N$$ 即有好结果，且 $$N$$ 增大时收敛快。这套取矩加展开的构造在数值分析中属于加权余量（weighted-residual）类的投影方法，权函数与展开函数分开选取，是 Galerkin 型方法的一般形态；对蒙卡背景的读者，它相当于把无限维概率分布问题确定性地降维成 $$2N$$ 维常微分方程组，误差全部来自截断，与物理模型无关。

本节余下的内容分三路走。最低阶近似 $$N = 1$$ 的结果干净得可以手算，取单位权函数与同 $$\rho$$ 无关的展开函数，$$2N$$ 条方程缩成两条，解出系数后经 Eqs. (6.213) 与 (6.200) 得到 $$\langle \rho (t) \rangle$$ 的封闭解析近似，书中用它定性判断系统的整体动力学行为。随后撤掉平稳统计与简单限界两个假设，把框架推广到一般情形，非平稳统计下换元式与方程里出现新的 $$\delta$$ 函数源项，简单界轨换成一般上下界函数，弱形式与展开程序原样走通。最后考虑一类可用标准 Laplace 变换解析求解的 $$F_i (\rho , t)$$，VD 的二次情形属于这一类，解析结果与数值解的对照是对本节框架的直接检验。

先走最低阶。数值方法在 $$N = 1$$ 时给出一个简单干净的解析结果。取单位权函数

$$
w_1^{(0)} (\rho , t) = w_1^{(1)} (\rho , t) = 1 ,
\tag{6.233}
$$

并取与 $$\rho$$ 无关的展开函数，由归一化条件 Eq. (6.226) 定出

$$
\phi_1^{(0)} (\rho , t) = \phi_1^{(1)} (\rho , t) = \frac{1}{\rho_1 (t) - \rho_0 (t)} .
\tag{6.234}
$$

塌缩的理由可以直接点清。单位权函数对 $$\rho$$ 与对 $$t$$ 的导数都是零，Eq. (6.229) 的矩阵元 $$A_{11}^{(i)}$$ 整体消失；$$\phi_1^{(i)}$$ 在区间上的积分是区间长度，Eq. (6.230) 的 $$B_{11}^{(1)}$$ 等于 $$1 / \lambda_1$$；单位权函数在注入点取值为一，Eq. (6.231) 的源只剩存活因子。Eqs. (6.227) 至 (6.231) 于是只剩两条方程，

$$
\frac{d c_1^{(0)} (t)}{dt} + \frac{c_1^{(0)} (t)}{\lambda_0} = \frac{c_1^{(1)} (t)}{\lambda_1} + \frac{p_1 e^{-t/\lambda_1}}{\lambda_1} ,
\tag{6.235}
$$

$$
\frac{d c_1^{(1)} (t)}{dt} + \frac{c_1^{(1)} (t)}{\lambda_1} = \frac{c_1^{(0)} (t)}{\lambda_0} + \frac{p_0 e^{-t/\lambda_0}}{\lambda_0} .
\tag{6.236}
$$

以零初条件 Eq. (6.232) 解出

$$
c_1^{(i)} (t) = p_i \left( 1 - e^{-t/\lambda_i} \right) ,
\tag{6.237}
$$

代回验证时用到平稳关系 Eq. (6.208) 给出的 $$p_0 / \lambda_0 = p_1 / \lambda_1$$。Eq. (6.237) 恰是归一化条件 Eq. (6.219) 右端的量，道理也直白，$$N = 1$$ 只有一个系数，已跳变的全部概率只能由它独自承载。代回 Eqs. (6.224) 与 (6.225)，

$$
Q_i (\rho , t) = \frac{p_i \left( 1 - e^{-t/\lambda_i} \right)}{\rho_1 (t) - \rho_0 (t)} ,
\tag{6.238}
$$

已跳变的概率在移动区间上摊成均匀分布。Eq. (6.238) 代入 Eq. (6.213) 得 $$P_i (\rho , t)$$，再代入 Eq. (6.200) 取 $$G (\rho) = \rho$$，系综平均解有了显式解析近似，

$$
\begin{array}{l}
\langle \rho (t) \rangle = p_0 \rho_0 (t) e^{-t/\lambda_0} + p_1 \rho_1 (t) e^{-t/\lambda_1} \\
+ \frac{1}{2} \left[ \rho_0 (t) + \rho_1 (t) \right] \left[ 1 - p_0 e^{-t/\lambda_0} - p_1 e^{-t/\lambda_1} \right] ,
\end{array}
\tag{6.239}
$$

其中 $$\rho_0 (t)$$ 与 $$\rho_1 (t)$$ 是 Eqs. (6.209) 与 (6.210) 定义的非随机解。逐项读 Eq. (6.239)。前两项是全程未跳变实现的贡献，各按存活概率 $$p_i e^{-t/\lambda_i}$$ 加权，解贴着各自的界轨走。方括号因子 $$1 - p_0 e^{-t/\lambda_0} - p_1 e^{-t/\lambda_1}$$ 是到时刻 $$t$$ 两个状态合计至少跳变过一次的概率，$$N = 1$$ 的均匀展开函数分辨不出这批实现此刻离哪条界轨更近，一律记作两条界轨的平均。由 Eq. (6.239) 还能看清一件事，函数 $$F_i (\rho , t)$$ 的影响全是间接的，只经由界轨 $$\rho_i (t)$$ 进入 $$\langle \rho (t) \rangle$$，这既是它简洁的来源，也是它粗糙的来源。容易证明 Eq. (6.239) 在小时间给出 $$\langle \rho (t) \rangle$$ 的真确行为，更长的时间上，书中把它定位为定性判断系统整体动力学行为的参考。

以上方案建立在两个简化假设上，现在把两个假设都撤掉，给出一般情形的完整框架，先讨论限界。某些统计实现会在某个时刻给出 $$\rho (t)$$ 的最大值，另一些时刻或许是另外的实现给出最大值，把这个随时间的上界记为 $$U (t)$$，下界记为 $$L (t)$$，任意实现满足

$$
L (t) \leq \rho (t) \leq U (t) ,
\tag{6.240}
$$

两条界函数（bounding functions）由两条非随机方程给定，

$$
\frac{d U (t)}{dt} + F_u (U , t ; T) = 0 , \qquad 0 \leq t \leq T ,
\tag{6.241}
$$

$$
\frac{d L (t)}{dt} + F_\ell (L , t ; T) = 0 , \qquad 0 \leq t \leq T .
\tag{6.242}
$$

初条件各取 $$\hat{\rho}_0$$ 或 $$\hat{\rho}_1$$，视 $$t = 0$$ 的状态而定。$$F_u$$ 在每个时刻取 $$F_0$$ 或 $$F_1$$ 之一，挑选标准是让 $$U (t)$$ 对应的实现把终点时刻 $$T$$ 的 $$\rho (T)$$ 在所有实现中最大化，$$F_\ell$$ 对应最小化的实现。宗量里的 $$T$$ 提醒一件事，换一个观察终点，极值化实现可以换一条，界函数整体随 $$T$$ 变。最终方程里 $$F_u$$ 与 $$F_\ell$$ 并不出现，真正需要显式已知的只有 $$L (t)$$ 与 $$U (t)$$ 两条轨。支集条件 Eq. (6.212) 的推广形式为

$$
P_i (\rho , t) = 0 , \qquad \rho < L (t) \ \text{and} \ \rho > U (t) .
\tag{6.243}
$$

再撤平稳假设，允许马尔可夫转移函数依赖时间。$$t = 0$$ 处于状态 $$i$$ 的系统在整个区间 $$(0 , t)$$ 停在状态 $$i$$ 的概率是

$$
\operatorname{Prob} = e^{-\tau_i} ,
\tag{6.244}
$$

$$
\tau_i = \int_0^t \frac{dt'}{\lambda_i (t')} ,
\tag{6.245}
$$

累计跳变率 $$\tau_i$$ 取代了平稳情形的 $$t/\lambda_i$$。系统在 $$t = 0$$ 处于状态 $$i$$ 的概率是初值 $$p_i (0)$$，状态概率不再有 Eq. (6.208) 的常数形式；全程停在状态 $$i$$ 的实现仍贡献以 $$\rho - \rho_i (t)$$ 为宗量的 $$\delta$$ 函数，$$\rho_i (t)$$ 仍由 Eqs. (6.209) 与 (6.210) 定义。三条观察合并，仿照 Eq. (6.213) 做换元，

$$
P_i (\rho , t) = p_i (0) e^{-\tau_i} \delta \left[ \rho - \rho_i (t) \right] + Q_i (\rho , t) H \left[ U (t) - \rho \right] H \left[ \rho - L (t) \right] .
\tag{6.246}
$$

与 Eq. (6.213) 逐项对照，对侧概率 $$p_i$$ 换成初值 $$p_i (0)$$，存活因子换成 $$e^{-\tau_i}$$，移动区间换成一般界函数围成的 $$L (t) < \rho < U (t)$$。代入主方程，$$Q_i$$ 在区间内满足

$$
\frac{\partial Q_0}{\partial t} - \frac{\partial}{\partial \rho} \left( F_0 Q_0 \right) = \frac{Q_1}{\lambda_1} - \frac{Q_0}{\lambda_0} + \frac{p_1 (0)}{\lambda_1} e^{-\tau_1} \delta \left( \rho - \rho_1 \right) ,
\tag{6.247}
$$

$$
\frac{\partial Q_1}{\partial t} - \frac{\partial}{\partial \rho} \left( F_1 Q_1 \right) = \frac{Q_0}{\lambda_0} - \frac{Q_1}{\lambda_1} + \frac{p_0 (0)}{\lambda_0} e^{-\tau_0} \delta \left( \rho - \rho_0 \right) ,
\tag{6.248}
$$

初条件仍是零，

$$
Q_i (\rho , 0) = 0 .
\tag{6.249}
$$

与简化情形的 Eqs. (6.214) 与 (6.215) 相比，结构差异有一处关键改动，右端多了 $$\delta$$ 函数源项。全程停在状态 1 的实现沿轨 $$\rho_1 (t)$$ 演化，一般情形里这条轨落在区间内部而非端点，它每一刻被跳变削出的概率以 $$\delta \left( \rho - \rho_1 \right)$$ 的形式注入状态 0 的分布，反向注入对称地出现在 Eq. (6.248)。换元带来的边界条件相应地全是齐次的，在 $$\rho = L (t)$$ 处为 $$\left[ F_i \left( L \right) - F_\ell \left( L \right) \right] Q_i \left( L , t \right) = 0$$，在 $$\rho = U (t)$$ 处为 $$\left[ F_i \left( U \right) - F_u \left( U \right) \right] Q_i \left( U , t \right) = 0$$，各对 $$i = 0 , 1$$ 成立，编号 Eqs. (6.250) 至 (6.253)。任一时刻 $$F_\ell$$ 与 $$F_u$$ 各是 $$F_0$$、$$F_1$$ 之一，四条条件里总有两条自动成为恒等式，剩下两条是对 $$Q_i$$ 的实质性约束。简化情形里驱动解的是非齐次边界条件 Eqs. (6.217) 与 (6.218)，一般情形里这份驱动改由 $$\delta$$ 源项承担，两套最终方程的紧密对应反过来印证两种写法承载的是同一份驱动。

对 Eqs. (6.247) 与 (6.248) 取矩，权函数族 $$w_m^{(i)} (\rho , t)$$（$$m \geq 1$$）照旧，借助 Eqs. (6.241)、(6.242) 与 Eqs. (6.250) 至 (6.253) 整理，得弱形式

$$
\frac{d}{dt} \int_L^U d\rho \, w_m^{(0)} (\rho) Q_0 (\rho) + \int_L^U d\rho \left[ F_0 (\rho) \frac{\partial w_m^{(0)} (\rho)}{\partial \rho} - \frac{\partial w_m^{(0)} (\rho)}{\partial t} \right] Q_0 (\rho) = \int_L^U d\rho \, w_m^{(0)} (\rho) \left[ \frac{Q_1 (\rho)}{\lambda_1} - \frac{Q_0 (\rho)}{\lambda_0} \right] + S_m^{(0)} , \qquad m \geq 1 ,
\tag{6.254}
$$

$$
\frac{d}{dt} \int_L^U d\rho \, w_m^{(1)} (\rho) Q_1 (\rho) + \int_L^U d\rho \left[ F_1 (\rho) \frac{\partial w_m^{(1)} (\rho)}{\partial \rho} - \frac{\partial w_m^{(1)} (\rho)}{\partial t} \right] Q_1 (\rho) = \int_L^U d\rho \, w_m^{(1)} (\rho) \left[ \frac{Q_0 (\rho)}{\lambda_0} - \frac{Q_1 (\rho)}{\lambda_1} \right] + S_m^{(1)} , \qquad m \geq 1 ,
\tag{6.255}
$$

各量的时间宗量照例省略，源为

$$
S_m^{(i)} (t) = \frac{p_j (0)}{\lambda_j (t)} w_m^{(i)} (\rho_j) e^{-\tau_j} , \qquad j \neq i .
\tag{6.256}
$$

源的结构与 Eq. (6.231) 全同，三个因子各自换成一般量，对侧初概率、瞬时跳变率、累计存活因子，权函数仍在对侧注入点取值。分部积分产生的边界项经 Eqs. (6.250) 至 (6.253) 与 Eqs. (6.241)、(6.242) 恰好抵消，弱形式的源全部来自 $$\delta$$ 函数，这也是书内把这三组方程一起列入整理依据的用意。往下照旧按 Eqs. (6.224) 与 (6.225) 展开，归一化条件 Eq. (6.226) 的积分限换成 $$L (t)$$ 与 $$U (t)$$，展开系数满足

$$
\frac{d c_m^{(0)} (t)}{dt} + \frac{1}{\lambda_0 (t)} c_m^{(0)} (t) + \sum_{n=1}^{\infty} A_{mn}^{(0)} (t) c_n^{(0)} (t) = \sum_{n=1}^{\infty} B_{mn}^{(1)} (t) c_n^{(1)} (t) + S_m^{(0)} (t) ,
\tag{6.257}
$$

$$
\frac{d c_m^{(1)} (t)}{dt} + \frac{1}{\lambda_1 (t)} c_m^{(1)} (t) + \sum_{n=1}^{\infty} A_{mn}^{(1)} (t) c_n^{(1)} (t) = \sum_{n=1}^{\infty} B_{mn}^{(0)} (t) c_n^{(0)} (t) + S_m^{(1)} (t) ,
\tag{6.258}
$$

矩阵元算式与 Eqs. (6.229) 与 (6.230) 全同，积分限换成 $$L$$ 到 $$U$$，转移率换成 $$\lambda_i (t)$$，编号 Eqs. (6.259) 与 (6.260)；零初条件照旧，编号 Eq. (6.261)。求和上限换成有限整数 $$N$$、矩指标限制在 $$1 \leq m \leq N$$，一般情形的数值方案至此完整。Eqs. (6.256) 至 (6.261) 是 Eqs. (6.231)、(6.227) 至 (6.230) 与 (6.232) 的逐条推广，取 $$L = \rho_0$$、$$U = \rho_1$$ 且 $$\lambda_i$$ 为常数时前者精确退化为后者。中间方程的结构差异前面已经点过，$$\delta$$ 源项位于区间内部还有一个数值后果，$$Q_0$$ 在 $$\rho = \rho_1 (t)$$ 处、$$Q_1$$ 在 $$\rho = \rho_0 (t)$$ 处出现间断，若在间断两侧各自做光滑展开、以跳变条件衔接，收敛会更快；这套双展开方案是当前分析的直接推广，代数繁重，书中未予展开，且在 $$L = \rho_0$$、$$U = \rho_1$$ 的极限下退回单展开方法，此时 $$\delta$$ 函数的位置恰好落在支集端点上。

代表性数值结果出自 Boffi、Malvagi 与 Pomraning (1990)，共三个算例，

$$
F_i = a_i \rho^2 ,
\tag{6.270}
$$

$$
F_i = a_i \rho^{1/2} ,
\tag{6.271}
$$

$$
F_i = a_i \rho + \rho^2 .
\tag{6.272}
$$

第一个就是引入本节的 VD 问题，纯散射统计杆的光子透射，$$a_0$$、$$a_1$$ 为正常数，任意实现的 $$\rho (t)$$ 随时间单调下降；第二个 $$a_0$$、$$a_1$$ 为负常数，$$\rho (t)$$ 单调上升且无界增长；第三个出自扩展动理论（extended kinetic theory）(Boffi, Franceschini 与 Spiga, 1985; Boffi 与 Spiga, 1986)，$$\rho$$ 是无限大无源均匀介质中的粒子密度，介质在两态之间随时间随机切换，正常数 $$a_i$$ 是状态 $$i$$ 下背景介质对粒子的吸收系数，$$\rho^2$$ 项承担粒子与粒子的碰撞删除，其非随机系数已由时间标度的选取归一，此例没有解析结果。三个算例共享两条设定。其一，两条界轨就是上下界，

$$
L (t) = \rho_0 (t) , \qquad U (t) = \rho_1 (t) ;
\tag{6.262}
$$

其二，展开与权函数取移动区间上正交的 $$\rho$$ 多项式，权函数取 Legendre 多项式，

$$
w_m^{(i)} (\rho , t) = P_{m-1} (x) , \qquad m \geq 1 ,
\tag{6.263}
$$

$$
x = \frac{2 \rho - L (t) - U (t)}{U (t) - L (t)} ,
\tag{6.264}
$$

$$x$$ 把 $$\rho \in (L , U)$$ 线性映到 Legendre 多项式的自然区间 $$-1 \leq x \leq 1$$。展开函数取同族多项式除以归一化因子，

$$
\phi_n^{(i)} (\rho , t) = \frac{P_{n-1} (x)}{N_{n-1} (t)} , \qquad n \geq 1 ,
\tag{6.265}
$$

$$
N_n (t) = \frac{U (t) - L (t)}{2n + 1} , \qquad n \geq 0 ,
\tag{6.266}
$$

$$N_n$$ 恰使 Eq. (6.226) 成立。三例均取平稳统计与非随机初条件，对 $$\rho$$ 作适当标度后不失一般性取

$$
\rho (0) = \hat{\rho}_0 = \hat{\rho}_1 = 1 .
\tag{6.267}
$$

数值流程按 Eqs. (6.257) 至 (6.261) 走，先解 Eqs. (6.209) 与 (6.210) 得界轨，按 Eq. (6.256) 算源，按 Eqs. (6.259) 与 (6.260) 算矩阵元，一般 $$F_i$$ 的矩阵元需要数值积分，然后用标准程序解 $$1 \leq m \leq N$$ 的常微分方程组，截断重建 $$Q_i$$，经 Eq. (6.246) 回到 $$P_i$$，最后数值积分 Eq. (6.200) 得兴趣量 $$\langle \rho (t) \rangle$$。Legendre 展开另有一个便利，$$\rho$$ 经 Eq. (6.264) 是 $$x$$ 的一次式，与 $$P_n (x)$$（$$n \geq 2$$）在区间上正交，故 $$\langle \rho (t) \rangle$$ 只由前两个展开系数决定，

$$
\begin{array}{l}
\langle \rho (t) \rangle = p_0 \rho_0 (t) e^{-\tau_0} + p_1 \rho_1 (t) e^{-\tau_1} \\
+ \frac{1}{2} \left\{ \left[ \rho_1 (t) + \rho_0 (t) \right] k_1 (t) + \left[ \rho_1 (t) - \rho_0 (t) \right] k_2 (t) \right\} ,
\end{array}
\tag{6.268}
$$

$$
k_n (t) = c_n^{(0)} (t) + c_n^{(1)} (t) , \qquad n = 1, 2 .
\tag{6.269}
$$

$$n \geq 2$$ 的系数不直接进入 $$\langle \rho \rangle$$，但它们经 Eqs. (6.257) 与 (6.258) 与 $$n = 1 , 2$$ 耦合，间接参与。Eq. (6.268) 附带一条现成检验，$$N = 1$$ 时 $$k_2 = 0$$、$$k_1 = 1 - p_0 e^{-t/\lambda_0} - p_1 e^{-t/\lambda_1}$$，Eq. (6.268) 精确退化成 Eq. (6.239)。

数值结论分两层。对三个算例整体，书中报告的结果是满意的：小时间只需极少的展开项即达精度。$$N = 1$$ 的解析结果 Eq. (6.239) 在 $$t < 1$$ 相当准确，更长时间上明显劣化。随 $$N$$ 增大的收敛形态分三段，小时间快，中等时间转慢，长时间振荡收敛。书内把这一形态归因于精确的 $$Q_i (\rho , t)$$ 作为 $$\rho$$ 的函数在小时间相当光滑，几项 Legendre 多项式足以表示，随时间推移分布长出越来越尖的峰，固定形状的多项式基追不上；改用能贴合这座峰的定制展开函数，长时间收敛当可改善。前两个算例另有一层，它们存在解析解，数值方法随 $$N$$ 的收敛正是对照这些解析解核验的。

解析解来自本节最后一块内容，一类可用标准 Laplace 变换求解的 $$F_i$$。重新面对 Eqs. (6.192) 至 (6.194) 本身，此处重新编号为 Eqs. (6.273) 至 (6.275)，状态概率的关系 Eq. (6.195) 与平稳统计下的常数解 Eq. (6.208) 重新编号为 Eqs. (6.276) 与 (6.277)。积分 Eq. (6.276) 要存在，$$P_i$$ 必须在 $$\rho \to \pm\infty$$ 处消失，故有特征线（characteristics）从无穷远发出时其上边界值取零。本小节的限定有两条，统计平稳，$$\lambda_0$$、$$\lambda_1$$ 为常数；$$F_i$$ 与时间无关。对时间做 Laplace 变换，初条件的 $$\delta$$ 函数变成右端源项，

$$
\left( s + \frac{1}{\lambda_0} \right) \tilde{P}_0 - \frac{\partial}{\partial \rho} \left( F_0 \tilde{P}_0 \right) = \frac{\tilde{P}_1}{\lambda_1} + p_0 \delta (\rho - \hat{\rho}) ,
\tag{6.278}
$$

$$
\left( s + \frac{1}{\lambda_1} \right) \tilde{P}_1 - \frac{\partial}{\partial \rho} \left( F_1 \tilde{P}_1 \right) = \frac{\tilde{P}_0}{\lambda_0} + p_1 \delta (\rho - \hat{\rho}) ,
\tag{6.279}
$$

$$s$$ 是变换变量，$$\tilde{P}_i (\rho , s)$$ 是 $$P_i (\rho , t)$$ 的变换。此处取了非随机初条件

$$
\hat{\rho}_0 = \hat{\rho}_1 = \hat{\rho} ,
\tag{6.280}
$$

纯为压缩代数，$$\hat{\rho}_0 \neq \hat{\rho}_1$$ 的推广没有障碍。于是 Eqs. (6.278) 与 (6.279) 在 $$\rho \neq \hat{\rho}$$ 处齐次，编号 Eqs. (6.281) 与 (6.282)，配上注入点的一条间断要求与一条积分条件，

$$
F_i (\hat{\rho}) \left[ \tilde{P}_i (\hat{\rho}^- , s) - \tilde{P}_i (\hat{\rho}^+ , s) \right] = p_i , \qquad i = 0, 1 ,
\tag{6.283}
$$

$$
\int_{-\infty}^{\infty} d\rho \, \tilde{P}_i (\rho , s) = \frac{p_i}{s} .
\tag{6.284}
$$

Eq. (6.283) 是初条件 $$\delta$$ 函数经变换后在 $$\rho = \hat{\rho}$$ 处留下的跳变份额，积分条件 Eq. (6.284) 是 Eq. (6.276) 的变换，式写 Eq. (6.283) 时假定了 $$F_i (\rho)$$ 在 $$\rho = \hat{\rho}$$ 连续，$$F_i$$ 有间断时的推广直截了当。用 Eq. (6.281) 消去 Eq. (6.282) 里的 $$\tilde{P}_1$$，得 $$\tilde{P}_0$$ 的二阶方程

$$
\begin{array}{l}
\frac{\partial}{\partial \rho} \left[ F_1 \frac{\partial}{\partial \rho} \left( F_0 \tilde{P}_0 \right) \right] - \left( s + \frac{1}{\lambda_1} \right) \frac{\partial}{\partial \rho} \left( F_0 \tilde{P}_0 \right) - \left( s + \frac{1}{\lambda_0} \right) \frac{\partial}{\partial \rho} \left( F_1 \tilde{P}_0 \right) \\
+ s \left( s + \frac{1}{\lambda_0} + \frac{1}{\lambda_1} \right) \tilde{P}_0 = 0 , \qquad \rho \neq \hat{\rho} .
\end{array}
\tag{6.285}
$$

一般 $$F_i (\rho)$$ 下这是变系数方程，无一般解。限定子类

$$
F_i (\rho) = a_i F (\rho) ,
\tag{6.286}
$$

两个动力学函数有共同的 $$\rho$$ 依赖、只差常数因子，方程就可解了。作换元

$$
r (\rho) = \int_{\hat{\rho}}^{\rho} \frac{d\rho'}{F (\rho')} , \qquad \tilde{R}_0 (r , s) = F (\rho) \tilde{P}_0 (\rho , s) ,
\tag{6.287}
$$

Eq. (6.285) 化成常系数方程

$$
a_0 a_1 \frac{\partial^2 \tilde{R}_0}{\partial r^2} - \left[ \left( a_0 + a_1 \right) s + \frac{a_0}{\lambda_1} + \frac{a_1}{\lambda_0} \right] \frac{\partial \tilde{R}_0}{\partial r} + s \left( s + \frac{1}{\lambda_0} + \frac{1}{\lambda_1} \right) \tilde{R}_0 = 0 , \qquad r \neq 0 ,
\tag{6.288}
$$

$$r = 0$$ 对应注入点 $$\rho = \hat{\rho}$$。通解为

$$
\tilde{R}_0 (r , s) = A_0 (s) e^{\alpha (s) r} + B_0 (s) e^{\beta (s) r} ,
\tag{6.289}
$$

两个指数由特征方程给出，

$$
\begin{array}{l}
2 a_0 a_1 \gamma (s) = \left( a_0 + a_1 \right) s + \frac{a_0}{\lambda_1} + \frac{a_1}{\lambda_0} \\
\pm \left[ \left( a_0 - a_1 \right)^2 s^2 + 2 \left( a_0 - a_1 \right) \left( \frac{a_0}{\lambda_1} - \frac{a_1}{\lambda_0} \right) s + \left( \frac{a_0}{\lambda_1} + \frac{a_1}{\lambda_0} \right)^2 \right]^{1/2} ,
\end{array}
\tag{6.290}
$$

$$\gamma = \alpha$$ 对应加号，$$\gamma = \beta$$ 对应减号。$$a_0$$、$$a_1$$ 皆正时 $$\alpha$$、$$\beta > 0$$，皆负时 $$\alpha$$、$$\beta < 0$$，两常数异号时 $$\alpha$$、$$\beta$$ 的符号还依赖 $$\lambda_0$$、$$\lambda_1$$ 与变换变量 $$s$$ 的取值。

回到 $$\tilde{P}_0$$ 与 $$\rho$$ 变量，按注入点把 $$\rho$$ 空间分成左右两半，

$$
F (\rho) \tilde{P}_0 (\rho , s) = \left\{ \begin{array}{ll}
A_0^{+} (s) e^{\alpha (s) r (\rho)} + B_0^{+} (s) e^{\beta (s) r (\rho)} , & \rho > \hat{\rho} , \\
A_0^{-} (s) e^{\alpha (s) r (\rho)} + B_0^{-} (s) e^{\beta (s) r (\rho)} , & \rho < \hat{\rho} ,
\end{array} \right.
\tag{6.291}
$$

$$\tilde{P}_1$$ 的算式完全对称，常数换成 $$A_1^{\pm}$$、$$B_1^{\pm}$$，编号 Eq. (6.292)。Eqs. (6.291) 与 (6.292) 含八个待定常数。Eqs. (6.281) 与 (6.282) 的一致性要求

$$
A_1^{\pm} (s) = \lambda_1 \left[ s + \frac{1}{\lambda_0} - a_0 \alpha (s) \right] A_0^{\pm} (s) ,
\tag{6.293}
$$

$$B_1^{\pm} (s)$$ 的算式把 $$\alpha$$ 换成 $$\beta$$，编号 Eq. (6.294)。间断要求 Eq. (6.283) 在 $$r = 0$$ 处读出

$$
a_i \left[ A_i^{-} (s) + B_i^{-} (s) - A_i^{+} (s) - B_i^{+} (s) \right] = p_i , \qquad i = 0, 1 ,
\tag{6.295}
$$

积分条件 Eq. (6.284) 换到 $$r$$ 变量，注意 $$d\rho = F \, dr$$、$$F \tilde{P}_i$$ 即被积的量，读出

$$
\begin{array}{l}
\left[ e^{\alpha (s) r_+} - 1 \right] \frac{A_i^{+} (s)}{\alpha (s)} + \left[ e^{\beta (s) r_+} - 1 \right] \frac{B_i^{+} (s)}{\beta (s)} \\
+ \left[ 1 - e^{\alpha (s) r_-} \right] \frac{A_i^{-} (s)}{\alpha (s)} + \left[ 1 - e^{\beta (s) r_-} \right] \frac{B_i^{-} (s)}{\beta (s)} = \frac{p_i}{s} , \qquad i = 0, 1 ,
\end{array}
\tag{6.296}
$$

其中

$$
r_- = \int_{\hat{\rho}}^{\rho_{min}} \frac{d\rho}{F (\rho)} , \qquad r_+ = \int_{\hat{\rho}}^{\rho_{max}} \frac{d\rho}{F (\rho)} ,
\tag{6.297}
$$

$$\rho_{min}$$ 与 $$\rho_{max}$$ 是使换元 Eq. (6.287) 可逆的最大区间的两端，这要求 $$F (\rho)$$ 在区间内不变号，约定取 $$F \geq 0$$。Eqs. (6.270) 与 (6.271) 两例有 $$\rho_{min} = 0$$、$$\rho_{max} = \infty$$，第三例 Eq. (6.272) 不属于 Eq. (6.286) 的类。利用两条恒等式

$$
\left( \frac{\alpha}{s} - \frac{1}{a_0} \right) \left( a_0 \beta - s \right) = \left( \frac{\beta}{s} - \frac{1}{a_0} \right) \left( a_0 \alpha - s \right) = \frac{1}{\lambda_0} \left( \frac{1}{a_1} - \frac{1}{a_0} \right) ,
\tag{6.298}
$$

另一条把指标 0 与 1 对调，编号 Eq. (6.299)，两条恒等式都可由 Eq. (6.290) 的根之和与根之积整理得出。八个常数由 Eqs. (6.293) 至 (6.296) 共八条条件定出，

$$
A_0^{-} (s) = - \left( \frac{e^{\alpha r_+}}{e^{\alpha r_+} - e^{\alpha r_-}} \right) g_0 (s) ,
\tag{6.300}
$$

$$
B_0^{-} (s) = \left( \frac{e^{\beta r_+}}{e^{\beta r_+} - e^{\beta r_-}} \right) h_0 (s) ,
\tag{6.301}
$$

$$A_0^{+}$$ 与 $$B_0^{+}$$ 的算式由同一对式子把 $$r_-$$ 与 $$r_+$$ 对调给出，编号 Eqs. (6.302) 与 (6.303)，其中

$$
g_0 (s) = \frac{p_0 \alpha (s) \left[ a_0 \beta (s) - s \right]}{a_0 \left[ \alpha (s) - \beta (s) \right] s} ,
\tag{6.304}
$$

$$
h_0 (s) = \frac{p_0 \beta (s) \left[ a_0 \alpha (s) - s \right]}{a_0 \left[ \alpha (s) - \beta (s) \right] s} .
\tag{6.305}
$$

$$A_1^{\pm}$$ 与 $$B_1^{\pm}$$ 由 Eqs. (6.300) 至 (6.305) 把状态指标 0 与 1 对调得到。至此 $$\tilde{P}_i$$ 完全定出，剩反演。一般情形书中未能找到解析反演，但多数物理情形有 $$r_- = -\infty$$ 或 $$r_+ = \infty$$ 至少其一旦成立，Eqs. (6.270) 与 (6.271) 两例正是如此，常数随之化简，四种情形皆可解析反演。书中给出 $$\alpha$$、$$\beta > 0$$ 情形的显式结果，此时 $$A_i^{+} = B_i^{+} = 0$$，$$\rho > \hat{\rho}$$ 的半支恒为零，$$a_i > 0$$ 时任意实现的解只减不增，本就不该有分布漏到注入点上方，剩下

$$
F (\rho) \tilde{P}_0 (\rho , s) = \left\{ \begin{array}{ll}
- g_0 (s) e^{\alpha (s) r (\rho)} + h_0 (s) e^{\beta (s) r (\rho)} , & \rho < \hat{\rho} , \\
0 , & \rho > \hat{\rho} ,
\end{array} \right.
\tag{6.306}
$$

$$r$$、$$\alpha$$、$$\beta$$、$$g_0$$、$$h_0$$ 见 Eqs. (6.287)、(6.290)、(6.304) 与 (6.305)。Eq. (6.306) 用任何稍全的 Laplace 反演表即可反演，结果是

$$
\begin{array}{l}
P_0 (\rho , t) = \frac{p_0 \exp \left[ r (\rho) / \left( a_0 \lambda_0 \right) \right]}{a_0 \left( a_0 - a_1 \right) F (\rho)} \Bigg\{ \delta \left( \theta_0 \right) \\
+ \left[ \frac{a_0 a_1 \theta_1}{\lambda_0 \lambda_1} \left[ I_2 (u) - I_0 (u) \right] + \frac{a_0}{\lambda_0} I_0 (u) \right] H \left( \theta_0 \right) \left[ 1 - H \left( \theta_1 \right) \right] \exp \left[ \left( \frac{a_1}{\lambda_0} - \frac{a_0}{\lambda_1} \right) \theta_0 \right] \Bigg\} ,
\end{array}
\tag{6.307}
$$

$$H (z)$$ 与 $$\delta (z)$$ 含义如前，$$I_i (z)$$ 是修正贝塞尔函数（modified Bessel function），

$$
\theta_0 = \frac{a_0 t + r (\rho)}{a_0 \left( a_0 - a_1 \right)} , \qquad \theta_1 = \frac{a_1 t + r (\rho)}{a_1 \left( a_0 - a_1 \right)} ,
\tag{6.308}
$$

$$
u = \left( \frac{2 a_0 a_1 \lvert \theta_0 \theta_1 \rvert}{\lambda_0 \lambda_1} \right)^{1/2} .
\tag{6.309}
$$

$$P_1 (\rho , t)$$ 由 Eq. (6.307) 把状态指标 0 与 1 对调得到。

Eq. (6.307) 的结构可以读清楚。换元 Eq. (6.287) 把实现方程 Eq. (6.190) 化成匀速运动，$$dr/dt = -a_i$$，$$\theta_0 = 0$$ 与 $$\theta_1 = 0$$ 各给出全程状态 0 与全程状态 1 的特征线，$$r = -a_0 t$$ 与 $$r = -a_1 t$$。$$\delta \left( \theta_0 \right)$$ 项正是换元式里的无跳变项，在特征线上指数因子 $$r / \left( a_0 \lambda_0 \right)$$ 成为 $$-t/\lambda_0$$，前置分母是 $$\delta$$ 函数复合宗量的雅可比，与 Eq. (6.213) 的第一项逐字对应。连续项由两个 Heaviside 因子限制在两条特征线之间的楔形区域，对应至少跳变过一次的实现，修正贝塞尔函数来自指数型等待时间的反复卷积（convolution），跳变次数不设上限，振幅里的指数因子记录两态交替驻留的时间账。VD 问题 Eq. (6.270) 对应 $$F (\rho) = \rho^2$$、$$r (\rho) = 1/\hat{\rho} - 1/\rho$$，落在 Eq. (6.286) 的类里，Eq. (6.307) 与 VD 用格林函数技巧得到的 Bessel 函数表示解析解同类，本节的 Laplace 路线把它重新导出。这就闭合了本节开头的那个环，主方程数值框架的收敛快慢，前两个算例正是对照这组解析解核验的，第三个算例则展示了框架在无解析解场合的独立工作能力。

收束全节。第三篇把 Liouville 主方程立成精确方程时，它是一个无限维的封闭方程组，此后各篇对它做的都是近似，把无限维压成少数矩的封闭方程。本节走的是另一条路，不近似方程本身，而是把这条精确方程组变成可计算的方案，取矩把偏微分方程化成无穷多条系数常微分方程，展开与截断把它们压成 $$2N$$ 条，误差全部来自截断，阶数可升，收敛有基准可查。两个简化假设下方案最简，撤掉假设后的一般框架多出 $$\delta$$ 源项与一般上下界函数，弱形式与展开程序原样走通，最终系数方程逐条退回简化情形，这套构造对马尔可夫统计与非线性动力学的普遍形态是稳固的。最低阶 $$N = 1$$ 给出可以手算的封闭近似，小时间精确，长时间定性可用；数值实验给出小时间快收敛、长时间振荡收敛的形态，改进空间指向展开函数的定制。受限的一类 $$F_i = a_i F (\rho)$$ 全程解析可解，VD 的二次问题位列其中，开节的问题在此拿到了自己的精确解，数值方法也在与它的对照中完成检验。对蒙卡背景的读者，本节的信息是，随机混合的系综平均不必依赖逐实现模拟，它可以按确定性的 $$2N$$ 维初值问题直接算出，方差一节要用到的各阶矩同样由这套矩机器供给，全系列散落的方法线到此收拢。

## 五、系综矩与方差方程（书外延伸：Pomraning 1996）

本节超出原书范围，素材是一篇期刊论文，G. C. Pomraning 的 The variance in stochastic transport problems with Markovian mixing，Journal of Quantitative Spectroscopy and Radiative Transfer 1996 年第 56 卷第 5 期，第 629 至 646 页。原书 1991 年出版，这篇论文是作者书成之后对同一问题族中方差部分的专门推进，原书没有这部分内容，出处层级特此交代。收进系列的理由在第一节已经埋下，实现间方差这条线，第一篇播种，第三篇的矩方程让它露头，本节正式收拢。本节公式为行文方便按原书 6.x 序列继续编号，内容与编号均属本篇对论文的转述，非原书内容，论文自身的公式号随文括注，便于对照原文。论文以 A 与 B 标记两种材料，对应系列此前的 0 与 1 两态，系综平均仍记 $$\langle \cdot \rangle$$。

论文的设定与第三篇同底。定常输运，无散射，两种互不溶混（immiscible）材料构成的二元随机混合物，混合统计取马尔可夫型。沿粒子流动方向取坐标 $$s$$，任一实现中粒子强度 $$\psi (s)$$ 满足

$$
\frac{d \psi}{d s} + \sigma (s) \psi (s) = S (s) , \qquad 0 \leq s < \infty , \qquad \psi (0) = \Gamma ,
\tag{6.310}
$$

（论文式 (8) 与 (9)）。$$\sigma$$ 与 $$S$$ 是离散随机变量，取值随 $$s$$ 处的材料在两套确定性数值之间切换，边界数据 $$\Gamma$$ 对每个实现相同，论文注明换成随初始材料而变的随机边界只增加代数细节。关心的量不止系综平均 $$\langle \psi \rangle$$。若不同实现的解彼此相差悬殊，均值一条信息不足以刻画问题，散布需要自己的度量，这就是方差（variance）

$$V = \langle \psi^2 \rangle - \langle \psi \rangle^2$$

（论文式 (2)），第一篇埋下的实现间方差在论文语言里就是这个量。论文的目标是给 $$\langle \psi \rangle$$ 与 $$V$$ 各立一套方程，并为强度场任意次幂的系综平均给出精确方程。

完整的统计描述在联合概率密度 $$P_i (\psi , s)$$，$$P_i \, d\psi$$ 定义为 $$s$$ 处材料为 $$i$$ 且解落在 $$\psi$$ 与 $$\psi + d\psi$$ 之间的联合概率。材料 $$i$$ 在场的条件下解的 $$n$$ 阶条件系综平均（conditional ensemble average）记 $$\psi_i^{(n)}$$，

$$
p_i (s) \psi_i^{(n)} (s) = \int_0^{\infty} d \psi \, \psi^n P_i (\psi , s) ,
\tag{6.311}
$$

（论文式 (10)），无条件矩按份额拼合，$$\langle \psi^n (s) \rangle = p_A \psi_A^{(n)} + p_B \psi_B^{(n)}$$（论文式 (11)）。马尔可夫混合下，无散射输运问题连同材料的混合构成一个联合马尔可夫过程（joint Markov process），论文注明这一观察最早出自 Vanderhaegen (1986)，于是 $$P_i (\psi , s)$$ 满足 Liouville 主方程，

$$
\frac{\partial P_i}{\partial s} - \frac{\partial}{\partial \psi} \left[ \left( \sigma_i \psi - S_i \right) P_i \right] = \frac{P_j}{\lambda_j} - \frac{P_i}{\lambda_i} , \qquad j \neq i ,
\tag{6.312}
$$

（论文式 (12)），主方程框架即第三篇立过的那一条。左边是材料 $$i$$ 内强度沿特征线的搬运，右边是混合切换，进入按对方转移长度的倒数 $$1 / \lambda_j$$ 计，离开按 $$1 / \lambda_i$$ 计。边界条件 $$P_i (\psi , 0) = p_i (0) \delta (\psi - \Gamma)$$（论文式 (13)），表达 $$s = 0$$ 处解的确定性。对 $$\psi$$ 积分一次回到份额方程 $$d p_i / d s = p_j / \lambda_j - p_i / \lambda_i$$（论文式 (14)），第二篇以来的马尔可夫统计关系。

主方程是无限维的，先解 $$P_i$$ 再按定义积分是绕远路。论文的捷径是乘 $$\psi^n$$ 积分，把密度函数消掉，得到逐态矩方程

$$
\frac{d \left( p_i \psi_i^{(n)} \right)}{d s} + n \sigma_i p_i \psi_i^{(n)} = n S_i p_i \psi_i^{(n-1)} + \frac{p_j \psi_j^{(n)}}{\lambda_j} - \frac{p_i \psi_i^{(n)}}{\lambda_i} , \qquad j \neq i ; \quad n = 1, 2, \ldots
\tag{6.313}
$$

（论文式 (16)），约定 $$\psi_i^{(0)} = 1$$，边界条件 $$\psi_i^{(n)} (0) = \Gamma^n$$（论文式 (17)）。逐项看，左边第一项是材料 $$i$$ 内加权矩 $$p_i \psi_i^{(n)}$$ 沿 $$s$$ 的变化，第二项是材料内输运衰减，$$n$$ 阶矩的衰减率是 $$n \sigma_i$$，因子 $$n$$ 来自 $$\psi^n$$ 乘特征线系数；右端第一项是材料内源，把 $$(n-1)$$ 阶矩抬升成 $$n$$ 阶矩的贡献，右端后两项是混合切换，在 $$i$$ 态的实现按 $$1 / \lambda_i$$ 损失，从 $$j$$ 态进入的按 $$1 / \lambda_j$$ 收益。

闭合方式是这组方程最要紧的结构。对固定 $$n$$，Eq. (6.313) 是 $$\psi_A^{(n)}$$ 与 $$\psi_B^{(n)}$$ 的两条联立方程，非齐次项只含低一阶的矩，无源问题里连这一项也没有。整个层级按 $$n$$ 从 1 起逐层推进，解第 $$n$$ 层只用第 $$n-1$$ 层的结果，马尔可夫混合保证层级严格闭合，不引入任何截断近似。论文强调由此解出的 $$\langle \psi \rangle$$ 与 $$V$$ 对所论问题是精确的，适用范围是无散射、马尔可夫混合、二元互不溶混混合物，对 $$\sigma_i$$、$$S_i$$、$$\lambda_i$$ 的任意空间依赖都成立。

两条逐态方程不便直接读出物理量，论文换成两个组合变量（论文式 (21) 与 (22)），无条件矩与互相关项（cross-correlation term）

$$
\langle \psi^n \rangle = p_A \psi_A^{(n)} + p_B \psi_B^{(n)} , \qquad \chi^{(n)} = \sqrt{p_A p_B} \left( \psi_A^{(n)} - \psi_B^{(n)} \right) ,
\tag{6.314}
$$

$$\chi^{(n)}$$ 量两态条件矩的分离程度，前因子 $$\sqrt{p_A p_B}$$ 保证两条方程的耦合系数对称，反解回逐态矩的式子见论文式 (23) 与 (24)。参数引进一批（论文式 (26) 至 (29)），平均截面与平均源为 $$\langle \sigma \rangle = p_A \sigma_A + p_B \sigma_B$$ 与 $$\langle S \rangle = p_A S_A + p_B S_B$$，截面差与源差的加权为

$$
\nu = \sqrt{p_A p_B} \left( \sigma_A - \sigma_B \right) , \qquad T = \sqrt{p_A p_B} \left( S_A - S_B \right) ,
\tag{6.315}
$$

再配上交叉组合与阶数相关的衰减率

$$
\widehat{S} = p_A S_B + p_B S_A , \qquad \sigma_n = n \sigma_c + \frac{1}{\lambda_c} , \qquad \sigma_c = p_A \sigma_B + p_B \sigma_A , \qquad \frac{2}{\lambda_c} = \frac{1}{p_A \lambda_B} + \frac{1}{p_B \lambda_A} ,
\tag{6.316}
$$

（论文式 (31) 至 (33)）。$$\lambda_c$$ 是马尔可夫统计的关联长度（correlation length），两个转移长度倒数的份额加权平均，第三篇的 $$\lambda_c$$ 即此物；$$\sigma_c$$ 在论文原文中直接写 $$p_A \sigma_B + p_B \sigma_A$$，本节为行文简便给它一个记号。

两态方程相加、按 $$\sqrt{p_j / p_i}$$ 加权相减，再用份额方程与关联长度定义把中间式里的括号项逐项消去（论文的中间式是它的式 (30)），得到对任意 $$n$$ 封闭的方程组，

$$
\frac{d \langle \psi^n \rangle}{d s} + n \langle \sigma \rangle \langle \psi^n \rangle + n \nu \chi^{(n)} = n \langle S \rangle \langle \psi^{n-1} \rangle + n T \chi^{(n-1)} ,
\tag{6.317}
$$

$$
\frac{d \chi^{(n)}}{d s} + \sigma_n \chi^{(n)} + n \nu \langle \psi^n \rangle = n \widehat{S} \chi^{(n-1)} + n T \langle \psi^{n-1} \rangle ,
\tag{6.318}
$$

（论文式 (25) 与 (34)），边界条件 $$\langle \psi^n (0) \rangle = \Gamma^n$$、$$\chi^{(n)} (0) = 0$$（论文式 (35)），约定 $$\langle \psi^0 \rangle = 1$$、$$\chi^{(0)} = 0$$。两条方程逐项成对：均值方程里 $$n \langle \sigma \rangle \langle \psi^n \rangle$$ 是平均介质的输运衰减，$$n \nu \chi^{(n)}$$ 是涨落通道，两态截面不同时才存在；右端源同样分成平均源与源涨落两条。$$\chi$$ 方程里自身衰减率 $$\sigma_n$$ 随阶数增长，$$n \sigma_c$$ 是两态交叉输运差异，$$1 / \lambda_c$$ 是混合切换的抹平，与均值的耦合 $$n \nu \langle \psi^n \rangle$$ 和均值方程的 $$n \nu \chi^{(n)}$$ 互为镜像。

写出最低两级，论文把 $$\chi^{(1)}$$ 简记为 $$\chi$$，把 $$\chi^{(2)}$$ 简记为 $$\theta$$。$$n = 1$$ 时

$$
\frac{d \langle \psi \rangle}{d s} + \langle \sigma \rangle \langle \psi \rangle + \nu \chi = \langle S \rangle , \qquad \frac{d \chi}{d s} + \sigma_1 \chi + \nu \langle \psi \rangle = T ,
\tag{6.319}
$$

（论文式 (36) 与 (37)），边界条件 $$\langle \psi (0) \rangle = \Gamma$$、$$\chi (0) = 0$$。两条封闭方程解出系综平均，$$\chi$$ 是辅助变量，这一组与第三篇从主方程导出的均值方程组是同一组方程。$$n = 2$$ 时

$$
\frac{d \langle \psi^2 \rangle}{d s} + 2 \langle \sigma \rangle \langle \psi^2 \rangle + 2 \nu \theta = 2 \langle S \rangle \langle \psi \rangle + 2 T \chi , \qquad \frac{d \theta}{d s} + \sigma_2 \theta + 2 \nu \langle \psi^2 \rangle = 2 \widehat{S} \chi + 2 T \langle \psi \rangle ,
\tag{6.320}
$$

（论文式 (38) 与 (39)），边界条件 $$\langle \psi^2 (0) \rangle = \Gamma^2$$、$$\theta (0) = 0$$。一阶方程组的解作为二阶方程组的源，整个计算是一个两级流水线，先解 Eq. (6.319) 得 $$\langle \psi \rangle$$ 与 $$\chi$$，再解 Eq. (6.320) 得 $$\langle \psi^2 \rangle$$ 与 $$\theta$$，方差由定义合成，即第三篇 Eq. (3.138)（第三篇）的那条定义。

把 $$V$$ 直接请进方程组更能看清均值与方差的耦合。Eq. (6.319) 的第一条乘 $$\langle \psi \rangle$$ 与 Eq. (6.320) 的第一条相减，第二条把 $$\langle \psi^2 \rangle$$ 换成 $$V + \langle \psi \rangle^2$$，得

$$
\frac{d V}{d s} + 2 \langle \sigma \rangle V + 2 \nu \theta = 2 \left( \nu \langle \psi \rangle + T \right) \chi , \qquad \frac{d \theta}{d s} + \sigma_2 \theta + 2 \nu V = 2 \left( \widehat{S} \chi + T \langle \psi \rangle - \nu \langle \psi \rangle^2 \right) ,
\tag{6.321}
$$

（论文式 (43) 与 (44)），边界条件 $$V (0) = \theta (0) = 0$$（论文式 (45)）。均值与方差两组方程的耦合结构至此完全清楚，Eq. (6.319) 独立可解，Eq. (6.321) 的源完全由第一组的解供给，方差不需要均值之外另外的输入。

系数不随 $$s$$ 变化时论文给出四个可以手算的精确结果，作为后文渐近近似的对照基准（论文式 (48)、(53)、(57) 与 (66)）。无限介质深处

$$
\langle \psi \rangle_{\infty} = \frac{\sigma_1 \langle S \rangle - \nu T}{\sigma_1 \langle \sigma \rangle - \nu^2} ,
\tag{6.322}
$$

源自由问题里粒子平均自由程（mean free path）$$\ell$$，按粒子平均走过的碰撞距离定义，$$\ell$$ 等于 $$\langle \psi \rangle$$ 的空间积分除以 $$\Gamma$$，

$$
\ell = \frac{\sigma_1}{\sigma_1 \langle \sigma \rangle - \nu^2} ,
\tag{6.323}
$$

论文对这两条的右端逐一验证非负。此外还给出无限介质方差 $$V_{\infty}$$ 与源自由问题空间积分方差的表达式（论文式 (57) 与 (66)），同样验证非负。方差是天然非负的量，精确结果不容许负值，这两条记录后文马上要用。

论文的第二个主题是稀释极限（dilution limit），少量不透明材料混入大量透明材料。取 A 为稀疏的不透明材料，极限用标度定量（论文式 (67)），

$$
p_A \rightarrow \epsilon^2 p_A , \qquad \sigma_A \rightarrow \frac{\sigma_A}{\epsilon^2} , \qquad S_A \rightarrow \frac{S_A}{\epsilon^2} ,
\tag{6.324}
$$

$$p_B$$、$$\sigma_B$$、$$S_B$$ 保持 $$O(1)$$，$$\epsilon$$ 是形式小参数，最终取 1。份额压低两个量级，截面与源抬高两个量级，A 以小概率出现，一出现就强烈起作用，这份标度与第四篇渐近极限的标度同族。由份额方程推出 $$\lambda_A = O(\epsilon^2)$$、$$\lambda_B = O(1)$$，进而 $$\lambda_c = O(\epsilon^2)$$，$$\langle \sigma \rangle$$ 与 $$\langle S \rangle$$ 为 $$O(1)$$，$$\nu$$ 与 $$T$$ 为 $$O(1/\epsilon)$$，$$\sigma_n$$ 与 $$\widehat{S}$$ 为 $$O(1/\epsilon^2)$$（论文式 (68) 至 (71)）。

均值方程先走一遍这套程序。对标度后的 Eq. (6.319) 按 $$\epsilon$$ 幂展开，最低两阶给出 $$\chi_0 = 0$$ 与 $$\chi_1 = (T - \nu \langle \psi \rangle_0) / \sigma_1$$，代回均值方程消去 $$\chi$$，再把一阶修正乘 $$\epsilon$$ 加回、重新聚合成 $$\langle \psi \rangle$$ 本身（论文式 (76) 至 (85)），得到

$$
\frac{d \langle \psi \rangle}{d s} + \sigma_{eff} \langle \psi \rangle = S_{eff} + O \left( \epsilon^2 \right) ,
\tag{6.325}
$$

（论文式 (86)），

$$
\sigma_{eff} = \langle \sigma \rangle - \frac{\nu^2}{\sigma_1} , \qquad S_{eff} = \langle S \rangle - \frac{\nu T}{\sigma_1} .
\tag{6.326}
$$

（论文式 (87) 与 (88)）。经典输运形式，截面与源换成计及随机性的有效参数，这就是重整化（renormalized）输运方程。用原始参数写开（论文式 (89) 与 (90)），

$$
\sigma_{eff} = \frac{\langle \sigma \rangle + \sigma_A \sigma_B \lambda_c}{1 + \sigma_c \lambda_c} , \qquad S_{eff} = \frac{\langle S \rangle + \left( p_A \sigma_B S_A + p_B \sigma_A S_B \right) \lambda_c}{1 + \sigma_c \lambda_c} .
\tag{6.327}
$$

$$\sigma_{eff}$$ 的这条显式与第三篇简化模型的 Eqs. (3.151) 与 (3.160)（第三篇）逐字同型，也就是第四篇重整化方程在无散射极限下退回的那组系数。

论文用三条检验说明这条均值方程极其稳健。分子分母是非负量的组合，任何参数下 $$\sigma_{eff}$$ 与 $$S_{eff}$$ 非负，解不出负的 $$\langle \psi \rangle$$；$$\lambda_c \rightarrow 0$$ 时退化为原子混合（atomic mix），恰是该极限的正确描述；无限介质深解与平均自由程分别同精确结果 Eqs. (6.322) 与 (6.323) 逐字相符，且这两条核对不依赖 $$\epsilon$$ 小，问题远离渐近极限时照样成立。

方差方程走同一套程序。对标度后的 Eq. (6.321) 按 $$\epsilon$$ 幂展开，$$\theta_0 = 0$$，$$\theta_1$$ 与 $$\theta_2$$ 从低阶代数方程解出，代回后把 $$V_1$$ 的方程乘 $$\epsilon$$ 与 $$V_0$$ 的方程合并（论文式 (91) 至 (104)），得到方差的重整化方程

$$
\frac{d V}{d s} + \Sigma V = Q + O \left( \epsilon^2 \right) ,
\tag{6.328}
$$

（论文式 (105)），

$$
\Sigma = 2 \left( \langle \sigma \rangle - \frac{2 \nu^2}{\sigma_2} \right) , \qquad Q = \frac{4 \nu}{\sigma_1 \sigma_2} \left( \nu \langle \psi \rangle - T \right) \left( \sigma_1 \langle \psi \rangle + \widehat{S} \right) - \frac{2}{\sigma_1} \left( \nu^2 \langle \psi \rangle^2 - T^2 \right) .
\tag{6.329}
$$

（论文式 (106) 与 (107)）。结构上这是经典形态的输运方程，有效截面 $$\Sigma$$，源 $$Q$$，而 $$Q$$ 只依赖 $$\langle \psi \rangle$$，方差方程挂在均值方程后面单独可解，两步流水线先均值后方差。$$\Sigma$$ 写开成

$$
\Sigma = \frac{2 \left( \langle \sigma \rangle + 2 \sigma_A \sigma_B \lambda_c \right)}{1 + 2 \sigma_c \lambda_c} ,
\tag{6.330}
$$

（论文式 (109)），分子分母全为正，任何参数下非负。

问题出在 $$Q$$ 的符号，这是本节最要紧的一处转折。$$Q$$ 的一般表达式并不保证非负。论文给了一个反例，取 $$\langle \psi \rangle = 0$$ 的情形，比如无入射强度问题（$$\Gamma = 0$$）的边界处，$$Q$$ 化为 $$\frac{2T}{\sigma_1 \sigma_2} \left( \sigma_2 T - 2 \nu \widehat{S} \right)$$（论文式 (136)）；当 $$S_A$$ 略大于 $$S_B$$ 而 $$\sigma_A \gg \sigma_B$$ 时，第一个因子为正，第二个为负，$$Q < 0$$，边界附近立刻给出 $$V < 0$$。$$S_A$$ 与 $$S_B$$ 相近又与渐近标度要求的 $$S_A \gg S_B$$ 相悖，所以这个反例是原型方程离开适用极限之后的失效，渐近极限内它仍应给出非负方差。论文归纳原型方差方程的三条性质：可以预言负方差；无限介质解 $$V_{\infty}$$ 精确，与精确结果在所有情形相符；源自由问题的空间积分方差一般算错，只在渐近极限内与精确值一致。均值方程享有的稳健性，原型方差方程不具备。

修复用渐近等价（asymptotic equivalence）论证。把 $$Q$$ 按标度分组，

$$
Q = \frac{2}{\sigma_1 \sigma_2 \lambda_c} \left( \nu \langle \psi \rangle - T \right)^2 + \frac{4 \epsilon^2}{\sigma_1 \sigma_2} \left( \nu \langle \psi \rangle - T \right) \left( \nu \langle S \rangle - \langle \sigma \rangle T \right) ,
\tag{6.331}
$$

（论文式 (108) 与 (148)），第一项 $$O(1)$$，带 $$\epsilon^2$$ 的第二项 $$O(\epsilon^2)$$，$$\epsilon^2$$ 因子是论文特意插入的记号，标出两项的量级差。既然方程本身自带 $$O(\epsilon^2)$$ 误差，这个 $$O(\epsilon^2)$$ 项换成任何别的 $$O(\epsilon^2)$$ 项都不加大误差，渐近一致的改动自由度就在这里。第一步，小项里的 $$\langle \psi \rangle$$ 换成 $$S_{eff} / \sigma_{eff}$$，无限介质解正是这个值，替换不破坏 $$V_{\infty}$$ 的精确性，再用论文的恒等式（其式 (140)）

$$
\frac{\nu S_{eff}}{\sigma_{eff}} - T = \frac{1}{\sigma_{eff}} \left( \nu \langle S \rangle - \langle \sigma \rangle T \right) ,
\tag{6.332}
$$

小项聚成平方，

$$
Q = \frac{2}{\sigma_1 \sigma_2} \left[ \frac{1}{\lambda_c} \left( \nu \langle \psi \rangle - T \right)^2 + \frac{2 \epsilon^2}{\sigma_{eff}} \left( \nu \langle S \rangle - \langle \sigma \rangle T \right)^2 \right] ,
\tag{6.333}
$$

（论文式 (149)）。两项皆非负，负方差的根源已经消除，但空间积分方差还没归位。第二步，添一个非负项，要求它在无限介质处为零以保住 $$V_{\infty}$$，又要把空间积分方差推向精确值，

$$
Q = \frac{2}{\sigma_1 \sigma_2} \left[ \frac{1}{\lambda_c} \left( \nu \langle \psi \rangle - T \right)^2 + \frac{2 \epsilon^2}{\sigma_{eff}} \left( \nu \langle S \rangle - \langle \sigma \rangle T \right)^2 \right] + \frac{2 \nu^2 \epsilon^2 K}{\sigma_1 \sigma_2 \lambda_c} \left( \langle \psi \rangle - \frac{S_{eff}}{\sigma_{eff}} \right)^2 ,
\tag{6.334}
$$

（论文式 (150)）。$$K$$ 是无量纲正常数，量级须为 $$O(\epsilon^2)$$ 以维持渐近一致。横线在本节沿用论文习惯表示空间积分，空间积分方差记作 $$\overline{V}$$，源自由问题里带着这一项重算，得

$$
\overline{V} = \frac{\Gamma^2 \nu^2}{\sigma_1 \sigma_2 \sigma_{eff} \Sigma \lambda_c} \left( 1 + \epsilon^2 K \right) ,
\tag{6.335}
$$

（论文式 (151)），其中用到恒等式 $$1 / \lambda_c = 2 \sigma_1 - \sigma_2$$（论文式 (152)）。令它与精确结果相等，解出

$$
\epsilon^2 K = \frac{\left( \sigma_2 \langle \sigma \rangle - \nu^2 \right) \lambda_c}{\sigma_1 + \langle \sigma \rangle} , \qquad \sigma_2 \langle \sigma \rangle - \nu^2 = \sigma_1 \langle \sigma \rangle + \sigma_A \sigma_B \geq 0 ,
\tag{6.336}
$$

（论文式 (153) 与 (154)），右端全正保证 $$K \geq 0$$。取 $$\epsilon = 1$$ 并代入 $$K$$，方差源项定型为

$$
Q = \frac{2}{\sigma_1 \sigma_2} \left[ \frac{1}{\lambda_c} \left( \nu \langle \psi \rangle - T \right)^2 + \frac{2}{\sigma_{eff}} \left( \nu \langle S \rangle - \langle \sigma \rangle T \right)^2 \right] + \frac{2 \nu^2 K}{\sigma_1 \sigma_2 \lambda_c} \left( \langle \psi \rangle - \frac{S_{eff}}{\sigma_{eff}} \right)^2 , \quad K = \frac{\left( \sigma_2 \langle \sigma \rangle - \nu^2 \right) \lambda_c}{\sigma_1 + \langle \sigma \rangle} ,
\tag{6.337}
$$

论文把这同一内容合成单一表达式（其式 (155)）；印刷版该式末项漏掉公共因子 2/(σ₁σ₂)，与式 (150) 代入式 (153)、取 ε=1 的结果不符，本节按后一形式书写。改造完成后的总结有三条：渐近极限内误差 $$O(\epsilon^2)$$；任何参数下，尤其远离渐近极限时，无限介质解与源自由空间积分解都精确；$$\lambda_c \rightarrow 0$$ 时 $$Q$$ 消失，齐次边界条件给出 $$V \equiv 0$$，围绕原子混合均值的散布为零，这正是该极限的物理内容，每个实现给出同一个原子混合解，实现之间没有东西可散布。

方程解耦之后还有定解条件的归属问题。原始精确方程在 $$s = 0$$ 取 $$\langle \psi (0) \rangle = \Gamma$$ 与 $$V (0) = 0$$（论文式 (110)），重整化方程按推导是内区方程，先验上不能照搬。论文用边界层（boundary layer）分析收口，无源常系数问题在边界附近的精确解形如 $$\Gamma \left( \epsilon^2 p_A e^{-\sigma_A s / \epsilon^2} + p_B e^{-\sigma_B s} \right)$$（论文式 (111)），快速指数的厚度 $$O(\epsilon^2)$$，幅度也是 $$O(\epsilon^2)$$，都落在重整化方程自己的误差档里，边界层可以整体忽略；快速变量下的匹配确认原始边界条件可以原样交给重整化均值方程与方差方程，$$O(\epsilon^2)$$ 精度内不存在边界层（论文式 (110) 至 (131)）。解法要点于是完整，先解均值的重整化方程，再解方差的重整化方程，源项 $$Q$$ 吃均值的解，边界条件照搬精确问题的两条。

这条线与系列前面各篇的接口可以数出三处。与第四篇 4.4 节的重整化输运理论是亲缘关系，Eq. (6.327) 的 $$\sigma_{eff}$$ 与 LP 模型的有效截面同型，论文做的事相当于把第四篇只施于均值的重整化手法施于方差，方差也拿到了自己的重整化方程，有效截面 $$\Sigma$$ 与只吃均值的源 $$Q$$。与第三篇 Eqs. (3.132) 至 (3.138)（第三篇）是同一框架的两步接力，第三篇立了逐态矩方程 Eqs. (3.133) 与 (3.134)（第三篇）并给出方差定义 Eq. (3.138)（第三篇），本节的论文材料把逐态矩方程整理成均值与互相关项、二阶矩与 $$\theta$$ 的两层结构，方差从有定义的量变成有方程的量。与本篇第四节是机器与组装的关系，6.4 节的矩方法供给各阶矩，本节的方程把这些矩装配成均值与方差。对蒙卡背景的读者这条线的意义一句话可以说完，系综散布是随机介质蒙卡计算里的直接观测量，换一个实现算一次，$$k_{eff}$$ 或透射率的样本间漂移正是方差方程要算的东西。

论文结尾留下两条推广建议，都停在建议加文献引证的程度。含散射的版本，把矩方程 Eq. (6.313) 的源换成 $$S_i$$ 加散射进入项（论文式 (156)），文献里这条替换对 $$n = 1$$ 即均值方程已经过检验，稳健且精度合理；非马尔可夫的版本，把矩方程里的 $$\lambda_i$$ 换成 $$q_i \lambda_i$$（论文式 (157)），因子 $$q_i$$ 由弦长分布的拉普拉斯变换给出，指数弦长即马尔可夫情形时等于 1，这条同样只在 $$n = 1$$ 上验证过，无限介质解与平均自由程两条精确结果可以复现。论文自己把话说明白，这类替换属于经验修正，不存在把散射或非马尔可夫统计纳入主方程的简单精确类比，它们在高阶矩尤其方差上的精度未知，留作后续工作。第五篇撤掉马尔可夫假定后的话题在此相遇，那边停在均值层面，这里把它以问题的形式推进到方差层面。

收束全节。论文把第三篇露头的方差线走完了最后一段。任意阶矩的精确方程层级递推严格闭合，不引入截断，均值与方差各成一组方程，前者的解喂给后者当源，方差由均值与矩方程解出；稀释极限里两条方程都完成重整化，均值方程天然稳健，方差方程的原型会出负方差，渐近等价论证把它改造到位，非负方差、精确无限介质解、精确空间积分三条性质全部补齐。适用范围有明确限定，无散射、马尔可夫混合、二元互不溶混混合物，散射与非马尔可夫只有建议性的替换，方差层面的精度论文自陈未知。对蒙卡背景的读者，实现间散布这个直接观测量从此有了确定性的算法，与第四节的矩机器合起来，均值与散布两条都有方程可循，散落全系列的这条线到此收拢。

## 六、一个手算算例：均值与方差一起算

全系列的公式至此备齐，本节挑一组数字干净的参数，把均值与方差在同一个问题里各算一遍。算例是教学化构造，原书与 1996 论文都没有这个具体问题，参数为手算特意挑选；所有计算式落纸，读者可逐步复核。本节新引入的编号自 (6.338) 起，均为自制，内容是已有公式在本例参数下的代入结果。

构造如下。一维纯吸收棒，长 $$L = 1$$，左端入射 $$\Gamma = 1$$，介质内部无源。介质为两相马尔可夫混合，A 相是强吸收体，$$\sigma_A = 3$$，B 相完全透明，$$\sigma_B = 0$$；份额对半，$$p_A = p_B = 1/2$$；转移长度相等，$$\lambda_A = \lambda_B = 1/2$$，粒子在任一相内平均走过半个长度单位就换相。按第五节 Eqs. (6.315) 与 (6.316) 的定义先算共用参数。关联长度，

$$
\frac{2}{\lambda_c} = \frac{1}{p_A \lambda_B} + \frac{1}{p_B \lambda_A} = \frac{1}{0.25} + \frac{1}{0.25} = 8 , \qquad \lambda_c = \frac{1}{4} ,
\tag{6.338}
$$

平均截面与交叉组合 $$\langle \sigma \rangle = p_A \sigma_A + p_B \sigma_B = 1.5$$ 与 $$\sigma_c = p_A \sigma_B + p_B \sigma_A = 1.5$$，份额对称使两者重合；第五节的衰减率 $$\sigma_1 = \sigma_c + 1/\lambda_c = 5.5$$ 与 $$\sigma_2 = 2 \sigma_c + 1/\lambda_c = 7$$；截面差加权 $$\nu = \sqrt{p_A p_B} \left( \sigma_A - \sigma_B \right) = 0.5 \times 3 = 1.5$$；纯吸收设定下 $$T = 0$$、$$\widehat{S} = 0$$、$$\langle S \rangle = 0$$。透明基体中散布随机吸收段而份额对半开，远不是论文的稀释极限，参数刻意取在渐近适用范围之外，顺带检验渐近形态的方差方程在范围外还剩多少精度。

第一层是原子混合，对应系列第一篇的地基。透射按份额加权截面算，

$$
\langle T \rangle = e^{- \langle \sigma \rangle L} = e^{-1.5} = 0.2231 ,
\tag{6.339}
$$

方差为零。这个零不是算出来的，是构造性的：原子混合里每个实现都是同一条均匀介质，实现之间没有东西可散布，方差这个概念在模型内部就消失了。均值本身的精度也要记下，0.2231 与即将算出的精确均值差了近三分之一，透明相的通道让平均透射明显高于按份额折算的均匀介质。

第二层是精确均值，用第三篇的两指数解 Eq. (3.201)（第三篇）。输入三个量：两点自关联振幅 $$\beta = p_A p_B \left( \sigma_A - \sigma_B \right)^2 = 0.25 \times 9 = 2.25$$（第三篇 Eq. (3.65)）；$$\hat{\sigma} = \langle \sigma \rangle + \left( p_B - p_A \right) \left( \sigma_A - \sigma_B \right) + 1/\lambda_c = 1.5 + 0 + 4 = 5.5$$（第三篇 Eq. (3.84)），份额对称使 $$\hat{\sigma}$$ 与 $$\sigma_1$$ 重合；两个衰减率按第三篇 Eq. (3.86) 的形状组装，

$$
r_{\pm} = \frac{1}{2} \left[ \left( \hat{\sigma} + \langle \sigma \rangle \right) \pm \sqrt{ \left( \hat{\sigma} - \langle \sigma \rangle \right)^2 + 4 \beta } \right] = \frac{1}{2} \left[ 7 \pm \sqrt{ 16 + 9 } \right] = \left\{ 6, \, 1 \right\} ,
\tag{6.340}
$$

判别式开出整数平方 $$\sqrt{25} = 5$$，这是参数挑选的目标。代回 Eq. (3.201)，权重 $$\left( r_+ - \hat{\sigma} \right) / \left( r_+ - r_- \right) = 0.5/5 = 0.1$$ 与 $$\left( \hat{\sigma} - r_- \right) / \left( r_+ - r_- \right) = 4.5/5 = 0.9$$，和为一，

$$
\langle \psi (s) \rangle = 0.1 \, e^{-6 s} + 0.9 \, e^{-s} ,
\tag{6.341}
$$

透射在 $$s = L = 1$$ 处取值，

$$
\langle T \rangle = 0.1 \times e^{-6} + 0.9 \times e^{-1} = 0.000248 + 0.331092 = 0.33134 .
\tag{6.342}
$$

两条旁证顺路收下，它们核对第三篇与第五节的公式在同一组参数下互相咬合。粒子平均自由程按第五节 Eq. (6.323) 算，$$\ell = \sigma_1 / \left( \sigma_1 \langle \sigma \rangle - \nu^2 \right) = 5.5 / \left( 8.25 - 2.25 \right) = 5.5/6 = 0.9167$$；按 Eq. (6.341) 直接积分，$$0.1/6 + 0.9/1 = 0.9167$$，两条逐字相符。有效截面按第五节 Eqs. (6.326) 与 (6.327) 各算一遍，$$\sigma_{eff} = \langle \sigma \rangle - \nu^2/\sigma_1 = 1.5 - 2.25/5.5 = 1.0909$$，另一条给 $$\left( \langle \sigma \rangle + \sigma_A \sigma_B \lambda_c \right) / \left( 1 + \sigma_c \lambda_c \right) = 1.5/1.375 = 1.0909$$，亦相符。

第三层是方差，取第五节方差方程的可手算形态。精确方差方程组 Eq. (6.321) 是两条联立方程，齐次判别式在本例参数下开出无理数，两条联立的手算会拖进无理系数的三重指数组合，本节改走第五节的重整化方差方程 Eq. (6.328)，单条一阶方程可以闭环。构造方式交代清楚：源项 $$Q$$ 用定型后的 Eq. (6.337)，其中吃进去的均值不用重整化均值方程自己的解，直接用第三篇的精确解 Eq. (6.341)，更好的输入不会更差；方程本身带着稀释极限内的 $$O \left( \epsilon^2 \right)$$ 渐近误差，本例已离开该极限，精度留到最后与精确值核对。纯吸收让 Eq. (6.337) 大幅缩水，$$T = 0$$ 与 $$\langle S \rangle = 0$$ 使第二项为零，$$S_{eff} = 0$$ 使第三项的偏离因子就是 $$\langle \psi \rangle$$ 本身，两项合并，

$$
Q = \frac{2 \nu^2 \left( 1 + K \right)}{\sigma_1 \sigma_2 \lambda_c} \, \langle \psi \rangle^2 ,
\tag{6.343}
$$

三个系数逐一落地。$$\Sigma$$ 按第五节 Eq. (6.330)，$$\sigma_A \sigma_B = 0$$ 使分子只剩 $$\langle \sigma \rangle$$，$$\Sigma = 2 \times 1.5 / \left( 1 + 2 \times 1.5 \times 0.25 \right) = 3/1.75 = 12/7$$；$$K$$ 按第五节 Eq. (6.336)，$$\sigma_2 \langle \sigma \rangle - \nu^2 = 10.5 - 2.25 = 8.25$$，$$K = 8.25 \times 0.25 / \left( 5.5 + 1.5 \right) = 33/112 = 0.2946$$；Eq. (6.343) 的前因子记作 $$C$$，$$C = 2 \times 2.25 \times \left( 1 + 33/112 \right) / \left( 5.5 \times 7 \times 0.25 \right) = 5.826/9.625 = 0.6053$$。均值解的平方按 Eq. (6.341) 展开为 $$0.01 \, e^{-12 s} + 0.18 \, e^{-7 s} + 0.81 \, e^{-2 s}$$，三个指数率减 $$\Sigma$$ 得 $$72/7$$、$$37/7$$ 与 $$2/7$$，全是有理数。以 $$V (0) = 0$$ 对 Eq. (6.328) 积分，$$V (s) = C \int_0^s e^{-\Sigma (s - u)} \langle \psi (u) \rangle^2 \, du$$，逐项积分得

$$
V (s) = C \left[ 0.01 \, \frac{e^{- \Sigma s} - e^{-12 s}}{12 - \Sigma} + 0.18 \, \frac{e^{- \Sigma s} - e^{-7 s}}{7 - \Sigma} + 0.81 \, \frac{e^{- \Sigma s} - e^{-2 s}}{2 - \Sigma} \right] ,
\tag{6.344}
$$

在 $$s = 1$$ 处代入 $$\Sigma = 12/7 = 1.7143$$ 与 $$e^{-12/7} = 0.18009$$、$$e^{-12} = 0.000006$$、$$e^{-7} = 0.000912$$、$$e^{-2} = 0.13534$$，括号内三项分别为 $$0.01 \times 0.18008 \times 7/72 = 0.000175$$、$$0.18 \times 0.17918 \times 7/37 = 0.006102$$、$$0.81 \times 0.04475 \times 7/2 = 0.12687$$，合计 $$0.13315$$，

$$
V (1) = 0.13315 \times 0.6053 = 0.0806 , \qquad \sqrt{V (1)} = 0.284 ,
\tag{6.345}
$$

透射的系综散布与均值同量级，相对散布 $$0.284/0.33134 = 86\%$$。

这个 0.0806 可以独立核对。纯吸收棒内每个实现的透射有显式解 $$\psi (L) = \exp \left( - \int_0^L \sigma (u) \, du \right)$$，取 $$n$$ 次幂只把被积截面换成 $$n \sigma$$，混合统计 $$p_i$$ 与 $$\lambda_i$$ 不受影响，于是 $$n$$ 阶透射矩等于同一个马尔可夫混合问题在截面 $$n \sigma_A$$ 与 $$n \sigma_B$$ 下的均值。取 $$n = 2$$：$$\sigma_A = 6$$，$$\beta = 0.25 \times 36 = 9$$，$$\hat{\sigma} = 3 + 4 = 7$$，$$r_{\pm} = 5 \pm \sqrt{52}/2$$ 即 $$\left\{ 8.606, \, 1.394 \right\}$$，权重 $$0.2226$$ 与 $$0.7774$$，$$\langle T^2 \rangle = 0.2226 \times e^{-8.606} + 0.7774 \times e^{-1.394} = 0.000041 + 0.19276 = 0.19280$$。精确方差为

$$
\operatorname{Var} (T) = \langle T^2 \rangle - \langle T \rangle^2 = 0.19280 - 0.10979 = 0.0830 ,
\tag{6.346}
$$

标准差 $$0.288$$。重整化方差方程给的 0.0806 低了 2.9%，这是把渐近形态的方程用到适用范围之外付出的代价。两条小注补全图景。其一，$$s$$ 很小时精确方差按 $$s^2$$ 起步，Eq. (6.328) 按 $$Q (0) \, s = 0.605 \, s$$ 线性起步，这段边界失准对应第五节说过的边界层事宜，积分到 $$s = 1$$ 时它没有主导总偏差。其二，$$\lambda_c \rightarrow 0$$ 时 $$K \rightarrow 0$$，$$\sigma_1$$ 与 $$\sigma_2$$ 被 $$1/\lambda_c$$ 主导，$$\sigma_1 \sigma_2 \lambda_c \approx 1/\lambda_c$$，前因子 $$C \propto \lambda_c$$ 归零，$$Q$$ 消失，齐次边界条件给出 $$V \equiv 0$$，方差方程严格退回原子混合，与第一层的构造性零方差自洽。

三层并排读。原子混合给出一个均值，且在本例参数下这个均值差了近三分之一，方差信息则完全不在模型里。换一个随机摆位重算一次，逐实现透射可以从全吸收实现的 $$e^{-3} = 0.05$$ 漂到全透明实现的 $$1$$，系综标准差 0.284 上下，方差方程补上的正是蒙卡里每个随机摆位各算一遍之后看到的散布。Eqs. (6.345) 与 (6.346) 把这份散布从定义变成数字，均值 0.331、标准差 0.284 的透射不是一个数而是一条分布，分布的中心与宽度各有各的方程，第五节把宽度的方程造出来，本节把它落成了数。

## 七、全系列收束

六篇各用一句话归位。第一篇是地基，系综平均被立为随机介质输运的正确未知量，原子混合作为零阶近似登场，矩的层级在那里露头。第二篇供统计，弦长分布与马尔可夫模型把介质的随机几何压进份额与关联长度两个数。第三篇解无散射，主方程给出精确解，常数加两个衰减指数的形态经平滑法、主方程与分布平均三条来路各自到达。第四篇进含散射，LP 模型用交叉关联项闭合均值方程，渐近极限与重整化处理陡峭梯度与稀释两个极端。第五篇撤掉马尔可夫假定，交错更新与修正马尔可夫模型检验指数弦长这一假设的地位。第六篇收拢杂项，通量限界扩散、界面强度与主方程数值框架之外，把 1996 论文的系综矩方程与方差方程请进系列，实现间散布从此有方程。

主线一句话可以说完：介质只知道统计，输运方程在这个前提下重写，原子混合是零阶，交叉关联项承担全部修正；精确可解的位置在无散射加马尔可夫的组合上，两指数解与全阶闭合的矩层级都长在那里；离开这块精确领地，近似从小涨落截断、重整化有效系数、LP 模型到稀释渐近排成梯队，每一级带着自己的适用凭据与失效警告。

对以随机几何蒙卡为日常的读者，这套理论提供的是一个坐标系：逐实现计算对应的正是系综抽样，样本均值收敛的目标由系综均值方程给出，样本间散布的解析对应物由方差方程给出，几何信息以弦长统计的形态进入输运系数，原子混合与精确理论之间的差距则标出几何效应本身的分量。

原书与 1996 论文的公式对照散见各篇，回查时以各篇自带的编号为准。系列六篇的目录如下。

| 篇次 | 主题 | 链接 |
| --- | --- | --- |
| 一 | 随机介质、系综平均与原子混合 | /posts/2026/06/pomraning-stochastic-mixtures-1/ |
| 二 | 线统计、弦长分布与 Markov 统计 | /posts/2026/06/pomraning-stochastic-mixtures-2/ |
| 三 | 无散射马尔可夫混合——平滑法与主方程 | /posts/2026/06/pomraning-stochastic-mixtures-3/ |
| 四 | 含散射马尔可夫混合——LP 模型与渐近极限 | /posts/2026/06/pomraning-stochastic-mixtures-4/ |
| 五 | 非马尔可夫混合——交错更新与修正马尔可夫模型 | /posts/2026/06/pomraning-stochastic-mixtures-5/ |
| 六 | 杂项结果与方差方程——系列终篇 | /posts/2026/06/pomraning-stochastic-mixtures-6/ |

理论至此交卷，往后的题目在应用里，遇到摆位随机的几何，先问均值在哪、散布多宽，这两问在前面的六篇里各有各的方程。
