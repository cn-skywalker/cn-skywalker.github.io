---
title: 'Pomraning随机混合物输运理论（三）：无散射马尔可夫混合——平滑法与主方程'
date: 2026-12-06
permalink: /posts/2026/06/pomraning-stochastic-mixtures-3/
categories: [随机介质与输运理论]
tags: [Pomraning, 马尔可夫过程, 主方程]
series: Pomraning 随机混合物输运理论
series_no: 3
short: 无散射马尔可夫混合——平滑法与主方程
---

# Pomraning随机混合物输运理论（三）：无散射马尔可夫混合——平滑法与主方程

这是随机混合物输运理论系列的第三篇，覆盖原书第 3 章 Markovian Mixtures Without Scattering 的全部内容，3.1 至 3.5 五节一节不落，也是全系列与蒙卡随机介质课题关系最直接的一篇。第一篇立起系综平均方程 Eq. (2.5) 时留下一个悬而未决的对象：截面涨落与强度涨落的交叉关联项 $$\langle \tilde{\sigma} \tilde{\psi} \rangle$$，方程要闭合就必须把它用已知量表出。第二篇为此备好了介质的几何统计，尽头是马尔可夫混合：弦长指数分布，全部线统计由 $$\lambda_0$$ 与 $$\lambda_1$$ 两个参数决定（Eqs. 2.92 与 2.93）。本篇把这两份准备合在一起，看交叉关联项在这个设定下如何被闭合。文中公式编号接续前两篇，全部指原书，从 Eq. (3.1) 到 Eq. (3.206)；凡属本篇补写的推导会当场注明，输入全部取自原书公式，可独立复核。

## 一、本章的任务与两条路线

原书对本章的定位说得直白（3.1 节）：对无散射、二元、马尔可夫统计下的定常输运，系综平均强度 $$\langle \psi(s) \rangle$$ 存在精确且形式简单的表述。这是全书少数能一路算到底的设定，后面各章的近似模型都要拿这里的精确结果当标尺，对做随机介质输运的读者，本章的结论是可以直接拿来对标与验算的部分。

精确表述有两条互不相同的路线。3.2 节的平滑法（method of smoothing）走微扰展开：把交叉关联项按两相截面差 $$\sigma_0 - \sigma_1$$ 的幂次组织成级联级数，零阶就是原子混合，每升一阶多乘一份涨落幅度，实际用法是截断到低阶。这条方法源自 Keller 与 Frisch 对一般随机介质波动问题的展开传统，用到输运问题上见 Pomraning (1986) 与 Levermore 等人 (1986)。3.3 节的 Liouville 主方程（Liouville master equation）走另一个极端：不做任何展开，利用无散射方程沿射线的初值问题结构与马尔可夫混合的无记忆性，把问题写成联合马尔可夫过程（joint Markov process）的主方程，直接得到关于条件平均强度的精确方程组。两条路线在马尔可夫统计下给出同一个精确解，均匀常参数时它是常数加两个衰减指数（Eq. 3.85），但工作方式截然不同：平滑法给的是可截断的近似序列，主方程给的是不可约的精确方程组。

3.4 节把精确解的两个整体特征装回一个形式上与非随机输运方程完全相同的简化模型，两个特征对应有效截面（effective cross section）与有效源（effective source）。3.5 节计算另一个随机变量的分布函数，光学深度（optical depth），它是第 4 章处理含散射问题的直接输入。

精读之前先清点记号。本章把涨落部分换了一套符号：$$\phi = \psi - \langle \psi \rangle$$，截面与源的涨落记为 $$M = \sigma - \langle \sigma \rangle$$ 与 $$q = S - \langle S \rangle$$，与第一篇的 $$\tilde{\psi}$$、$$\tilde{\sigma}$$ 一一对应，q 的对应物在第一篇由通用记号 $$\tilde{Q}$$ 涵盖，尖括号仍是系综平均。几处符号复用需要警惕：$$\alpha$$ 与 $$\beta$$ 先分别是交叉关联与两点关联的振幅（Eqs. 3.64 与 3.65），到 3.5 节又成了径迹长度随机变量 $$\alpha(s)$$ 与 $$\beta(s)$$；大写 $$B$$ 先是投影算子 $$B_1$$ 与 $$B_2$$，到 3.4 节又成了辐射输运的 Planck 函数；$$\bar{\sigma}$$ 与 $$\hat{\sigma}$$ 只差一顶帽子，前者是平均截面加转移率之和，后者在此基础上再加一项与份额有关的截面差组合，两者的差别恰是本篇的一处关键结构，遇到时会当场指认。

## 二、平滑法：按截面差的幂次展开

平滑法处理的对象是第一篇留下的闭合缺口。Eq. (2.5) 中的交叉关联项 $$\langle \tilde{\sigma} \tilde{\psi} \rangle$$ 在本章记号下就是 $$\langle M \phi \rangle$$：$$M = \sigma - \langle \sigma \rangle$$ 与 $$\phi = \psi - \langle \psi \rangle$$ 相乘再取系综平均，得到的正是截面涨落与强度涨落的联合矩。这一项不由任何平均方程自行给出，闭合必须显式构造。第 2 章末尾那个稀疏光学厚块的例子已经表明，把它随手弃去的原子混合会严重低估透射，闭合的质量直接决定平均描述的成败。本节的介质设定是无散射、无时间依赖的二元马尔可夫混合。平滑法由 Keller 与 Frisch 在一般随机介质波动问题中提出，Pomraning 与 Levermore 等人将其用于输运，做法是对涨落幅度作微扰展开，把闭合项组织成按两相截面差 $$\sigma_0 - \sigma_1$$ 的幂次排列的级联级数。

书内出发点是 Eq. (2.1)，沿射线方向写成

$$
L \psi + M \psi = \langle S \rangle + q ,
\tag{3.1}
$$

其中

$$
L = \frac{d}{d s} + \langle \sigma \rangle
\tag{3.2}
$$

是平均输运算子，$$q = S - \langle S \rangle$$ 与 $$M = \sigma - \langle \sigma \rangle$$ 是源与截面的涨落部分，见 Eq. (3.3)。强度分解沿用 Eq. (3.4)，即 $$\psi = \langle \psi \rangle + \phi$$，记号清点中的 $$\phi$$ 由此而来。三个涨落量的系综平均全为零，

$$
\langle q \rangle = \langle M \rangle = \langle \phi \rangle = 0 ,
\tag{3.5}
$$

这一条是后面整个幂次结构的起点。

把 Eq. (3.4) 代入 Eq. (3.1) 并取系综平均。左边 $$M \psi$$ 的平均展开为 $$\langle M \rangle \langle \psi \rangle + \langle M \phi \rangle$$，第一项因 Eq. (3.5) 消失，得

$$
L \langle \psi \rangle + \langle M \phi \rangle = \langle S \rangle .
\tag{3.6}
$$

平均强度的方程与非随机输运只差末尾一项，闭合缺口也在这里现出原形：未知量除了 $$\langle \psi \rangle$$ 又多出 $$\langle M \phi \rangle$$，而约束它的第二个方程并不存在。平滑法的全部工作就是把这一项化成可计算的量。

下一步给涨落本身立方程。从 Eq. (3.1) 减去 Eq. (3.6)，得

$$
L \phi = q - M \langle \psi \rangle + \left( \langle M \phi \rangle - M \phi \right) .
\tag{3.7}
$$

逐项看，左边是涨落强度在平均算子作用下的输运；右边第一项 $$q$$ 是源涨落的直接驱动；第二项 $$- M \langle \psi \rangle$$ 是截面涨落对平均强度场的调制；第三项是尚未闭合的涨落耦合，其系综平均为零，不直接进入平均方程，却在涨落方程内部与 $$\phi$$ 自我耦合。形式上对 $$L$$ 求逆，Eq. (3.7) 变为

$$
\phi = L^{-1} \left( q - M \langle \psi \rangle \right) + \left( B_1 - B_2 \right) \phi ,
\tag{3.8}
$$

这里出现两个算子。投影算子（projection operator）$$B_1$$ 定义为

$$
B_1 \phi = L^{-1} \langle M \phi \rangle = \langle L^{-1} M \phi \rangle ,
\tag{3.9}
$$

非投影的 $$B_2$$ 定义为

$$
B_2 \phi = L^{-1} M \phi .
\tag{3.10}
$$

Eq. (3.9) 中第二个等号成立，是因为 $$L^{-1}$$ 只由平均截面构成，属于非随机算子，与系综平均可以交换次序。取边界入射强度为非随机，即 Eq. (2.2) 的 $$\psi_0$$ 无涨落，则 $$\phi$$ 在 $$s = 0$$ 处为零，逆算子有显式表达，

$$
L^{-1} \phi (s) = \int_0^s d s' \, \phi (s') \exp \left[ - \int_{s'}^s d s'' \, \langle \sigma (s'') \rangle \right] ,
\tag{3.11}
$$

物理上就是沿射线按平均截面衰减的积分核。$$B_1$$ 与 $$B_2$$ 的差别只在取平均的时机，$$B_1$$ 先平均后积分，输出确定性函数，$$B_2$$ 不取平均，输出仍是随机量。

把 Eq. (3.8) 移项，得算子方程

$$
\left( I - B_1 + B_2 \right) \phi = L^{-1} \left( q - M \langle \psi \rangle \right) ,
\tag{3.12}
$$

其形式解为 Neumann 级数（Neumann series），即把算子逆展开为算子幂的级数，

$$
\phi = \sum_{n=0}^{\infty} (-1)^n \left( B_2 - B_1 \right)^n L^{-1} \left( q - M \langle \psi \rangle \right) .
\tag{3.13}
$$

按截面差幂次排序的结构在这一步成形。由定义 Eqs. (3.9) 与 (3.10)，$$B_1$$ 与 $$B_2$$ 每作用一次就向被作用对象注入一个截面涨落因子 $$M$$，级数第 $$n$$ 项因而含 $$n + 1$$ 个涨落因子，逐项大小由涨落幅度控制。

对 Eq. (3.13) 作用 $$M$$ 再取系综平均，闭合项就有了级数表达，

$$
\langle M \phi \rangle = L \sum_{n=0}^{\infty} (-1)^n \left( \hat{T}_{n+2} - \tilde{T}_{n+2} \right) ,
\tag{3.14}
$$

其中两族修正量定义为

$$
\hat{T}_{n+2} = \left\langle B_2 \left( B_2 - B_1 \right)^n L^{-1} q \right\rangle , \quad n \geq 0 ,
\tag{3.15}
$$

$$
\tilde{T}_{n+2} = \left\langle B_2 \left( B_2 - B_1 \right)^n B_2 \right\rangle \langle \psi \rangle , \quad n \geq 0 .
\tag{3.16}
$$

下标从 2 起步并非记号偏好。$$\hat{T}_n$$ 与 $$\tilde{T}_n$$ 的下标数的是项中涨落因子的个数，而含单个涨落因子的项取系综平均后一律为零，因为 $$\langle M \rangle = \langle q \rangle = 0$$，级数里不存在一阶闭合项，修正从二阶开始。书中正是依据定义 Eqs. (3.15) 与 (3.16) 指出，两族修正量随阶数按表征统计涨落幅度的小参数几何式衰减，截断因此有了依据。代回 Eq. (3.6)，得到关于平均强度的形式精确方程

$$
L \langle \psi \rangle + L \sum_{n=0}^{\infty} (-1)^n \left( \hat{T}_{n+2} - \tilde{T}_{n+2} \right) = \langle S \rangle .
\tag{3.17}
$$

书中称 Eq. (3.17) 为形式精确（formally exact）的输运型方程：它对全阶求和，不含近似，唯一的待定内容是介质统计在各阶的取值，级数中的统计修正都是非局部的多重积分算子。

各阶之间的级联结构由递推关系显式化。从定义 Eqs. (3.15) 与 (3.16) 出发可以推出，$$n \geq 3$$ 时

$$
\hat{T}_n = \left\langle \left( L^{-1} M \right)^{n-1} L^{-1} q \right\rangle - \sum_{i=2}^{n-2} \left\langle \left( L^{-1} M \right)^i \right\rangle \hat{T}_{n-i} ,
\tag{3.18}
$$

$$
\tilde{T}_n = \left\langle \left( L^{-1} M \right)^n \right\rangle \langle \psi \rangle - \sum_{i=2}^{n-2} \left\langle \left( L^{-1} M \right)^i \right\rangle \tilde{T}_{n-i} ,
\tag{3.19}
$$

递推由二阶显式表达式启动，

$$
\hat{T}_2 = \left\langle L^{-1} M L^{-1} q \right\rangle , \quad \tilde{T}_2 = \left\langle L^{-1} M L^{-1} M \right\rangle \langle \psi \rangle .
\tag{3.20}
$$

读法是：第 $$n$$ 阶由两块拼成，一块是不再分解的 $$n$$ 个涨落因子的关联，另一块是低阶平均算子与低阶 $$\hat{T}$$ 或 $$\tilde{T}$$ 的乘积，低阶结果喂进高阶。书中进而用归纳法把 Eqs. (3.18) 与 (3.19) 解成显式形式 Eqs. (3.21) 与 (3.22)：每一阶都是若干项之和，每项是若干个系综平均算子 $$\langle \left( L^{-1} M \right)^{p_k} \rangle$$ 与一个非分解关联的乘积，幂次 $$p_k$$ 受 Eq. (3.23) 约束，书中并以 Eqs. (3.24) 与 (3.25) 的 $$\hat{T}_5$$、$$\tilde{T}_5$$ 为例演示组合方式。有了显式形式，高阶修正可机械地由低阶量构造，不需要新的原理。

统计信息在多点关联函数处进入。定义 $$n$$ 阶空间关联（spatial correlation）

$$
\hat{N}_n (s_1, \dots, s_n) = \left\langle M (s_1) M (s_2) \cdots M (s_{n-1}) q (s_n) \right\rangle ,
\tag{3.26}
$$

$$
\tilde{N}_n (s_1, \dots, s_n) = \left\langle M (s_1) M (s_2) \cdots M (s_{n-1}) M (s_n) \right\rangle ,
\tag{3.27}
$$

前者以源涨落收尾，后者全由截面涨落构成。仿照第 1 章的光学深度变量，Eq. (3.28) 定义 $$\tau_n = \int_0^{s_n} d s' \, \sigma (s')$$。把逆算子的核 Eq. (3.11) 代入 Eqs. (3.21) 与 (3.22)，各阶修正化为关联函数的多重积分，书中 Eqs. (3.29) 与 (3.30) 给出一般形式，Eqs. (3.31) 与 (3.32) 给出 $$n = 5$$ 的显式示例，公共的指数因子是 $$e^{- \left( \langle \tau \rangle - \langle \tau_{n-1} \rangle \right)}$$，各关联的变元沿 $$s$$ 到 $$s_{n-1}$$ 排序。至此 Eq. (3.17) 的每一阶都可计算，全部未知内容浓缩为介质的多点关联，选定统计模型算出它们，级数即完全确定。

按幂次清点这条级数的层级。零阶方程由弃去 $$\langle M \phi \rangle$$ 而来，

$$
\frac{d \langle \psi \rangle}{d s} + \langle \sigma \rangle \langle \psi \rangle = \langle S \rangle ,
$$

这正是第一篇的原子混合（atomic mix）方程 Eq. (2.10) 在无散射、定常情形退化成的形式，平均截面配平均强度，介质的空间结构被抹平。一阶层级没有内容：含单个涨落因子的项取系综平均后为零，这是 Eq. (3.5) 的直接推论，也是级数从下标 2 起步的原因。第一个真正的修正在二阶，对应 Eqs. (3.15) 与 (3.16) 取 $$n = 0$$、由 Eq. (3.20) 启动的首项。实际使用只保留这一项，书中称为小涨落近似（small fluctuation approximation），

$$
\frac{d \langle \psi \rangle}{d s} + \langle \sigma \rangle \langle \psi \rangle + \int_0^s d s_1 \, e^{- \left( \langle \tau \rangle - \langle \tau_1 \rangle \right)} \left[ \langle M (s) q (s_1) \rangle - \langle M (s) M (s_1) \rangle \langle \psi (s_1) \rangle \right] = \langle S \rangle .
\tag{3.33}
$$

逐项辨认 Eq. (3.33)：前两项是上文零阶方程的原子混合基底；积分项是二阶统计修正，被积括号里只有两个函数，截面与源的交叉关联 $$\langle M q \rangle$$，以及乘在未知函数 $$\langle \psi (s_1) \rangle$$ 上的截面两点自关联 $$\langle M M \rangle$$，两者稍后将由马尔可夫模型显式给出。即便在最低阶，修正也不是对截面的简单替换，而是一个积分算子，统计修正天然是非局部的，$$s_1$$ 处的涨落经指数核影响 $$s$$ 处的平均强度。

书内接着把积分算子局部化。做法是把 $$\langle \psi (s_1) \rangle$$ 在 $$s$$ 点作 $$N$$ 阶 Taylor 展开，即 Eq. (3.34)；平均截面随位置缓变时，光学深度差简化为 $$\langle \tau \rangle - \langle \tau_1 \rangle = \langle \sigma \rangle ( s - s_1 )$$，即 Eq. (3.35)；再设两点关联为指数型，

$$
\langle M (s) q (s_1) \rangle = \alpha \, e^{- \eta \lvert s - s_1 \rvert} ,
\tag{3.36}
$$

$$
\langle M (s) M (s_1) \rangle = \beta \, e^{- \eta \lvert s - s_1 \rvert} ,
\tag{3.37}
$$

$$\alpha$$、$$\beta$$、$$\eta$$ 为位置缓变的参数。逐项积分后每个 $$n$$ 阶导数项贡献一个 $$1 / \bar{\sigma}^{n+1}$$，得 $$N$$ 阶 Fokker-Planck 近似（Fokker-Planck approximation）

$$
\frac{d \langle \psi \rangle}{d s} + \langle \sigma \rangle \langle \psi \rangle - \frac{\beta}{\bar{\sigma}} \sum_{n=0}^{N} \left( - \frac{1}{\bar{\sigma}} \frac{d}{d s} \right)^n \langle \psi \rangle = \langle S \rangle - \frac{\alpha}{\bar{\sigma}} ,
\tag{3.38}
$$

其中

$$
\bar{\sigma} = \langle \sigma \rangle + \eta
\tag{3.39}
$$

就是记号清点中的 $$\bar{\sigma}$$，平均截面加转移率之和。逐项看 Eq. (3.38)：$$n = 0$$ 项把有效截面改为 $$\langle \sigma \rangle - \beta / \bar{\sigma}$$；$$n \geq 1$$ 的项是一条导数修正链，每升一阶多除一次 $$\bar{\sigma}$$，故 $$\bar{\sigma}$$ 大则级数收敛快；源一侧多出 $$- \alpha / \bar{\sigma}$$。从 Eq. (3.33) 到 Eq. (3.38) 把积分下限延拓到 $$-\infty$$，舍弃的是 $$e^{- \bar{\sigma} s}$$ 量级的项，与 $$\bar{\sigma}$$ 大的假设一致，而 $$\bar{\sigma}$$ 大一般意味着关联长度 $$\eta^{-1}$$ 短。

指数型关联起初是假设，马尔可夫模型把它变成结论。模型设定：粒子在流体 $$i$$ 内行进时，距离元 $$ds$$ 中转入另一相的概率为 $$ds / \lambda_i$$，转移概率函数由 Eq. (3.40) 定义，满足的 Chapman-Kolmogorov 方程组为书中 Eqs. (3.41) 至 (3.44)；解出的四个条件概率 Eqs. (3.49) 至 (3.52) 只依赖两点间距 $$d = t - s$$，衰减长度由 Eq. (3.53) 给出，$$1 / \lambda_c = 1 / \lambda_0 + 1 / \lambda_1$$。无吸收时流体块弦长服从指数分布，即 Eq. (3.74)，其均值就是平均弦长 $$\lambda_i$$，见 Eqs. (3.75) 与 (3.76)；态概率随之确定，$$p_i = \lambda_i / ( \lambda_0 + \lambda_1 )$$ 为 Eq. (3.60)，经 Eq. (3.76) 化为体积份额（volume fraction），即 Eq. (3.77)。截面涨落在两相各取一个值，$$\sigma_0 - \langle \sigma \rangle = p_1 ( \sigma_0 - \sigma_1 )$$ 与 $$\sigma_1 - \langle \sigma \rangle = - p_0 ( \sigma_0 - \sigma_1 )$$，于是每个 $$M$$ 因子携带一份截面差，每个 $$q$$ 因子携带一份源差 $$S_0 - S_1$$，截面差的幂次计数由此确定。两点自关联按书中 Eq. (3.61) 的四种种群组合展开，代入转移概率后收拢为

$$
\langle M (s) M (t) \rangle = \left( \sigma_0 - \sigma_1 \right)^2 p_0 p_1 \, e^{- d / \lambda_c} ,
\tag{3.62}
$$

截面与源的交叉关联同类地给出

$$
\langle M (s) q (t) \rangle = \left( \sigma_0 - \sigma_1 \right) \left( S_0 - S_1 \right) p_0 p_1 \, e^{- d / \lambda_c} .
\tag{3.63}
$$

对照 Eqs. (3.36) 与 (3.37)，三个参数全部显式，

$$
\alpha = \left( \sigma_0 - \sigma_1 \right) \left( S_0 - S_1 \right) p_0 p_1 ,
\tag{3.64}
$$

$$
\beta = \left( \sigma_0 - \sigma_1 \right)^2 p_0 p_1 ,
\tag{3.65}
$$

$$
\eta = \frac{1}{\lambda_c} = \frac{1}{\lambda_0} + \frac{1}{\lambda_1} .
\tag{3.66}
$$

小涨落近似所需要的指数形式在所需的阶上精确成立。两点关联在展开中的角色至此完整：它们是二阶截断的全部统计输入，Eq. (3.33) 的积分核与 Eq. (3.38) 的系数都由它们定出；核的衰减长度 $$1 / \eta = \lambda_c$$ 就是混合的相关长度（correlation length）；自关联振幅 $$\beta$$ 的平方根 $$\lvert \sigma_0 - \sigma_1 \rvert \left( p_0 p_1 \right)^{1/2}$$ 是前文所说小参数的具体形态。书中附带指出，同型的指数自关联在不均匀固体的光散射问题中早有报道，出自 Debye 与 Bueche 以及 Debye、Anderson 与 Brumberger 的工作。

高阶项的幂次同样可以显式验证。书中证明，递推结构中出现的关联函数线性组合对马尔可夫模型化为单一指数，即 Eqs. (3.67) 与 (3.68)，系数为

$$
H_n = \left( \sigma_0 - \sigma_1 \right)^{n-1} \left( S_0 - S_1 \right) p_0 p_1 \left( p_1 - p_0 \right)^{n-2} , \quad n \geq 2 ,
\tag{3.69}
$$

$$
K_n = \left( \sigma_0 - \sigma_1 \right)^n p_0 p_1 \left( p_1 - p_0 \right)^{n-2} , \quad n \geq 2 .
\tag{3.70}
$$

清点幂次：$$K_n$$ 带截面差的 $$n$$ 次幂，$$H_n$$ 带截面差的 $$n - 1$$ 次幂再乘一份源差，级数每升一阶恰好多一个截面差因子，按截面差幂次排序的说法在系数层面得到显式确认。这组公式还带来一个精确性结论：因子 $$\left( p_1 - p_0 \right)^{n-2}$$ 在 $$n > 2$$ 且 $$p_0 = p_1 = 1/2$$ 时恒为零，高于二阶的修正全体消失，小涨落近似 Eq. (3.33) 在两相体积份额相等时对任意涨落幅度都是精确方程；份额取其他值时，Eq. (3.33) 才真正依赖涨落极小这个前提。

按截面差幂次排序的物理含义值得单独说清，核心问题是为什么对平均行为的修正从平方阶开始。平均截面 $$\langle \sigma \rangle$$ 已经吸收了涨落的全部一阶信息，一阶矩就是平均值本身；任何含单个涨落因子的项在系综平均后为零，这是 Eq. (3.5) 的直接推论。能修正平均行为的最低阶对象因此是二阶矩：$$\langle M M \rangle$$ 量级为截面方差，$$\langle M q \rangle$$ 是截面与源的协方差，二者度量的是涨落偏离各自均值之后的联合行为。初等计算可以印证：$$\langle e^{- \sigma s} \rangle = e^{- \langle \sigma \rangle s} \langle e^{- M s} \rangle$$，把 $$\langle e^{- M s} \rangle$$ 按涨落幅度展开，一阶项因 $$\langle M \rangle = 0$$ 缺席，首个非零修正含 $$\langle M^2 \rangle s^2 / 2$$，而两点重合处的 $$\langle M^2 \rangle$$ 恰是 Eq. (3.65) 的 $$\beta$$。平均强度对原子混合的偏离因此是平方阶效应：截面差加倍时，平均截面线性变化，统计修正按四倍增长。涨落小，二阶截断丢掉的最近邻项含三个涨落因子，比保留项多一份截面差幅度，近似自洽；涨落大，被丢弃的项不再小，失效随之而来。

最后交代 3.2 节停在哪里、效果如何。展开的实用形态停在最低阶，书末小结把三种表述并列：Eq. (3.17) 精确但高度形式化；Eq. (3.33) 假设小涨落；Eq. (3.38) 在小涨落之上再加指数型关联、短相关长度与缓变参数三项假设。书中没有展示三阶截断的计算，给出的是两条明确的评述。一是精确窗口：$$p_0 = p_1 = 1/2$$ 时二阶截断严格精确，与涨落幅度无关。二是失效警告：书中引 Levermore 等人 1986 年的结果，当涨落实际不小的时候，小涨落方程 Eq. (3.33) 及其 Fokker-Planck 近似 Eq. (3.38) 可能给出非物理（nonphysical）结果。3.2 节后半还有两件事，属于后文主方程路线的内容：一是马尔可夫常参数情形下整条级数可以求和，卷积结构见 Eqs. (3.78) 至 (3.80)，经 Laplace 变换 Eqs. (3.81) 与 (3.82) 作几何求和，得到精确解 Eq. (3.85)，即本篇导言提到的常数加两个衰减指数的形态，带帽的 $$\hat{\sigma}$$（原书 Eq. 3.84）在那里才登场；二是 Levermore 给出的闭合，把 $$\langle M \phi \rangle$$ 写成一个新增未知量所满足的一阶微分方程，与平均方程并成二元方程组，见 Eqs. (3.87) 至 (3.92)，主方程路线会以更简单的方式重新得到它。

## 三、Liouville 主方程：精确但无限的方程组

平滑法给出的是可以截断的近似序列，3.3 节换一条不做展开的路：把马尔可夫统计的随机性原样搬进方程，让数学结构自己产出精确结果。这条路线分两步走，先在抽象设定下立起 Liouville 主方程（Liouville master equation），再把无散射输运问题辨认成一个联合马尔可夫过程，主方程直接适用。方法由 Vanderhaegen（1986）引入输运理论。本节末尾将看到，3.2 节末尾预告的两件事在这里都有了着落：Levermore 闭合的方程组用两次相加相减就能重新导出，平滑法在边界条件上的限制也随之解除。

主方程一般与时间型初值问题相联系。初值问题天然是马尔可夫的：知道任一时刻的解，其后所有时刻的解唯一确定，更早的历史无关紧要。设一个动力学系统在任何时刻只能处于两个状态之一，状态用指标 0 与 1 标记。系统处于哪个状态是一个统计过程，并设为无记忆（no-memory）的：若系统在时刻 $$t$$ 处于状态 $$i$$，它在 $$t + dt$$ 处于另一状态 $$j$$ 的概率为

$$
\mathrm{Prob} (i \rightarrow j) = \frac{d t}{\lambda_i (t)} , \quad i = 0, 1, \quad j \neq i ,
\tag{3.96}
$$

$$\lambda_i (t)$$ 是给定的转移率函数，转移概率与时间微分元成正比，这正是第 2 章马尔可夫混合的转移率语言。对统计的任一实现，系统状态确定之后动力学是非随机的，

$$
\frac{d \rho (t)}{d t} + F (\rho , t) = 0 , \quad 0 \leq t < \infty ,
\tag{3.97}
$$

$$\rho$$ 是刻画系统动力学状态的连续变量，$$F$$ 在状态指定后是非随机函数，状态 $$i$$ 对应的函数记作 $$F_i (\rho , t)$$。初始条件本身允许随机，

$$
\rho (0) = \left\{ \begin{array}{ll} \hat{\rho}_0 , & \text{if the system is in state } 0 \text{ at } t = 0 \\ \hat{\rho}_1 , & \text{if the system is in state } 1 \text{ at } t = 0 \end{array} \right. ,
\tag{3.98}
$$

确定性演化对初值的无记忆加上状态转移对历史的无记忆，合起来是一个联合马尔可夫过程：未来的统计只取决于当前的状态与当前的 $$\rho$$。

联合马尔可夫过程对应一个主方程（Kubo 1963；Van Kampen 1981）。定义联合概率密度（joint probability density）$$P_i (\rho , t)$$，使 $$P_i \, d \rho$$ 是系统在时刻 $$t$$ 处于状态 $$i$$、且解落在 $$\rho$$ 与 $$\rho + d \rho$$ 之间的概率。两个离散状态给出两条耦合方程，

$$
\frac{\partial P_0}{\partial t} - \frac{\partial}{\partial \rho} \left( F_0 P_0 \right) = \frac{P_1}{\lambda_1} - \frac{P_0}{\lambda_0} ,
\tag{3.99}
$$

$$
\frac{\partial P_1}{\partial t} - \frac{\partial}{\partial \rho} \left( F_1 P_1 \right) = \frac{P_0}{\lambda_0} - \frac{P_1}{\lambda_1} .
\tag{3.100}
$$

逐项辨认 Eq. (3.99)。左端第一项 $$\partial P_0 / \partial t$$ 是概率密度在固定 $$\rho$$ 处的直接变化率；第二项 $$- \partial (F_0 P_0) / \partial \rho$$ 是 Liouville 输运项，它是 Eq. (3.97) 在概率空间上的翻版：每条解曲线按 $$d \rho / dt = - F_0$$ 搬运，概率密度沿这些确定性轨道流动，这一项写成守恒形式正是 $$(\rho , t)$$ 空间上的连续性方程。右端是状态转移的得失，$$P_1 / \lambda_1$$ 是增益项，处于状态 1 的系统以速率 $$1 / \lambda_1$$ 跳入状态 0，把概率注入 $$P_0$$；$$P_0 / \lambda_0$$ 是损失项，处于状态 0 的系统以速率 $$1 / \lambda_0$$ 流出。初始条件表达确定性，

$$
P_i (\rho , 0) = p_i (0) \, \delta \left( \rho - \hat{\rho}_i \right) , \quad i = 0, 1 ,
\tag{3.101}
$$

若初始状态确定为 $$i$$，解必为 $$\hat{\rho}_i$$，密度收缩成一个 delta 峰，峰高是初始状态概率 $$p_i (0)$$。状态概率由密度积分给出，即 Eq. (3.102) 的 $$p_i (t) = \int d \rho \, P_i (\rho , t)$$；对 Eqs. (3.99) 与 (3.100) 沿 $$\rho$$ 积分，得状态概率自身的方程组，

$$
\frac{d p_0}{d t} = \frac{p_1}{\lambda_1} - \frac{p_0}{\lambda_0} ,
\tag{3.103}
$$

$$
\frac{d p_1}{d t} = \frac{p_0}{\lambda_0} - \frac{p_1}{\lambda_1} .
\tag{3.104}
$$

书中 Eq. (3.105) 给出其解：初值项按组合速率指数衰减，再叠加一项由对方转移率驱动的积分，衰减核由

$$
\frac{1}{\lambda (t)} = \frac{1}{\lambda_0 (t)} + \frac{1}{\lambda_1 (t)}
\tag{3.106}
$$

承担。任意函数 $$G (\rho)$$ 的系综平均按两个状态的密度加权求和，

$$
\langle G (\rho) \rangle = \int_{- \infty}^{\infty} d \rho \, G (\rho) \left[ P_0 (\rho , t) + P_1 (\rho , t) \right] .
\tag{3.107}
$$

抽象模板至此完整：解出 $$P_i$$，一切统计量都由 Eqs. (3.101) 至 (3.107) 的机制产出。

落到输运。Vanderhaegen 的观察是，无散射、无时间依赖的输运方程沿射线就是一个初值问题：Eq. (2.1) 是对 $$s$$ 的一阶方程，知道 $$s$$ 处的 $$\psi$$ 便唯一确定下游，上游无关，空间坐标 $$s$$ 扮演时间 $$t$$ 的角色。再给材料序列配上马尔可夫转移，随机输运问题就是一个联合马尔可夫过程，主方程原样搬用。状态在这时有明确的内容：离散部分是 $$s$$ 处的材料身份，连续部分是强度 $$\psi$$ 本身。按 Eq. (2.1) 与 Eq. (3.97) 的对应，Eq. (3.108) 给出

$$
F (\psi , s) = \sigma (s) \psi - S (s) ,
\tag{3.108}
$$

Eqs. (3.99) 与 (3.100) 随之变为

$$
\frac{\partial P_0}{\partial s} - \frac{\partial}{\partial \psi} \left[ \left( \sigma_0 \psi - S_0 \right) P_0 \right] = \frac{P_1}{\lambda_1} - \frac{P_0}{\lambda_0} ,
\tag{3.109}
$$

$$
\frac{\partial P_1}{\partial s} - \frac{\partial}{\partial \psi} \left[ \left( \sigma_1 \psi - S_1 \right) P_1 \right] = \frac{P_0}{\lambda_0} - \frac{P_1}{\lambda_1} .
\tag{3.110}
$$

$$P_i (\psi , s) \, d \psi$$ 的含义是：在 $$s$$ 处找到材料 $$i$$、且强度介于 $$\psi$$ 与 $$\psi + d \psi$$ 的联合概率。逐项看 Eq. (3.109)：$$\partial P_0 / \partial s$$ 是 $$s$$ 推进带来的变化；Liouville 项的特征线（characteristic）方程 $$d \psi / ds = S_0 - \sigma_0 \psi$$ 恰是材料 0 中沿射线的输运方程本身，概率密度沿每一条实现解流动；右端与抽象设定逐字相同，$$dt$$ 换成 $$ds$$，材料转移在两个密度之间搬运概率。

边界条件允许随机。取 Eq. (3.111) 的形式，

$$
\psi (0) = \left\{ \begin{array}{ll} \hat{\psi}_0 , & \text{if the boundary point } s = 0 \text{ is in material } 0 \\ \hat{\psi}_1 , & \text{if the boundary point } s = 0 \text{ is in material } 1 \end{array} \right. ,
\tag{3.111}
$$

入射强度按边界点所属材料在两个给定值中取一，主方程的边界条件相应为

$$
P_i (\psi , 0) = p_i (0) \, \delta \left( \psi - \hat{\psi}_i \right) , \quad i = 0, 1 .
\tag{3.112}
$$

这一步已经走出平滑法的适用范围：3.2 节的逆算子推导要求边界入射非随机，即 $$\hat{\psi}_0 = \hat{\psi}_1$$，主方程对此没有限制。

强度非负，$$P_i$$ 在 $$\psi < 0$$ 为零，状态概率的积分限取 0 到 $$\infty$$，见 Eq. (3.113)。定义条件系综平均（conditional ensemble average）$$\psi_i (s)$$：在 $$s$$ 处于材料 $$i$$ 的条件下强度 $$\psi$$ 的平均值，它与密度的关系由定义直接给出，

$$
p_i (s) \psi_i (s) = \int_0^{\infty} d \psi \, \psi P_i (\psi , s) ,
\tag{3.114}
$$

总平均按份额拼合，

$$
\langle \psi (s) \rangle = p_0 (s) \psi_0 (s) + p_1 (s) \psi_1 (s) .
\tag{3.115}
$$

Eq. (3.108) 对 $$\psi$$ 线性，这一特殊性免去了求解偏微分方程的必要：把 Eqs. (3.109) 与 (3.110) 乘以 $$\psi$$、在 $$0 \leq \psi < \infty$$ 上积分，分部积分并代入 Eqs. (3.113) 与 (3.114)，直接得到条件平均的闭合方程组，

$$
\frac{d \left( p_0 \psi_0 \right)}{d s} + \sigma_0 p_0 \psi_0 = p_0 S_0 + \frac{p_1 \psi_1}{\lambda_1} - \frac{p_0 \psi_0}{\lambda_0} ,
\tag{3.116}
$$

$$
\frac{d \left( p_1 \psi_1 \right)}{d s} + \sigma_1 p_1 \psi_1 = p_1 S_1 + \frac{p_0 \psi_0}{\lambda_0} - \frac{p_1 \psi_1}{\lambda_1} .
\tag{3.117}
$$

逐项看 Eq. (3.116)：$$d (p_0 \psi_0) / ds$$ 是加权条件平均随 $$s$$ 的输运，$$\sigma_0 p_0 \psi_0$$ 是材料 0 中的吸收，$$p_0 S_0$$ 是材料 0 的源贡献；右端末两项是转移的得失，$$p_1 \psi_1 / \lambda_1$$ 是材料 1 的统计以速率 $$1 / \lambda_1$$ 并入材料 0 的增益，$$p_0 \psi_0 / \lambda_0$$ 是材料 0 的统计流失。转移搬运的是概率权重而不是粒子，这是主方程结构留下的指纹。边界条件由 Eq. (3.112) 乘以 $$\psi$$ 积分而来，$$\psi_0 (0) = \hat{\psi}_0$$ 与 $$\psi_1 (0) = \hat{\psi}_1$$，见 Eq. (3.118)。书中指出，Eqs. (3.115) 至 (3.118) 构成 $$\langle \psi (s) \rangle$$ 的完整且精确的描述，并容纳 Eq. (3.111) 型的随机入射。

与平滑法接线。对 Eqs. (3.116) 与 (3.117) 换变量，从 $$\psi_0$$ 与 $$\psi_1$$ 换到 $$\langle \psi \rangle$$ 与 $$\chi$$，

$$
\langle \psi \rangle = p_0 \psi_0 + p_1 \psi_1 ,
\tag{3.119}
$$

$$
\chi = \left( p_0 p_1 \right)^{1/2} \left( \psi_0 - \psi_1 \right) ,
\tag{3.120}
$$

$$\chi$$ 乘了份额的几何平均，度量两相条件平均的分离程度，$$\chi = 0$$ 时两相强度相等，问题退化回原子混合；逆变换见 Eqs. (3.121) 与 (3.122)。两式相加得

$$
\frac{d \langle \psi \rangle}{d s} + \langle \sigma \rangle \langle \psi \rangle + \nu \chi = \langle S \rangle ,
\tag{3.123}
$$

其中 $$\nu$$ 由 Eq. (3.88) 给出，$$\nu = \left( p_0 p_1 \right)^{1/2} \left( \sigma_0 - \sigma_1 \right)$$，$$\langle S \rangle$$ 与 $$\langle \sigma \rangle$$ 见 Eqs. (3.93) 与 (3.94)。与原子混合方程相比只多出耦合项 $$\nu \chi$$，平均强度偏离原子混合的全部内容都集中在这一项。将 Eq. (3.116) 乘 $$\left( p_1 / p_0 \right)^{1/2}$$、Eq. (3.117) 乘 $$\left( p_0 / p_1 \right)^{1/2}$$ 后相减，利用 $$p_0 + p_1 = 1$$，得

$$
\frac{d \chi}{d s} + \left( p_1 \sigma_0 + p_0 \sigma_1 \right) \chi + \nu \langle \psi \rangle = T + \left( \frac{p_1}{\lambda_1} - \frac{p_0}{\lambda_0} + \frac{d p_1}{d s} \right) \langle \psi \rangle - \left( \frac{1}{\lambda_0} + \frac{1}{\lambda_1} + \frac{1}{2 p_0} \frac{d p_0}{d s} + \frac{1}{2 p_1} \frac{d p_1}{d s} \right) \chi ,
\tag{3.124}
$$

$$T$$ 由 Eq. (3.91) 给出，$$T = \left( p_0 p_1 \right)^{1/2} \left( S_0 - S_1 \right)$$。含导数的两块来自 $$\chi$$ 定义中份额因子对 $$s$$ 的导数，由状态概率自身的方程消去：Eqs. (3.125) 与 (3.126) 把抽象设定的 Eqs. (3.103) 与 (3.104) 原样搬到 $$s$$ 变量，即 $$d p_0 / ds = p_1 / \lambda_1 - p_0 / \lambda_0$$ 与 $$d p_1 / ds = p_0 / \lambda_0 - p_1 / \lambda_1$$。代入 Eq. (3.124)，$$\langle \psi \rangle$$ 的系数恰好抵消，$$\chi$$ 的系数收拢为

$$
\frac{d \chi}{d s} + \left[ p_1 \sigma_0 + p_0 \sigma_1 + \frac{1}{2} \left( \frac{1}{\lambda_0 p_1} + \frac{1}{\lambda_1 p_0} \right) \right] \chi + \nu \langle \psi \rangle = T .
\tag{3.127}
$$

方括号里的转移率组合正是不均匀马尔可夫过程相关长度的倒数，见 Eq. (2.77) 与

$$
\frac{1}{\lambda_c} = \frac{1}{2} \left( \frac{1}{\lambda_0 p_1} + \frac{1}{\lambda_1 p_0} \right) ,
\tag{3.128}
$$

于是

$$
\frac{d \chi}{d s} + \hat{\sigma} \chi + \nu \langle \psi \rangle = T ,
\tag{3.129}
$$

$$\hat{\sigma}$$ 由 Eq. (3.90) 给出。记号清点许诺的当场指认就在这里：$$\hat{\sigma} = p_1 \sigma_0 + p_0 \sigma_1 + 1 / \lambda_c = \langle \sigma \rangle + \left( p_1 - p_0 \right) \left( \sigma_0 - \sigma_1 \right) + 1 / \lambda_c$$，而 3.2 节的 $$\bar{\sigma} = \langle \sigma \rangle + \eta$$ 见 Eqs. (3.39) 与 (3.66)，$$\eta = 1 / \lambda_c$$；带帽与不带帽的记号相差一份与份额有关的截面差组合 $$\left( p_1 - p_0 \right) \left( \sigma_0 - \sigma_1 \right)$$。份额相等时两者重合，份额偏离一半且截面差可观时两者分开，这份差别将在下一节的有效截面里变成实际数值差异。另有两条当场可验的联系：$$\nu$$ 的平方正是两点自关联的振幅 $$\beta$$，即 Eq. (3.65)；$$\nu$$ 与 $$T$$ 的乘积正是交叉关联的振幅 $$\alpha$$，即 Eq. (3.64)。平滑法里以关联函数面目出现的统计量，在主方程语言里是两个耦合系数的平方与乘积。

Eqs. (3.123) 与 (3.129) 的边界条件由 Eqs. (3.111)、(3.119) 与 (3.120) 转换而来，

$$
\langle \psi (0) \rangle = p_0 (0) \hat{\psi}_0 + p_1 (0) \hat{\psi}_1 ,
\tag{3.130}
$$

$$
\chi (0) = \left[ p_0 (0) p_1 (0) \right]^{1/2} \left( \hat{\psi}_0 - \hat{\psi}_1 \right) .
\tag{3.131}
$$

书中确认，Eqs. (3.123) 与 (3.129) 与平滑法一节 Levermore 闭合的方程组 Eq. (3.92) 完全相同，但这里的推导只用了两次相加相减与一次消元；平滑法那一版要求非随机入射，$$\chi$$ 的初值只能为零，见 Eq. (3.95)，主方程版本则容纳 Eqs. (3.130) 与 (3.131) 的完整形态。3.2 节末尾预告主方程路线会以更简单的方式重新得到它，在此兑现。

主方程路线还有平滑法没有的一层：各阶矩的方程。定义条件矩 $$\langle \psi^n (s) \rangle_i$$ 为 $$s$$ 处于材料 $$i$$ 条件下 $$\psi^n$$ 的条件系综平均，$$n = 1, 2, \dots$$，由密度的含义直接有

$$
p_i (s) \langle \psi^n (s) \rangle_i = \int_0^{\infty} d \psi \, \psi^n P_i (\psi , s) .
\tag{3.132}
$$

把 Eqs. (3.109) 与 (3.110) 乘以 $$\psi^n$$ 并积分，得

$$
\frac{d \left( p_0 \langle \psi^n \rangle_0 \right)}{d s} + n \sigma_0 p_0 \langle \psi^n \rangle_0 = n p_0 S_0 \langle \psi^{n-1} \rangle_0 + \frac{p_1}{\lambda_1} \langle \psi^n \rangle_1 - \frac{p_0}{\lambda_0} \langle \psi^n \rangle_0 ,
\tag{3.133}
$$

$$
\frac{d \left( p_1 \langle \psi^n \rangle_1 \right)}{d s} + n \sigma_1 p_1 \langle \psi^n \rangle_1 = n p_1 S_1 \langle \psi^{n-1} \rangle_1 + \frac{p_0}{\lambda_0} \langle \psi^n \rangle_0 - \frac{p_1}{\lambda_1} \langle \psi^n \rangle_1 .
\tag{3.134}
$$

$$n$$ 阶矩的方程以 $$n - 1$$ 阶矩为非齐次项，从 $$n = 1$$ 起步逐阶向上解，每阶自带方程，不存在闭合问题；$$n = 1$$ 时 Eqs. (3.133) 与 (3.134) 退回 Eqs. (3.116) 与 (3.117)。边界条件由 Eqs. (3.112) 乘以 $$\psi^n$$ 积分而来，$$\langle \psi^n (0) \rangle_i = \hat{\psi}_i^{\, n}$$，见 Eqs. (3.135) 与 (3.136)。总矩按份额拼合，

$$
\langle \psi^n \rangle = p_0 \langle \psi^n \rangle_0 + p_1 \langle \psi^n \rangle_1 .
\tag{3.137}
$$

最关心的是 $$n = 2$$，它进入方差（variance）

$$
V = \langle \psi^2 \rangle - \langle \psi \rangle^2 ,
\tag{3.138}
$$

方差度量随机解 $$\psi (s)$$ 围绕均值 $$\langle \psi (s) \rangle$$ 的散布幅度。方差大意味着散布大，此时只知道均值不足以把握随机输运问题，均值之外核对方差是判断平均描述是否够用的直接手段。

收束本节并对比两条路线。主方程方法比平滑法更简单也更完整：简单在于两次相加相减得到 Levermore 用整页算子代数换来的方程组，完整在于矩逐阶可解、随机边界天然容纳。标题中精确但无限的确切含义在此：精确不以近似为代价，代价转移到未知量的数量上，平均强度本身只由两条常微分方程决定，完整的统计描述则需要无穷阶矩或一个连续分布函数。适用域对比：平滑法对一般统计只需多点关联函数，但要小涨落才有低阶截断的合法性，且边界入射必须非随机；主方程要马尔可夫统计与无散射的沿射线初值结构，换来的是精确与全部矩，边界入射可以随机。共同的边界在散射：书中明言，一旦计入散射相互作用，两种方法都不能给出精确表述，这是第 4 章的主题。

## 四、简化模型：有效截面与有效源

本章至此已给出精确解 Eq. (3.85) 与精确方程组 Eqs. (3.116) 与 (3.117)，3.4 节的目标不是再添一层精确，而是换一种实用形态：把统计的影响压缩进少数系数，让平均强度的方程在形式上与非随机输运完全一样。动机在计算一侧，非随机输运方程积累了大量解析与数值解法，若随机性可以被吸收进有效系数，这些解法就能原样用于平均强度。

书内先摆出一般形态。一般输运方程 Eq. (1.51) 重录为

$$
\frac{1}{v} \frac{\partial \psi (E , \Omega)}{\partial t} + \Omega \cdot \nabla \psi (E , \Omega) + \sigma (E) \psi (E , \Omega) = S (E , \Omega) + \int_0^{\infty} d E' \int_{4 \pi} d \Omega' \, \sigma_s \left( E' \rightarrow E , \Omega' \cdot \Omega \right) \psi \left( E' , \Omega' \right) ,
\tag{3.139}
$$

位置与时间的依赖按本书惯例不写出。期望的目标是对系综平均强度有同形的方程，

$$
\frac{1}{v} \frac{\partial \langle \psi (E , \Omega) \rangle}{\partial t} + \Omega \cdot \nabla \langle \psi (E , \Omega) \rangle + \sigma_{eff} (E) \langle \psi (E , \Omega) \rangle = S_{eff} (E , \Omega) + \int_0^{\infty} d E' \int_{4 \pi} d \Omega' \, \sigma_{s, eff} \left( E' \rightarrow E , \Omega' \cdot \Omega \right) \langle \psi (E' , \Omega') \rangle ,
\tag{3.140}
$$

$$\sigma_{eff}$$、$$\sigma_{s, eff}$$ 与 $$S_{eff}$$ 是非随机的有效量（effective quantities），三个定义合起来构成把二元混合均匀化为一种等效背景材料的配方；定义得当，非随机方程的全部解法可直接搬到 Eq. (3.140)。本节在定常、无散射、均匀马尔可夫统计、$$\sigma_i$$、$$S_i$$ 与 $$\lambda_i$$ 均与位置无关的设定下给出构造 $$\sigma_{eff}$$ 与 $$S_{eff}$$ 的一种策略；散射核的有效版本 $$\sigma_{s, eff}$$ 属于散射问题，与时间依赖、空间不均匀一起留给第 4 章。

回到本章的方程。Eq. (2.1) 重录为 Eq. (3.141)，非随机边界下的精确解 $$\langle \psi (s) \rangle$$ 已知，即 Eq. (3.85)。目标是近似方程

$$
\frac{d \langle \psi \rangle}{d s} + \sigma_{eff} \langle \psi \rangle = S_{eff} ,
\tag{3.142}
$$

$$\sigma_{eff}$$ 与 $$S_{eff}$$ 不依赖 $$s$$，分别称为有效截面（effective cross section）与有效源（effective source），第一节记号清点预告的两个词在此兑现。书中先划清界限：不存在任何定义能让 Eq. (3.142) 精确复现 $$\langle \psi \rangle$$。无源问题的精确解是两个衰减指数之和，而 Eq. (3.142) 只给单个指数，

$$
\langle \psi (s) \rangle = \hat{\psi} \, e^{- \sigma_{eff} s} ,
\tag{3.143}
$$

$$\hat{\psi}$$ 是 $$s = 0$$ 处的值。有效量的定义必然是近似的，因而带有任意性；本节的策略是让模型保住精确解的两个整体特征。第 4 章将用渐近方法在更一般设定下重做此事，任意性更小，结论与本节完全一致。

第一个特征：平均自由程（mean free path）正确。按第 1 章 Eqs. (1.24) 至 (1.29) 的定义，平均自由程 $$\ell$$ 是粒子行进距离 $$s$$ 的加权平均，权重是粒子在 $$s$$ 处发生碰撞的份额，

$$
\ell = \frac{1}{\hat{\psi}} \int_0^{\hat{\psi}} s \, \lvert d \langle \psi \rangle \rvert = \frac{1}{\hat{\psi}} \int_0^{\infty} d s \, \langle \psi (s) \rangle ,
\tag{3.144}
$$

第二个等号来自分部积分。把模型的单指数解 Eq. (3.143) 代入 Eq. (3.144)，得

$$
\ell = \frac{1}{\sigma_{eff}} ,
\tag{3.145}
$$

与非随机情形第 1 章的结果同形。把精确解 Eq. (3.85) 取 $$S_i = 0$$ 代入 Eq. (3.144)，积分后得

$$
\ell = \frac{\hat{\sigma}}{r_- r_+} = \frac{\hat{\sigma}}{\hat{\sigma} \langle \sigma \rangle - \beta} ,
\tag{3.146}
$$

$$r_-$$ 与 $$r_+$$ 是 Eqs. (3.86) 给出的两个衰减常数，末尾的乘积用了它们的显式表达式。联立 Eqs. (3.145) 与 (3.146)，

$$
\sigma_{eff} = \langle \sigma \rangle - \frac{\beta}{\hat{\sigma}} .
\tag{3.147}
$$

代入 $$\beta$$ 的 Eq. (3.65)、$$\hat{\sigma}$$ 的 Eq. (3.84) 与 $$\langle \sigma \rangle$$ 的 Eq. (3.94)，化为用两相截面与转移率写出的显式形式，

$$
\sigma_{eff} = \frac{\lambda_0 \sigma_0 + \lambda_1 \sigma_1 + \lambda_0 \lambda_1 \sigma_0 \sigma_1}{\lambda_0 + \lambda_1 + \lambda_0 \lambda_1 \left( p_0 \sigma_1 + p_1 \sigma_0 \right)} ,
\tag{3.148}
$$

份额为 $$p_i = \lambda_i / (\lambda_0 + \lambda_1)$$，见 Eq. (3.149)，与第 2 章的 Eq. (2.92) 一致；相关长度为 $$\lambda_c = \lambda_0 \lambda_1 / (\lambda_0 + \lambda_1)$$，见 Eq. (3.150)，即 Eq. (2.93)。用这两个量收拢，Eq. (3.148) 成为

$$
\sigma_{eff} = \frac{p_0 \sigma_0 + p_1 \sigma_1 + \sigma_0 \sigma_1 \lambda_c}{1 + \left( p_0 \sigma_1 + p_1 \sigma_0 \right) \lambda_c} .
\tag{3.151}
$$

逐项看 Eq. (3.151)：分子首项 $$p_0 \sigma_0 + p_1 \sigma_1$$ 是原子混合的份额加权截面，第二项 $$\sigma_0 \sigma_1 \lambda_c$$ 是两相截面乘积乘以相关长度，随统计结构的空间尺度线性增长；分母把这份修正按两相截面的交叉组合 $$p_0 \sigma_1 + p_1 \sigma_0$$ 折算回去。书中验证了三个物理正确的极限。单一材料极限（single material limit），$$\lambda_i \neq 0$$ 而 $$\lambda_j = 0$$ 时材料 $$i$$ 占满介质，

$$
\sigma_{eff} = \sigma_i , \quad \lambda_i \neq 0 , \lambda_j = 0 ,
\tag{3.152}
$$

原子混合极限（atomic mix limit），$$\lambda_0$$ 与 $$\lambda_1$$ 都趋于零时，

$$
\sigma_{eff} = \langle \sigma \rangle , \quad \lambda_0 , \lambda_1 = 0 ,
\tag{3.153}
$$

弱耦合极限（weak coupling limit），$$\lambda_0$$ 与 $$\lambda_1$$ 都趋于无穷时，

$$
\frac{1}{\sigma_{eff}} = \frac{p_0}{\sigma_0} + \frac{p_1}{\sigma_1} , \quad \lambda_0 , \lambda_1 = \infty .
\tag{3.154}
$$

弱耦合极限值得多说一句：$$\lambda_i$$ 无界增大时转移越来越稀疏，Eqs. (3.116) 与 (3.117) 解耦，两相各管各的输运，此时混合体的平均自由程应当是两相平均自由程按材料出现概率的加权平均，Eq. (3.154) 恰是这个内容。

第二个特征：无穷均匀有效介质中的解精确。模型 Eq. (3.142) 的远场值为

$$
\langle \psi \rangle_{\infty} = \frac{S_{eff}}{\sigma_{eff}} ,
\tag{3.155}
$$

精确值由 Eq. (3.85) 取 $$s \rightarrow \infty$$ 得到，两个指数项衰减殆尽，只剩常数项，

$$
\langle \psi \rangle_{\infty} = \frac{\langle S \rangle \hat{\sigma} - \alpha}{r_- r_+} = \frac{\langle S \rangle \hat{\sigma} - \alpha}{\hat{\sigma} \langle \sigma \rangle - \beta} ,
\tag{3.156}
$$

又一次用到 Eqs. (3.86)。这个表达式同时也是第三节方程组 Eqs. (3.123) 与 (3.129) 的不动点：两式消去 $$\chi$$ 即得同一结果，$$\nu^2 = \beta$$ 与 $$\nu T = \alpha$$ 两条联系在此派上用场。联立 Eqs. (3.155) 与 (3.156)，

$$
S_{eff} = \sigma_{eff} \left( \frac{\langle S \rangle \hat{\sigma} - \alpha}{\hat{\sigma} \langle \sigma \rangle - \beta} \right) ,
\tag{3.157}
$$

代入 Eq. (3.147)，分母 $$\hat{\sigma} \langle \sigma \rangle - \beta$$ 与 $$\sigma_{eff} = \left( \hat{\sigma} \langle \sigma \rangle - \beta \right) / \hat{\sigma}$$ 相消，得

$$
S_{eff} = \langle S \rangle - \frac{\alpha}{\hat{\sigma}} .
\tag{3.158}
$$

代 $$\alpha$$ 的 Eq. (3.64)、$$\hat{\sigma}$$ 的 Eq. (3.84) 与 $$\langle S \rangle$$ 的 Eq. (3.93)，

$$
S_{eff} = \frac{\lambda_0 S_0 + \lambda_1 S_1 + \lambda_0 \lambda_1 \left( p_0 \sigma_1 S_0 + p_1 \sigma_0 S_1 \right)}{\lambda_0 + \lambda_1 + \lambda_0 \lambda_1 \left( p_0 \sigma_1 + p_1 \sigma_0 \right)} ,
\tag{3.159}
$$

再用 Eqs. (3.149) 与 (3.150) 收拢，

$$
S_{eff} = \frac{p_0 S_0 + p_1 S_1 + \left( p_0 \sigma_1 S_0 + p_1 \sigma_0 S_1 \right) \lambda_c}{1 + \left( p_0 \sigma_1 + p_1 \sigma_0 \right) \lambda_c} .
\tag{3.160}
$$

Eq. (3.160) 与 Eq. (3.151) 结构平行：$$\langle S \rangle$$ 在分子首项顶替 $$\langle \sigma \rangle$$ 的位置，截面与源的交叉组合顶替两相截面乘积的位置，分母则完全相同。交叉组合的出现不是巧合，源涨落与截面涨落共享同一个指数关联，见 Eqs. (3.62) 与 (3.63)，凡截面差出现处源差结伴而行。

书中随后的检验把两个有效量一次锁在一起。取

$$
S_i = \sigma_i B ,
\tag{3.161}
$$

这是辐射输运中两相温度相同时的情形，$$B$$ 基本上是 Planck 函数，记号清点预告过的大写 $$B$$ 在此第二次登场，与 3.2 节的投影算子 $$B_1$$、$$B_2$$ 无关。此时 Eq. (3.160) 的分子恰为 Eq. (3.151) 分子的 $$B$$ 倍，对比两式立得

$$
S_{eff} = \sigma_{eff} B ,
\tag{3.162}
$$

有效方程 Eq. (3.142) 成为

$$
\frac{d \langle \psi \rangle}{d s} + \sigma_{eff} \langle \psi \rangle = \sigma_{eff} B .
\tag{3.163}
$$

其无穷介质解为

$$
\langle \psi \rangle = B ,
\tag{3.164}
$$

这正是物理上正确的结果：统计的每一个实现都必须给出热力学平衡（thermodynamic equilibrium）解

$$
\psi = B ,
\tag{3.165}
$$

对每个实现都成立的 Eq. (3.165) 取系综平均，得到的正是有效模型预言的 Eq. (3.164)。Eqs. (3.151) 与 (3.160) 定义的有效模型因此保住了热力学平衡性质。

最后并排读三组已有公式，把简化模型放回本章的坐标系。与原子混合的关系由极限 Eq. (3.153) 给出：$$\lambda_c \rightarrow 0$$ 时 Eqs. (3.151) 与 (3.160) 退化为 $$\sigma_{eff} = \langle \sigma \rangle$$ 与 $$S_{eff} = \langle S \rangle$$，模型严格回到原子混合方程，即平滑法的零阶层级；统计结构的全部影响都挂在 $$\lambda_c$$ 与交叉组合上，相关长度归零则结构信息归零。与 3.2 节二阶截断的关系由 Eq. (3.147) 与 Eq. (3.38) 并排看出，这一段是初等代数层面的对比：小涨落近似局部化后的 $$n = 0$$ 项给出有效衰减 $$\langle \sigma \rangle - \beta / \bar{\sigma}$$ 与有效源修正 $$- \alpha / \bar{\sigma}$$，其中 $$\bar{\sigma} = \langle \sigma \rangle + \eta$$ 见 Eqs. (3.39) 与 (3.66)；本节以精确解为标尺定出的系数是 $$\langle \sigma \rangle - \beta / \hat{\sigma}$$ 与 $$\langle S \rangle - \alpha / \hat{\sigma}$$。骨架完全相同，差别只在分母，第三节的指认在此生效：$$\hat{\sigma} - \bar{\sigma} = \left( p_1 - p_0 \right) \left( \sigma_0 - \sigma_1 \right)$$。清点幂次，$$\beta$$ 与 $$\alpha$$ 都是截面差的二阶量，见 Eqs. (3.65) 与 (3.64)，分母之差是一阶量，于是两套系数之差是截面差的三阶小量，二阶截断的精度内两者重合；小涨落近似丢掉的恰是分母里那份与份额有关的截面差组合，那是本节系数在涨落极小时的低阶近似形态。

书中收尾交代适用范围：本节全部结论只适用于定常输运、均匀马尔可夫统计、两相性质 $$\sigma_i$$ 与 $$S_i$$ 不随位置变化的情形。第 4 章在 Eq. (3.140) 的一般语境下用渐近方法重新处理有效量，对象扩及总截面、散射核与源，纳入时间依赖、散射、不均匀马尔可夫统计以及随位置变化的 $$\sigma_i$$、$$\sigma_{si}$$ 与 $$S_i$$；论证思路与本节完全不同，最终结果却与 Eq. (3.151) 和 Eq. (3.160) 完全一致。同一组有效量从两条独立的路径各得到一次，这是它们并非临时拼凑的最好证据。

## 五、光学深度的分布

本章以一个同样可以一路算到底的统计量收尾。3.5 节计算光学深度（optical depth）的分布，这是本章开头预告过、第 4 章处理含散射问题时要直接取用的量。沿射线从 $$s_0$$ 走到 $$s_0 + s$$，光学深度定义为截面的线积分，

$$
\tau (s) = \int_{s_0}^{s_0 + s} d s' \, \sigma (s') ,
\tag{3.166}
$$

它是用平均自由程量过的距离，无散射输运沿射线的衰减因子 $$e^{- \tau}$$ 里出现的就是它，对蒙卡读者不必多作解释。$$\sigma$$ 是随机变量，$$\tau$$ 随之也是：每一个介质实现给出一对数，系综赋予 $$\tau$$ 一个分布。本节的任务是，给定几何距离 $$s$$，求出 $$\tau$$ 的概率分布。统计与位置无关，$$s_0$$ 的位置无关紧要，分布只依赖间距 $$s$$。介质只有两态，Eq. (3.166) 的线积分按材料分流，

$$
\tau (s) = \sigma_0 \times [ \text{total track length through 0 in distance } s ] + \sigma_1 \times [ \text{total track length through 1 in distance } s ] ,
\tag{3.167}
$$

两相截面各自乘以距离 $$s$$ 内该相的总径迹长度（track length）。光学深度的分布由此归结为两个总径迹长度的分布，第一节记号清点预告的径迹长度随机变量在此登场。

计算总径迹长度的分布，书中借用 Lindley (1980) 讨论过的一个问题。介质沿径迹呈包装（packet）状交替，粒子穿完一段流体 0 后进入流体 1，如此往复。记第 $$i$$ 段流体 0 包装内的长度为随机变量 $$X_i$$，第 $$i$$ 段流体 1 包装内的长度为 $$Y_i$$。本章前面已由马尔可夫统计证明（Eq. 3.74），$$X_i$$ 与 $$Y_i$$ 相互独立且都服从指数分布，累积分布函数（cumulative distribution function）为

$$
P ( X_i < x ) = G (x) = 1 - e^{- x / \lambda_0} , \quad 0 \leq x < \infty ,
\tag{3.168}
$$

$$
P ( Y_i < y ) = H (y) = 1 - e^{- y / \lambda_1} , \quad 0 \leq y < \infty .
\tag{3.169}
$$

指数的均值就是两相平均弦长 $$\lambda_0$$ 与 $$\lambda_1$$，马尔可夫线统计的全部参数仍然只有这两个，即第二篇 Eqs. (2.92) 与 (2.93) 备好的那套线统计沿粒子径迹的形态。$$n$$ 段同相包装串联的总长需要自己的记号，

$$
G_n (x) = P \left( \sum_{i = 1}^{n} X_i < x \right) , \quad n \geq 1 ,
\tag{3.170}
$$

$$
H_n (y) = P \left( \sum_{i = 1}^{n} Y_i < y \right) , \quad n \geq 1 ,
\tag{3.171}
$$

并约定

$$
G_0 (x) = H_0 (y) = 1 .
\tag{3.172}
$$

$$G_n$$ 与 $$H_n$$ 是 $$n$$ 段包装总径迹长度的分布；$$n = 0$$ 表示没有包装，分布取常值 1，这条约定让后面的求和从零起畅通无阻。

再引入两个条件径迹长度随机变量：$$\beta (s)$$ 是已知 $$s_0$$ 在流体 0 内时距离 $$s$$ 中流体 1 的总径迹长度，$$\alpha (s)$$ 是已知 $$s_0$$ 在流体 1 内时距离 $$s$$ 中流体 0 的总径迹长度。记号清点的警示在此兑现：带宗量的 $$\beta (s)$$、$$\alpha (s)$$ 是本节的随机变量，与 Eqs. (3.64)、(3.65) 里作为关联振幅的不带宗量 $$\alpha$$、$$\beta$$ 只是同字形，书靠有无宗量区分两套含义，本节内两套还会同框出现，阅读时以宗量为辨。按 Eq. (3.167) 的分解，光学深度依起点只有两种表达，

$$
\tau (s) = \sigma_1 \beta (s) + \sigma_0 [ s - \beta (s) ] , \quad s_0 \in 0 ,
\tag{3.173}
$$

$$
\tau (s) = \sigma_0 \alpha (s) + \sigma_1 [ s - \alpha (s) ] , \quad s_0 \in 1 .
\tag{3.174}
$$

逐项看 Eq. (3.173)：$$\beta (s)$$ 段径迹泡在流体 1 里，乘 $$\sigma_1$$；余下的 $$s - \beta (s)$$ 段在流体 0 里，乘 $$\sigma_0$$。随机性全部收进一个变量，$$\tau$$ 的分布由 $$\beta (s)$$ 或 $$\alpha (s)$$ 的分布完全决定。

累积分布函数 $$F (t, s)$$ 定义为给定几何距离 $$s$$ 时 $$\tau (s)$$ 小于 $$t$$ 的概率，按起点作全概率展开，

$$
F (t, s) = P [ \tau (s) < t ] = P \{ \sigma_1 \beta (s) + \sigma_0 [ s - \beta (s) ] < t \} P ( s_0 \in 0 ) + P \{ \sigma_0 \alpha (s) + \sigma_1 [ s - \alpha (s) ] < t \} P ( s_0 \in 1 ) ,
\tag{3.175}
$$

起点落在哪一相的概率就是体积份额，

$$
P ( s_0 \in 0 ) = p_0 , \quad P ( s_0 \in 1 ) = p_1 .
\tag{3.176}
$$

从 Eq. (3.173) 解出 $$\beta$$，$$\tau < t$$ 等价于 $$\beta (s) > ( \sigma_0 s - t ) / ( \sigma_0 - \sigma_1 )$$，起点在 1 的一支同法整理但不等号反向，

$$
F (t, s) = p_0 P \left[ \beta (s) > \frac{\sigma_0 s - t}{\sigma_0 - \sigma_1} \right] + p_1 P \left[ \alpha (s) < \frac{t - \sigma_1 s}{\sigma_0 - \sigma_1} \right] .
\tag{3.177}
$$

把流体标号取得使 $$\sigma_0 > \sigma_1$$，由 $$0 \leq \alpha, \beta \leq s$$，总径迹长度不会超过总距离，Eq. (3.177) 立刻给出两端的取值，

$$
F (t, s) = \left\{ \begin{array}{ll} 0, & t < \sigma_1 s \\ 1, & t > \sigma_0 s \end{array} \right. ,
\tag{3.178}
$$

这是物理陈述：距离 $$s$$ 内光学深度的下限是全程流体 1 的 $$\sigma_1 s$$，上限是全程流体 0 的 $$\sigma_0 s$$，中段之外的部分就此封口。

中段 $$\sigma_1 s < t < \sigma_0 s$$ 需要知道 $$\beta (s)$$ 与 $$\alpha (s)$$ 自身的分布，书中仍循 Lindley 的论证，把事件按流体 0 包装的段数 $$n$$ 分解。Eq. (3.170) 的定义直接给出恰为 $$n$$ 段介入时的概率，即 $$n$$ 段流体 0 包装串联的总长小于 $$s - x$$ 而 $$n + 1$$ 段的总长已经超出，

$$
P = G_n (s - x) - G_{n + 1} (s - x) .
\tag{3.179}
$$

此事发生时，距离 $$s$$ 内流体 1 侧的总径迹长度分装在 $$n$$ 段流体 1 包装里，小于 $$x$$ 的概率为 $$H_n (x)$$。$$X_i$$ 与 $$Y_i$$ 两序列独立，联合概率相乘，对 $$n$$ 从 0 到无穷求和，

$$
P [ \beta (s) < x ] = \sum_{n = 0}^{\infty} H_n (x) \left[ G_n (s - x) - G_{n + 1} (s - x) \right] ,
\tag{3.180}
$$

$$\alpha (s)$$ 的分布交换两相下标同理得到，

$$
P [ \alpha (s) < x ] = \sum_{n = 0}^{\infty} G_n (x) \left[ H_n (s - x) - H_{n + 1} (s - x) \right] .
\tag{3.181}
$$

本篇补一条独立核验，给 Eq. (3.180) 一个更直观的等价读法：$$\beta (s) \geq x$$ 当且仅当流体 1 的累计径迹在距离 $$s$$ 内首次达到水平 $$x$$，而触及点若落在第 $$n$$ 段流体 1 包装内，其位置恰为前 $$n$$ 段流体 0 径迹之和再加 $$x$$；触及发生在第几段包装是 $$Y_i$$ 序列的事件，触及位置不超界是 $$X_i$$ 序列的事件，两者独立，各自求概率相乘、对 $$n$$ 求和，整理后正是 Eq. (3.180)。$$x \to 0$$ 时求和只剩 $$n = 0$$ 项，给出 $$e^{- s / \lambda_0}$$，恰是全程留在流体 0、$$\beta (s) = 0$$ 这一事件的概率，端点行为无误。

求和号下的 $$H_n$$ 与 $$G_n$$ 有现成的显式表达。经典结果（Medhi, 1982）：$$n$$ 个独立同分布、均值为 $$1 / \lambda$$ 的指数随机变量之和服从伽马分布（gamma distribution）。落到本节的两相，

$$
G_n (x) = \int_0^x d x' \, \frac{ ( x' / \lambda_0 )^{n - 1} e^{- x' / \lambda_0} }{ \lambda_0 ( n - 1 )! } , \quad n \geq 1 ,
\tag{3.182}
$$

$$
H_n (y) = \int_0^y d y' \, \frac{ ( y' / \lambda_1 )^{n - 1} e^{- y' / \lambda_1} }{ \lambda_1 ( n - 1 )! } , \quad n \geq 1 .
\tag{3.183}
$$

被积函数是指数密度自身的 $$n$$ 重卷积，$$n - 1$$ 次多项式乘指数，$$n$$ 越大分布峰越靠右。联立 Eqs. (3.172)、(3.182) 与 (3.183)，相邻阶之差有闭式；本篇补出其中缘由：Eq. (3.182) 的被积函数减去下一阶的被积函数，恰是 $$( x' / \lambda_0 )^n e^{- x' / \lambda_0} / n!$$ 对 $$x'$$ 的导数，积分立得

$$
G_n (s - x) - G_{n + 1} (s - x) = \frac{1}{ n !} \left( \frac{s - x}{ \lambda_0 } \right)^n e^{- ( s - x ) / \lambda_0} , \quad n \geq 0 ,
\tag{3.184}
$$

$$
H_n (s - x) - H_{n + 1} (s - x) = \frac{1}{ n !} \left( \frac{s - x}{ \lambda_1 } \right)^n e^{- ( s - x ) / \lambda_1} , \quad n \geq 0 .
\tag{3.185}
$$

$$n = 0$$ 的情形由约定 Eq. (3.172) 兜底。代 Eq. (3.184) 入 Eq. (3.180)，把 $$H_n (x)$$ 的积分与无穷求和交换，剩下的组合收拢为修正贝塞尔函数（modified Bessel function）的表达式，

$$
P [ \beta (s) < x ] = e^{- ( s - x ) / \lambda_0} \left\{ 1 + \left( \frac{s - x}{ \lambda_0 \lambda_1 } \right)^{1 / 2} \int_0^x d y \, \frac{ e^{- y / \lambda_1} }{ y^{1 / 2} } I_1 \left[ 2 \left( \frac{ ( s - x ) y }{ \lambda_0 \lambda_1 } \right)^{1 / 2} \right] \right\} ,
\tag{3.186}
$$

其中认出的正是修正贝塞尔函数的 Taylor 级数，

$$
I_1 (z) = \sum_{r = 0}^{\infty} \frac{ ( z / 2 )^{2 r + 1} }{ r ! ( r + 1 )! } .
\tag{3.187}
$$

逐项看 Eq. (3.186)：花括号外的指数因子是 $$n = 0$$ 项的遗留，对应全程不进流体 1 的实现；积分收拢了全部 $$n \geq 1$$ 的项，$$I_1$$ 级数分母里 $$r!$$ 与 $$(r+1)!$$ 的搭配正是求和中 $$1 / ( n! (n-1)! )$$ 型组合的自然产物。$$\alpha (s)$$ 的结果交换两相下标即得。

利用 $$P [ \beta (s) > x ] = 1 - P [ \beta (s) < x ]$$，连同 $$\alpha (s)$$ 的结果一起代回 Eq. (3.177)，中段的累积分布函数就位，

$$
F ( \tau , s ) = p_0 \left\{ 1 - e^{- u} \left[ 1 + 2 \int_0^{ ( u v )^{1 / 2} } d x \, I_1 ( 2 x ) e^{- x^2 / u} \right] \right\} + p_1 e^{- v} \left[ 1 + 2 \int_0^{ ( u v )^{1 / 2} } d x \, I_1 ( 2 x ) e^{- x^2 / v} \right] , \quad \sigma_1 s < \tau < \sigma_0 s ,
\tag{3.188}
$$

其中引入了两个无量纲里程，

$$
u = \frac{1}{ \lambda_0 } \left( \frac{ \tau - \sigma_1 s }{ \sigma_0 - \sigma_1 } \right) , \quad v = \frac{1}{ \lambda_1 } \left( \frac{ \sigma_0 s - \tau }{ \sigma_0 - \sigma_1 } \right) .
\tag{3.189}
$$

Eqs. (3.178) 与 (3.188) 拼出一切正 $$\tau$$ 的累积分布函数，几何距离 $$s$$ 只是分布的参数。显式形状由三块组成：下端常数零、上端常数一、中间一段贝塞尔核。$$u$$ 把离开下端 $$\sigma_1 s$$ 的余量换算成流体 0 平均弦长的倍数，$$v$$ 把距上端 $$\sigma_0 s$$ 的余量换算成流体 1 平均弦长的倍数，积分上限 $$(uv)^{1/2}$$ 是两者的几何平均，两相的里程在此咬合。分布并非纯连续，本篇补两个端点核对：$$\tau$$ 从上方趋于 $$\sigma_1 s$$ 时 Eq. (3.188) 给出 $$F \to p_1 e^{- s / \lambda_1}$$，$$\tau$$ 从下方趋于 $$\sigma_0 s$$ 时 $$F \to p_0 ( 1 - e^{- s / \lambda_0} ) + p_1$$，与 Eq. (3.178) 的常数衔接处各缺一份质量，分别是全程留在流体 1 与全程留在流体 0 这两条实现的概率，它们以原子质量挂在分布两端。与指数分布的亲缘一目了然：单段包装指数分布，$$n$$ 段串联伽马分布，往复穿越的包装序列再经贝塞尔函数收拢，整条分布链条都从 Eq. (3.74) 的无记忆性长出来。

书中随即用这个分布解一个透射问题，这是本节真正的归宿，也让本章的精确解多出一条来路。第一篇的 Eq. (2.7) 是固定介质实现下的指数解，统计物理的用语称之为淬火（quenched）量；本篇前几节的主方程与平滑法则直接在系综平均层面求解，即退火（annealed）描述。本节的做法是从淬火解出发、对 $$\tau$$ 的分布做平均，把两条路接通。取无源 $$S = 0$$，Eq. (2.7) 成为 $$\psi (s) = \hat{\psi} e^{- \tau}$$，$$\hat{\psi}$$ 记 $$s = 0$$ 处的非随机解，顶替 Eq. (2.7) 里的 $$\psi_0$$。逐实现取系综平均，

$$
\langle \psi (s) \rangle = \hat{\psi} \langle e^{- \tau} \rangle = \hat{\psi} \int_0^{\infty} d \tau \, f ( \tau , s ) e^{- \tau} ,
\tag{3.190}
$$

$$f ( \tau , s )$$ 是光学深度随机变量的概率密度，$$s$$ 为参数。平均透射率 $$\langle \psi \rangle / \hat{\psi}$$ 就是 $$e^{- \tau}$$ 的统计平均，随机介质的全部信息都装在 $$f$$ 里。密度换累积分布更方便，对 Eq. (3.190) 分部积分，本篇补一处书中未展开的细节：全程留在流体 0 的实现在 $$\tau = \sigma_0 s$$ 处贡献原子 $$p_0 e^{- s / \lambda_0}$$，全程留在流体 1 的实现在 $$\tau = \sigma_1 s$$ 处贡献原子 $$p_1 e^{- s / \lambda_1}$$，两份原子质量与边界项合并后恰得

$$
\langle \psi (s) \rangle = \hat{\psi} \left[ e^{- \sigma_0 s} + \int_{\sigma_1 s}^{\sigma_0 s} d \tau \, F ( \tau , s ) e^{- \tau} \right] ,
\tag{3.191}
$$

$$F ( \tau , s )$$ 由 Eq. (3.188) 给出。核里带着贝塞尔函数，直接积分不便，照第二节的成法换 Laplace 变换，变换变量 $$p$$，定义同 Eq. (3.81)，

$$
\Psi (p) = \hat{\psi} \left[ \frac{1}{ \sigma_0 + p } + \int_0^{\infty} d s \int_{\sigma_1 s}^{\sigma_0 s} d \tau \, F ( \tau , s ) e^{- ( p s + \tau )} \right] ,
\tag{3.192}
$$

首项是 Eq. (3.191) 中 $$e^{- \sigma_0 s}$$ 项的变换。换积分变量 $$(s, \tau)$$ 为 $$(u, v)$$，即 Eq. (3.189) 的反演；本篇补写出书里略去的中间量：$$s = \lambda_0 u + \lambda_1 v$$，$$\tau = \lambda_0 \sigma_0 u + \lambda_1 \sigma_1 v$$，被积指数随之并为 $$p s + \tau = \lambda_0 ( p + \sigma_0 ) u + \lambda_1 ( p + \sigma_1 ) v$$，雅可比式为 $$\lambda_0 \lambda_1 ( \sigma_0 - \sigma_1 )$$，积分区域映成 $$(u, v)$$ 平面的第一象限。代入 Eq. (3.188)，

$$
\Psi (p) = \frac{ \hat{\psi} }{ \sigma_0 + p } + \hat{\psi} \lambda_0 \lambda_1 ( \sigma_0 - \sigma_1 ) \int_0^{\infty} d u \int_0^{\infty} d v \left[ p_0 ( 1 - e^{- u} ) + p_1 e^{- v} - 2 p_0 g ( u , v ) + 2 p_1 g ( v , u ) \right] \exp \left\{ - \left[ \lambda_0 ( p + \sigma_0 ) u + \lambda_1 ( p + \sigma_1 ) v \right] \right\} ,
\tag{3.193}
$$

其中

$$
g (u, v) = e^{- u} \int_0^{ ( u v )^{1 / 2} } d x \, I_1 ( 2 x ) e^{- x^2 / u} .
\tag{3.194}
$$

方括号是 Eq. (3.188) 展开后的直接重组：前两块是两支分布的常数与指数部分，后两块 $$2 g$$ 是贝塞尔核的贡献，$$p_0$$ 支与 $$p_1$$ 支的区别只是 $$u$$、$$v$$ 对调。困难集中在含 $$g$$ 的两个积分，它们共享一个泛函形式。设 $$a$$、$$b$$ 为正常数，

$$
I = \int_0^{\infty} d u \int_0^{\infty} d v \, e^{- u} e^{- ( a u + b v )} \int_0^{ ( u v )^{1 / 2} } d x \, I_1 ( 2 x ) e^{- x^2 / u} ,
\tag{3.195}
$$

$$x$$ 与 $$v$$ 换序，$$x$$ 固定时 $$v$$ 的下限由 $$x \leq (uv)^{1/2}$$ 反解为 $$x^2 / u$$，

$$
I = \int_0^{\infty} d u \, e^{- ( 1 + a ) u} \int_0^{\infty} d x \, I_1 ( 2 x ) e^{- x^2 / u} \int_{x^2 / u}^{\infty} d v \, e^{- b v} ,
\tag{3.196}
$$

$$v$$ 的积分是平凡的，给出 $$e^{- b x^2 / u} / b$$，再把 $$u$$ 代换为 $$y = ( 1 + a ) u$$，

$$
I = \frac{1}{ b ( 1 + a ) } \int_0^{\infty} d x \, I_1 ( 2 x ) \int_0^{\infty} d y \exp \left[ - \left( y + \frac{ ( 1 + a ) ( 1 + b ) x^2 }{ y } \right) \right] ,
\tag{3.197}
$$

对 $$y$$ 的积分是 Gradshteyn 与 Ryzhik (1980) 积分表中的标准型，表为第二类修正贝塞尔函数（modified Bessel function of the second kind）$$K_1$$，

$$
I = \frac{2}{ b } \left( \frac{ 1 + b }{ 1 + a } \right)^{1 / 2} \int_0^{\infty} d x \, x I_1 ( 2 x ) K_1 \left( 2 \left[ ( 1 + a ) ( 1 + b ) \right]^{1 / 2} x \right) ,
\tag{3.198}
$$

最后这个 $$x$$ 积分同一手册收为超几何函数（hypergeometric function）$$F ( 2, 1; 2; z ) = ( 1 - z )^{-1}$$，只剩一个初等结果，

$$
I = \frac{1}{ 2 b ( 1 + a ) \left[ ( 1 + a ) ( 1 + b ) - 1 \right] } .
\tag{3.199}
$$

用 Eq. (3.199) 处理 Eq. (3.193) 中两个 $$g$$ 项，代数化简后收成紧凑形式，

$$
\Psi (p) = \hat{\psi} \left[ \frac{ p + \hat{\sigma} }{ ( p + \hat{\sigma} ) ( p + \langle \sigma \rangle ) - \beta } \right] ,
\tag{3.200}
$$

其中 $$\langle \sigma \rangle$$ 是系综平均截面，由 Eq. (3.94) 给出；$$\beta$$ 是两点自关联函数（Eq. 3.37）的振幅，由 Eq. (3.65) 给出，按 Eqs. (3.37) 与 (3.62) 的对照即 $$p_0 p_1 ( \sigma_0 - \sigma_1 )^2$$；$$\hat{\sigma}$$ 由 Eq. (3.84) 定义。记号警示的下半句在此生效：Eq. (3.200) 里的 $$\beta$$ 不带宗量，仍是关联振幅，与上半节完成使命的径迹变量 $$\beta (s)$$ 同框不同义。反演 Laplace 变换，得无源、均匀两相马尔可夫混合的精确平均强度，

$$
\langle \psi (s) \rangle = \hat{\psi} \left[ \left( \frac{ r_+ - \hat{\sigma} }{ r_+ - r_- } \right) e^{- r_+ s} + \left( \frac{ \hat{\sigma} - r_- }{ r_+ - r_- } \right) e^{- r_- s} \right] ,
\tag{3.201}
$$

$$r_{\pm}$$ 由 Eq. (3.86) 给出。Eq. (3.201) 与第二节平滑法级数求和得到的 Eq. (3.85) 在无源情形完全一致，同一组 $$r_{\pm}$$、同一组系数，同一精确解至此有了三条互不相同的来路：主方程、平滑法、以及本节的分布平均。第二篇预告过、供第 4 章取用的常数加两个衰减指数结构在此以精确形式落地：无源时常数项消失，两个指数的权重之和为一，衰减率由 $$\hat{\sigma}$$ 与 $$\beta$$ 组装。书中补注一段文献：份额相等即 $$p_0 = p_1 = 1/2$$ 时，Eq. (3.201) 曾由 Bourret (1964, 1966) 用仿随机算符（parastochastic operators）方法对二值马尔可夫链（dichotomic Markov chain）先行得到；Frisch (1968) 指出该方法只能处理这个对称特例，缘由与第二节 Eq. (3.70) 之后讨论过的 $$H_n$$、$$K_n$$ 在 $$n > 2$$、$$p_0 = p_1 = 1/2$$ 时消失一事相关。

已知极限逐条核对 Eq. (3.201)（取 $$\hat{\psi} = 1$$）：

$$
\langle \psi (s) \rangle \rightarrow e^{- \sigma_1 s} , \quad \lambda_0 \rightarrow 0 ,
\tag{3.202}
$$

$$
\langle \psi (s) \rangle \rightarrow e^{- \sigma_0 s} , \quad \lambda_1 \rightarrow 0 ,
\tag{3.203}
$$

$$
\langle \psi (s) \rangle \rightarrow e^{- \langle \sigma \rangle s} , \quad \lambda_{0, 1} \rightarrow 0 ,
\tag{3.204}
$$

$$
\langle \psi (s) \rangle \rightarrow p_0 e^{- \sigma_0 s} + p_1 e^{- \sigma_1 s} , \quad \lambda_{0, 1} \rightarrow \infty .
\tag{3.205}
$$

逐一解读。某一相的弦长归零，份额随之归零，介质纯化成另一相，Eqs. (3.202) 与 (3.203) 是两个纯化极限；两个弦长一齐归零，转移远快于输运，介质在小尺度上匀化，回到原子混合，是 Eq. (3.204)；两个弦长一齐放大，距离 $$s$$ 内来不及转移，平均退为各相纯指数解按份额相加，是 Eq. (3.205)。还有一个极限颇能说明问题的物理，

$$
\langle \psi (s) \rangle \rightarrow p_1 e^{- s / \lambda_1} , \quad \sigma_1 \rightarrow 0 , \quad \sigma_0 \rightarrow \infty .
\tag{3.206}
$$

此时是无限光学厚度的流体 0 团块嵌在真空背景里。系数 $$p_1$$ 是粒子起始在流体 1 即真空中的概率，起始在流体 0 的粒子因 $$\sigma_0 = \infty$$ 在 $$s = 0$$ 处即被吸收，对平均无贡献；指数因子陈述的是平均自由程恰为 $$\lambda_1$$，即相邻真空团块之间的平均距离。

本节收束成一句话：马尔可夫混合下光学深度的分布可以显式算尽，两端为常数、中段为贝塞尔核、两端各挂一份不转移实现的原子质量，平均透射率对分布一次积分即得，落点与主方程及平滑法给出的两指数精确解重合。第 4 章处理含散射的马尔可夫混合时，渐近方法要对照与取用的正是本节的分布与 Eq. (3.201) 这两件现成工具。

## 六、两个手算算例

本篇公式密度大，收尾给两个可逐步复核的手算算例。例一构造纯吸收棒，检验第二节平滑法的二阶截断究竟能把原子混合的误差收回多少；例二沿用同一组参数演示第五节光学深度分布的使用，顺带完成一条精确透射的自洽核对。两个算例的参数组合与全部数字均为本篇教学化构造，不是书中原例；引用的公式全部出自书中第三章，编号照旧。

例一构造一条长 $$L = 2$$ 的无散射定常吸收棒，两相截面 $$\sigma_0 = 0.1$$ 与 $$\sigma_1 = 5.0$$，份额 $$p_0 = p_1 = 1/2$$，介质无源，边界入射取 $$\hat{\psi} = 1$$，平均透射率即 $$\langle T \rangle = \langle \psi (L) \rangle$$。马尔可夫参数取两相平均弦长相等，$$\lambda_0 = \lambda_1 = 0.4$$，弦长为棒长的五分之一，空间结构来得及充分表现；两个转移率同为 $$1 / \lambda_i = 1 / 0.4 = 2.5$$，与粒子所在相无关，全程期望转移 $$2.5 \times 2 = 5$$ 次。份额与弦长自动相容，Eq. (3.60) 的 $$p_i = \lambda_i / \left( \lambda_0 + \lambda_1 \right)$$ 给出 $$p_0 = p_1 = 1/2$$，与设定一致。本例用到的公式对两相标签对称，直接按上述标签使用；例二的分布公式按书中约定以 $$\sigma_0$$ 记高截面相，届时对调标签再行代入。三个统计输入先算出来。

1. 平均截面，Eq. (3.94)：$$\langle \sigma \rangle = p_0 \sigma_0 + p_1 \sigma_1 = 0.5 \times 0.1 + 0.5 \times 5.0 = 0.05 + 2.5 = 2.55$$。
2. 自关联振幅，Eq. (3.65)：$$\beta = p_0 p_1 \left( \sigma_0 - \sigma_1 \right)^2 = 0.25 \times 24.01 = 6.0025$$。
3. 关联衰减率与两个截面记号，Eq. (3.66)、Eq. (3.39) 与 Eq. (3.84)：$$\eta = 1 / \lambda_c = 1 / \lambda_0 + 1 / \lambda_1 = 2.5 + 2.5 = 5.0$$；$$\bar{\sigma} = \langle \sigma \rangle + \eta = 2.55 + 5.0 = 7.55$$；$$\hat{\sigma} = \langle \sigma \rangle + \left( p_1 - p_0 \right) \left( \sigma_0 - \sigma_1 \right) + 1 / \lambda_c = 2.55 + 0 + 5.0 = 7.55$$。$$p_0 = p_1$$ 使带帽与不带帽的截面重合，这份重合是后面精确性验证的关键。

第一个数是原子混合值。$$e^{-5} = 0.0067379$$，$$e^{-0.1} = 0.904837$$，两者相乘得

$$
T_{\mathrm{am}} = \exp \left( - \langle \sigma \rangle L \right) = \exp \left( - 2.55 \times 2 \right) = e^{-5.1} = 0.0060967 .
$$

第二个数是精确平均透射，用第五节的 Eq. (3.201)。两个衰减率是式 (3.200) 分母 $$\left( p + \hat{\sigma} \right) \left( p + \langle \sigma \rangle \right) - \beta$$ 的两个零点取相反数，把 $$p = -r$$ 代入分母，$$r_{\pm}$$ 满足

$$
r^2 - \left( \hat{\sigma} + \langle \sigma \rangle \right) r + \hat{\sigma} \langle \sigma \rangle - \beta = 0 ,
$$

两根之和与两根之积由此读出，显式式即书 Eqs. (3.86)。逐步代入数字：判别式为 $$\left( \hat{\sigma} - \langle \sigma \rangle \right)^2 + 4 \beta = 5.0^2 + 4 \times 6.0025 = 25 + 24.01 = 49.01$$，平方根为 $$7.000714$$；两根之和为 $$\hat{\sigma} + \langle \sigma \rangle = 7.55 + 2.55 = 10.1$$，于是

$$
r_+ = \frac{10.1 + 7.000714}{2} = 8.550357 , \quad r_- = \frac{10.1 - 7.000714}{2} = 1.549643 .
$$

式 (3.201) 的两个权重为

$$
\frac{r_+ - \hat{\sigma}}{r_+ - r_-} = \frac{8.550357 - 7.55}{7.000714} = \frac{1.000357}{7.000714} = 0.142894 , \quad \frac{\hat{\sigma} - r_-}{r_+ - r_-} = \frac{7.55 - 1.549643}{7.000714} = \frac{6.000357}{7.000714} = 0.857106 ,
$$

两权重之和为一。代入 $$s = L = 2$$，即 $$r_+ L = 17.100714$$ 与 $$r_- L = 3.099286$$，

$$
\langle T \rangle = 0.142894 \times e^{-17.100714} + 0.857106 \times e^{-3.099286} = 5.35 \times 10^{-9} + 0.0386395 = 0.0386395 .
$$

快指数项在远小于棒长的距离上已衰减殆尽，透射由慢指数项主导。

第三个数是二阶截断值，这里要把两层近似分开，分开正是本例的要点。第一层是截断本身。无源时两相的源相等，涨落源 $$q$$ 与交叉关联振幅 $$\alpha$$ 一并为零，见 Eq. (3.64)；自关联由 Eq. (3.62) 给出，$$\langle M (s) M (s_1) \rangle = \beta e^{- \eta \lvert s - s_1 \rvert}$$；平均截面均匀，光学深度差 $$\langle \tau \rangle - \langle \tau_1 \rangle = \langle \sigma \rangle \left( s - s_1 \right)$$。小涨落方程 Eq. (3.33) 在本构型成为

$$
\frac{d \langle \psi \rangle}{d s} + \langle \sigma \rangle \langle \psi \rangle = \beta \int_0^s d s_1 \, e^{- \bar{\sigma} \left( s - s_1 \right)} \langle \psi (s_1) \rangle ,
$$

指数核是平均截面衰减因子与关联指数因子的乘积，$$\langle \sigma \rangle + \eta = \bar{\sigma}$$。第二节引过书内的精确性结论：$$p_0 = p_1 = 1/2$$ 时高于二阶的修正带因子 $$\left( p_1 - p_0 \right)^{n-2}$$，$$n > 2$$ 的项全体为零，Eq. (3.33) 对任意涨落幅度是精确方程。此处给一个几行代数的独立验证。记右端积分为 $$I (s)$$，它满足 $$I^{\prime} = \langle \psi \rangle - \bar{\sigma} I$$；对上式求导两次消去 $$I$$，整理得

$$
\frac{d^2 \langle \psi \rangle}{d s^2} + \left( \bar{\sigma} + \langle \sigma \rangle \right) \frac{d \langle \psi \rangle}{d s} + \left( \bar{\sigma} \langle \sigma \rangle - \beta \right) \langle \psi \rangle = 0 .
$$

这个特征方程的两根之和 $$\bar{\sigma} + \langle \sigma \rangle$$ 与两根之积 $$\bar{\sigma} \langle \sigma \rangle - \beta$$，与精确特征方程在 $$\hat{\sigma} = \bar{\sigma}$$ 时逐项相同。初始条件也一致：$$\langle \psi (0) \rangle = \hat{\psi}$$；$$\langle \psi \rangle^{\prime} (0) = - \langle \sigma \rangle \hat{\psi}$$ 在这一侧来自 $$s = 0$$ 处积分为空，在精确解一侧由式 (3.201) 求导核验，$$\langle \psi \rangle^{\prime} (0) = - \left( 0.142894 \times 8.550357 + 0.857106 \times 1.549643 \right) \hat{\psi} = -2.55 \hat{\psi}$$，恰为 $$- \langle \sigma \rangle \hat{\psi}$$。同系数同初值的二阶方程解唯一，二阶截断的解与精确解重合，数值同为 $$0.0386395$$。截断层面收回比例为一，残余误差为零，$$0.0386395 - 0.0060967 = 0.0325428$$ 的缺口被全额交回。

第二层近似是把 Eq. (3.33) 化成透射显式式必经的局部化。书中做法是把 $$\langle \psi (s_1) \rangle$$ 在 $$s$$ 处作 Taylor 展开取 $$N = 0$$，以 $$\langle \psi (s) \rangle$$ 顶替积分号内的未知函数，再把积分下限延拓到 $$- \infty$$；延拓丢弃的是 $$e^{- \bar{\sigma} s}$$ 量级，本例为 $$e^{-15.1} \approx 2.7 \times 10^{-7}$$，无关紧要。做完这两步，积分化为 $$\langle \psi \rangle / \bar{\sigma}$$，方程落到 Eq. (3.38) 取 $$N = 0$$ 的形态，

$$
\frac{d \langle \psi \rangle}{d s} + \left( \langle \sigma \rangle - \frac{\beta}{\bar{\sigma}} \right) \langle \psi \rangle = 0 .
$$

数字为 $$\beta / \bar{\sigma} = 6.0025 / 7.55 = 0.795033$$，有效衰减为 $$\langle \sigma \rangle - \beta / \bar{\sigma} = 2.55 - 0.795033 = 1.754967$$，于是

$$
\langle T \rangle_2 = \exp \left( - 1.754967 \times 2 \right) = e^{-3.509934} = 0.0298989 .
$$

三个数并列：原子混合 $$0.0060967$$，精确值 $$0.0386395$$，局部化二阶截断 $$0.0298989$$。原子混合把透射低估到只及精确值的六分之一余，相对精确值低了 84.2%；局部化二阶截断收回的差为 $$0.0298989 - 0.0060967 = 0.0238022$$，占全部缺口 $$0.0325428$$ 的 73.1%；残余差 $$0.0087406$$，相对精确值仍低 22.6%。残余误差的归属要说清：截断本身无误差，精确窗口已把缺口全额交回，误差全部产生在局部化一步。量级核对与此自洽，局部化丢弃的 Taylor 首阶与保留项之比约为 $$1.754967 / 7.55 \approx 0.23$$，与 22.6% 同量级，说明本例的 $$\bar{\sigma} = 7.55$$ 相对实际衰减率 1.75 只大四倍余，短相关长度假设处在临界。

这组数字同时标出按截面差幂次排序的意义与边界。涨落在这里并不小，截面差 4.9 超过平均截面 2.55，$$\beta / \langle \sigma \rangle^2 = 6.0025 / 6.5025 = 0.92$$；即便如此，一个二阶项仍把缺口收回七成以上。精确窗口进一步说明，份额对称时二阶截断不是近似而是全阶精确，展开的失效风险集中在份额偏离一半的场合，这正是第二节转述的 Levermore 警告所指的方向。凸性结论在此有了数字坐标：第一篇例二的凸性结论指出 $$\exp \left( - \tau \right)$$ 是凸函数，系综平均透射不低于原子混合值，原子混合只可能低估透射；本例 $$0.0386395$$ 对 $$0.0060967$$，比值 6.34，统计结构在强涨落介质中不是微扰细节，而是决定平均透射量级的主效应。

例二演示第五节光学深度分布的使用，截面、份额、弦长与棒长全部沿用例一。第五节的分布公式按书中约定以 $$\sigma_0$$ 记高截面相，本例遵照约定把标签对调为 $$\sigma_0 = 5.0$$、$$\sigma_1 = 0.1$$，两相的物理内容不变，$$\langle \sigma \rangle$$、$$\beta$$、$$\eta$$、$$\bar{\sigma}$$、$$\hat{\sigma}$$ 与式 (3.201) 的数值全部照旧。光学深度随机变量 $$\tau$$ 的支持区间由两条全程不转移的实现界定，

$$
\sigma_1 L = 0.2 \leq \tau \leq \sigma_0 L = 10 .
$$

平均光学深度为

$$
\langle \tau \rangle = \langle \sigma \rangle L = 2.55 \times 2 = 5.1 ,
$$

它同时是支持区间的中点，$$\left( 0.2 + 10 \right) / 2 = 5.1$$，这是 $$p_0 = p_1$$ 的直接推论。

先手算一个累积概率，$$P \left( \tau \leq 5.1 \right) = F \left( 5.1 , 2 \right)$$。两个无量纲里程按 Eq. (3.189) 计算，分子同为 4.9 并非巧合，$$\langle \sigma \rangle L$$ 到支持区间两端的距离各为 $$\left( \langle \sigma \rangle - \sigma_1 \right) L = 4.9$$ 与 $$\left( \sigma_0 - \langle \sigma \rangle \right) L = 4.9$$，份额相等时均值到两端等距，于是

$$
u = \frac{1}{\lambda_0} \times \frac{5.1 - 0.2}{4.9} = \frac{4.9}{0.4 \times 4.9} = 2.5 , \quad v = \frac{1}{\lambda_1} \times \frac{10 - 5.1}{4.9} = \frac{4.9}{0.4 \times 4.9} = 2.5 .
$$

两个里程相等，Eq. (3.188) 中两个贝塞尔积分的上限同为 $$\left( u v \right)^{1/2} = 2.5$$，被积函数只差把 $$x^2 / u$$ 换成 $$x^2 / v$$，此刻相等，两个积分是同一个数，记为 $$J$$；再记 $$E = e^{-2.5} \left( 1 + 2 J \right)$$，Eq. (3.188) 收拢为

$$
F \left( 5.1 , 2 \right) = p_0 \left( 1 - E \right) + p_1 E = p_0 + \left( p_1 - p_0 \right) E = \frac{1}{2} .
$$

$$p_1 = p_0$$ 使含 $$J$$ 的项整体消失，这个累积概率不必算出贝塞尔积分就能定死。均值、支持区间中点与中位数三点在 $$5.1$$ 处重合；两端各挂一份不转移实现的原子质量，每份 $$p_i e^{- L / \lambda_i} = 0.5 \times e^{-5} = 0.0033690$$，位于 $$\tau = 0.2$$ 与 $$\tau = 10$$ 两个端点，不进入中点的取值。

最后算 $$e^{-\tau}$$ 的系综平均并核对。按 Eq. (3.190)，平均透射是 $$e^{-\tau}$$ 对分布 $$f \left( \tau , L \right)$$ 的平均。解析侧的一致性由第五节的推导链保证：从 Eq. (3.190) 出发经 Eqs. (3.191)、(3.193)、(3.200) 到 Eq. (3.201) 是一串等价变形，例一的两指数解就是这个系综平均的解析形式。数值侧独立核对一次：用 Eq. (3.188) 的累积分布按 Eq. (3.191) 做数值积分，给出 $$0.03863955$$，与例一两指数解在全部写出的位数上一致，自洽核对通过。这条核对是本例的点睛之笔：主方程、平滑法级数求和、分布平均三条来路，在同一组参数下给出的确实是同一个数。

分布两端的原子质量对平均透射的贡献可以顺手算出。全程留在低截面相的实现概率为 $$0.0033690$$，每条实现的透射为 $$e^{-0.2} = 0.818731$$，贡献 $$0.0033690 \times 0.818731 = 0.0027583$$，占总值的 7.1%；全程留在高截面相的实现每条透射仅 $$e^{-10} = 4.54 \times 10^{-5}$$，贡献 $$0.0033690 \times 4.54 \times 10^{-5} \approx 1.5 \times 10^{-7}$$，完全可忽略；其余 $$0.0358811$$ 来自在两相间往复穿越的实现。强吸收相中的滞留对平均透射几乎没有贡献，均值由往复穿越的路径集体给出，这正是系综平均与单条实现直觉的差别所在。

两个算例合起来说了同一件事：第二节按截面差幂次排出的级数、第三节的主方程、第五节的分布平均，三套推导处理同一个无散射马尔可夫棒时输出严格一致的数，差别只在各自近似的适用窗口与计算代价。二阶截断在份额对称时严格精确，实际使用中的误差来自把它化成显式式的局部化一步；光学深度分布把平均透射化成一维积分，统计结构一目了然。

## 七、本篇收束与下一篇预告

本章在闭合问题上的答案至此完整。第一篇留下的交叉关联项，在无散射加马尔可夫统计的设定下有两条闭合路线，分工与代价各在一端。平滑法把闭合项按截面差的幂次排成级联级数，零阶即原子混合，一阶恒为零，修正从平方阶起步，实用形态停在二阶截断；方程保留非随机输运的全部解法，代价是小涨落假设与入射必须非随机，份额对称时截断严格精确，涨落不小则需提防非物理结果，实际误差集中在把非局部积分化为局部方程的局部化一步。主方程路线不做任何展开，Liouville 方程把马尔可夫随机性原样搬进方程，各阶矩逐阶有方程，闭合问题从根上消失；精确不以近似为代价，代价转移到无限维，平均强度本身由两条常微分方程决定，完整的统计描述需要无穷阶矩。无限维的落地靠后两节：简化模型把精确解压缩进有效截面与有效源，平均方程回到与非随机输运完全相同的形态；光学深度分布显式可解，平均透射化为对分布的一次积分。三条来路在同一组参数下给出同一个数，例二的核对是这份答案的收尾手续。

就系列位置而言一句话可以说尽：第一篇留下交叉关联闭合问题，第二篇备好马尔可夫统计，本篇在无散射设定下把两份准备合拢并处理完毕，产出的精确解、闭合方程组、有效量与光学深度分布，构成第四篇含散射问题的全部输入。

下一篇进入原书第 4 章，含散射的马尔可夫混合。第三节末尾已转述书中明言，一旦计入散射相互作用，两种方法都不能再给出精确表述，书中转而经营三个方向：一般近似模型以 Levermore-Pomraning 类模型为代表，在散射环境下给出平均强度的普遍近似描述；渐近方法在短相关长度极限下工作，给出原子混合在渐近意义下精确的数学证明；重整化输运方程把散射核纳入有效量的框架，让非随机方程的解法继续可用。第五节的光学深度分布与第四节的有效量构造将在那里被直接取用。

留给读者的接口收拢成一句话：主方程重排得到的 Eqs. (3.123) 与 (3.129) 与平滑法的 Levermore 闭合 Eq. (3.92) 完全相同，分布平均的落点 Eq. (3.201) 与第二节级数求和的 Eq. (3.85) 在无源情形是同一解析式，淬火解 Eq. (2.7) 对分布平均与退火的主方程描述殊途同归，第一节记号清点预告的有效截面与有效源在第四节兑现，这四处呼应互相印证，值得读者逐一复核。
