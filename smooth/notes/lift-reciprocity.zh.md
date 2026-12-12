# A　两列的完整卷积、变模互反与可先付清的范围

> [本线工具目录](../README.md) · 2026-12-12 数学工作稿。原有试验和状态说明按当时范围阅读，引用外部定理时仍需核对假设。

接放大稿和独审第三、四节。保留原题一的绝对值、共同的硬区间 $I\subset[C,2C]$、所有指定 $t$ 和固定的 $W,d_1,d_2,d_3$。用单列稿的两套上下夹逼分别做下文，逐行复相位仍可任取。这里只研究未决双大素数行。以下有两种**分别成立**的局部剔除和一项对直接套用双线估计的障碍。两种剔除分属 Fourier 变换的两端，不能顺次在两端都删后仍调用原恒等式。未得到全体行所需的节省。

## 1　还原同一个卷积

固定 $a=AP,b=BR,\ A,B<X^{.009}$，不同素数 $P\sim U,R\sim V$ 均大于 $X^{.326}$，仍有 $U\le X^{.335}/A,V\le X^{.335}/B$。设

$$
 l=[A,B]P_Wd_1d_2,\quad J=l d_3,\quad q=lPR,\quad q_*=lUV,\quad Y=X/(Cd_3).
$$

固定 $t\bmod l$ 后按 $t\equiv1\bmod P,\ t\equiv-1\bmod R$ 提升。沿用同一 $F(c/C),G(y/Y)$，实值，$F$ 支撑在 $[1/2,3]$，变换取负号。固定正或负一档 $H\le |h|<2H,\ H\ll(q_*/Y)X^{.0021}$，记

$$
 \rho=\min(1,HY/q_*),\qquad D=Hq_*/C,\qquad
 A_R(h)=\gamma_{PR}\sqrt{q_*/q}\frac{HY}{q\rho}\widehat G(hY/q).
$$

不支持的行取零，$|\gamma_{PR}|\le1$，且 $|A_R(h)|\ll 1$。$A_R$ 仍依赖 $P$。用 $m=hn$ **带符号**，合回 $n$ 的各档。令

$$
 L_{hn}(P,R)=\sum_{y\bmod l}^{*}
       e_l((hy+n t\bar d_3\bar y)\overline{PR}),\quad
 G_{P,R}(z)=
 \sum_{\substack{h,\ n\in\mathbb Z\\hn\equiv zR^2\bmod P}}
 A_R(h)\widehat F(nC/q)\frac{L_{hn}(P,R)}{\sqrt l}
 {\rm Kl}(-hn\overline{lJP^2};R).
$$

这里 $e_m(x)=e^{2\pi i x/m}$，${\rm Kl}(x;m)=m^{-1/2}S(1,x;m)$。

取 $L=X^{.025}$，$i,j$ 走 $(L,2L]$ 间的素数，共 $M=X^{.025+o(1)}$ 枚。令

$$
 \Xi=\sum_{\substack{P,R_1,R_2,i,j\\i\ne j,\ iR_2-jR_1=uP}}\ \sum_{z\bmod P}
       G_{P,R_1}(z)\overline{G_{P,R_2}(z)}.                         \tag{1}
$$

每组 $i,j,R_1,R_2$ 的 $P$ 至多一个，$R_1\ne R_2,\ 0<|u|\ll LV/U$。放大稿的换元 $i\bar R\bmod P$ 和 Cauchy 给出足够条件

$$
                  \Re\Xi\ll X^{-.009+o(1)}M^2 V^2D.                \tag{2}
$$

具体地，单列稿 (3) 的非零 $n$ 截到 $|n|\ll(q_*/C)X^{.0021}$，两端的 $h,n$ 都小于大素数，模 $P$ 因子为 ${\rm Kl}(v\bar l z;P)$。在 $z\ne0$ 合入两符号，尾部任意阶小。可以在放大前补入非负的 $z=0$ 整列平方。这样恰可用上面 $n\in\mathbb Z$ 的定义。这里没有在 $v=n=0$ 误用标准化的模 $P$ 公式，原 $n=0$ 仍按单列稿单独估。补入列的 $G_{P,R}(0)\ll X^{o(1)}H/\sqrt V$，由 ${\rm Kl}(0;R)=-1/\sqrt R$ 及 $\sum_h(h,l)^{1/2}\ll H X^{o(1)}$ 得到，故 (1) 中 $z=0$ 的费用也可忽略。$i=j$ 由放大稿 (1) 对各 $n$ 档用三角及 $B_N^2(4HN)\ll D$ 给出相对 $X^{-.016+o(1)}$ 的开销。式 (1) 回到单列稿平方和时的乘数至多 $2U C^2\rho^2/(M^2q_*)$，再按行列式稿 (3)开方乘 $O(U/H)$。所以 (2) 足以让本部分回到原绝对和的费用为 $X^{.998+o(1)}$。

## 2　先在 $m$ 侧可删的部分

去掉上面可忽略的 $z=0$ 和尾部。共同 $z$ 等价于

$$
                 j^2 m_1-i^2 m_2=dP,\qquad m_\nu=h_\nu n_\nu .
$$

即使两边 $n$ 的档和符号不同，也可无条件付清下列部分

* $d=0$；
* $(m_1,m_2)\ge X^{.015}$；
* $i\mid m_1$ 或 $j\mid m_2$。

这里界的是 (1) 中对应项的绝对值和。对两边分别取 $|n_\nu|\sim N_\nu$，置

$$
 D_\nu=\max(D,4HN_\nu),\qquad B_\nu=(1+N_\nu C/q_*)^{-1}.
$$

则 $B_\nu D_\nu\ll D,\ D_\nu\ll_W X^{.3462},\ D_\nu\gg X^{.232}$。每个非零 $m_\nu$ 的所有分解的权绝对值和由除数界和小模 Weil 界控制为 $X^{o(1)}B_\nu(m_\nu,l)^{1/2}$。大模归一化因子有界。以下 $D_+,D_-$ 分别为二者最大、最小。$d=0$ 时 $(m_1,m_2)=(i^2w,j^2w)$，每行对 $w\ne0$ 的费用至多 $X^{o(1)} B_1B_2 D_-/L^2$，因 $i,j>l$。

设 $d\ne0$，若 $g\mid(m_1,m_2)$，则 $g\mid d$，因 $P\nmid m_1m_2$。必有 $g\le |d|\ll L^2D_+/U\ll_W X^{.0702}$。除以 $g$ 后，非零 $d/g$ 至多 $O(L^2D_+/(Ug))$ 种。每个值的整数解 $(m_1/g,m_2/g)$ 沿 $(i^2,j^2)$ 平移，参数落在长 $O(D_-/(gL^2))$ 的区间。这个上界尺度大于 $l$，因为 $.232-.0702-.05>.019$。每坐标沿参数模 $l$ 置换，用完整周期和 Cauchy，每条线的两个根号公因子权之和至多

$$
 X^{o(1)}(g,l)\frac{D_-}{gL^2}.
$$

确实 $(gt,l)\le(g,l)(t,l)$，一周期内 $\sum_{t\bmod l}(t,l)\le l\tau(l)$。再用
$\sum_{g\ge G}(g,l)/g^2\ll X^{o(1)}/G$，由按 $e\mid l,e\mid g$ 求和即得。故 $G=X^{.015}$ 时，全部相关项至多

$$
               X^{o(1)}M^2V^2\frac{D^2}{UG}.                         \tag{3}
$$

若 $i\mid m_1$ 或 $j\mid m_2$，则 $i\mid d$ 或 $j\mid d$。直接数非零 $d$ 并按 $g=1$ 数每条线，得 (3) 中 $G=L$ 的界。各档合并只损对数。对 (3) 用第一节的乘数开方，原和每档费用至多
$X^{o(1)}UV\rho\sqrt{q_*/G}$。由 $q_*\ll_W X^{.671}$，求和 $A,B$ 后分别为 $X^{.998+o(1)}$ 和 $X^{.993+o(1)}$。这是按原误差折算的界，未把 (3) 逐档强称为 (2)。

## 3　保留全部 $m=hn$ 的双 Poisson 恒等式

此节回到**完整**的 (1)。固定 $P,R_1,R_2,i,j,u,h_1,h_2$，记 $Q=R_1R_2,\ q_\nu=lPR_\nu$，

$$
 x=(jR_2m_1-iR_1m_2)/P,\qquad \kappa=-u\overline{ij lJ}\bmod Q.
$$

共同 $z$ 正好等价于 $x\in\mathbb Z$。两大模实 Kloosterman 和的乘积为 ${\rm Kl}(\kappa x;Q)$，由放大稿 (4) 的 CRT 计算，直接取带符号的 $m$。此式对 $d=0$ 和非单位 $x$ 也成立。展开并提升到 $a\bmod PQ$，所得核是

$$
 \frac{1}{P\sqrt Q}\sum_{\substack{a\bmod PQ\\(a,Q)=1}}
       e_Q(\kappa\bar a)\,
       e_{PR_1}(a j h_1n_1)e_{PR_2}(-a i h_2 n_2).                  \tag{4}
$$

若共同 $z$ 条件不成立，每个 $a\bmod Q$ 的 $P$ 个提升相加为零。条件成立时正好得到 $e_Q(ax)$。

对 $y_\nu\bmod l$ 为单位，写 $\alpha_\nu=t\bar d_3\bar y_\nu\overline{PR_\nu}\bmod l$。利用
$\sum_n\widehat F(nC/q)e_q(nb)=(q/C)\sum_{c\equiv b\ (q)}F(c/C)$
及第二列的共轭式，得到

$$
 c_1\equiv la jh_1+\alpha_1 PR_1\bmod q_1,\qquad
 c_2\equiv la ih_2+\alpha_2 PR_2\bmod q_2 .
$$

因此给定 $c_1,c_2$ 恰有一个合法 $a\bmod PQ$ 当且仅当

$$
 \begin{gathered}
 c_\nu y_\nu\equiv t\bar d_3\bmod l,\quad (c_\nu,R_\nu)=1,\qquad
                 i h_2 c_1-j h_1 c_2=kP,\quad k\in\mathbb Z.
 \end{gathered}                                                       \tag{5}
$$

尤其不可补上 $(c_\nu,P)=1$，因为 (4) 允许 $a=0\bmod P$。令

$$
 v=\frac{i^2R_2 h_2 c_1-j^2R_1 h_1 c_2}{P}
     =iu h_2 c_1+j R_1k=ju h_1 c_2+i R_2k.
$$

模 $Q$ 有 $v\equiv uij l h_1h_2 a$，故 $(v,Q)=1$ 且 $v\ne0$。于是固定上述行和 $h_1,h_2$ 后，(1) 相应的内和**恰等于**

$$
 \begin{aligned}
 & A_{R_1}(h_1)\overline{A_{R_2}(h_2)}
       \frac{q_1q_2}{l P\sqrt Q\,C^2}
 \sum_{y_1,y_2\bmod l}^{*}e_l(h_1y_1\overline{PR_1}-h_2y_2\overline{PR_2})\\[-2pt]
 &\qquad{}\times\sum_{c_1,c_2\ {\rm satisfying}\ (5)}
       F(c_1/C)F(c_2/C)\, e_Q(-u^2h_1h_2\overline{Jv}).             \tag{6}
 \end{aligned}
$$

最后一个相位精确互反为

$$
    e_{J|v|}\!\left(\operatorname{sgn}(v)u^2 h_1h_2\bar Q\right)
         e\!\left(-\frac{u^2 h_1h_2}{QJv}\right).                   \tag{7}
$$

第二因子保留。这里 $Q$ 与 $J|v|$ 一同变动，$v$ 仍受 (5) 和同一 $I$ 的夹逼权约束。

## 4　变模侧可以绝对估计的段

对 (6) 固定 $k$，再固定 $h_1,h_2$，(5) 中整数对至多

$$
          1+O\!\left(\frac{C}{LH}(ih_2,jh_1)\right).
$$

因 $C\gg LH$ 可吸收 1。每个 $c_\nu$ 的 $y_\nu$ 选择至多 $(t,l)\le P_W$。且

$$
 \sum_{h_1,h_2\sim H}(ih_2,jh_1)\ll X^{o(1)}H^2.
$$

证明时写 $|h_\nu|=g b_\nu$，$(b_1,b_2)=1$，则公因子为 $g(i,b_1)(j,b_2)$。对固定 $g$，丢掉互素后上界 $O(g(H/g)^2)$，因为 $\sum_{b\le T}(i,b)\le2T$。故每个 $k$ 的总个数至多 $X^{o(1)}CH/L$。乘 (6) 的前因子 $O(q_*/C^2)$，再合并各行，得到

$$
 \boxed{\displaystyle
   \sum_{|k|\le X^{.016}}\big|\text{(6) 的各个被加项}\big|
      \ll X^{-.009+o(1)}M^2 V^2 D .}                                \tag{8}
$$

回到原和，费用至多 $X^{.998+o(1)}$。同证允许每行预先选定任意 $O(X^{.016})$ 个 $k$，但不得随 $h_1,h_2$ 重新扩大个数。一般 $|k|\ll LHC/U$，故 (8) 未覆盖长段。

## 5　逐频率套双线变模平均的具体障碍

用 (7)，固定非零带符号频率 $b=\operatorname{sgn}(v)u^2h_1h_2$，把其余权连同第二相位全部汇成矩阵 $B_{Q,z}$，此节 $z=J|v|$。变模和为
$\sum_{(Q,z)=1}B_{Q,z}e_z(b\bar Q)$。每个 $b$ 的 $u,h_1,h_2$ 至多 $X^{o(1)}$ 种。给定这三者，先选 $P,R_1,j$，再由 $iR_2=jR_1+uP\ne0$ 分解，行数至多 $X^{o(1)}UVL$。每行给定 $c_1$，由 (5) 唯一确定 $c_2\bmod P$，故共有 $O(C^2/U)$ 对。即使让所有 $i,j$ 一起参与平均，仍有

$$
       \#\operatorname{supp} B\ \le X^{o(1)}VL C^2.                 \tag{9}
$$

又 $Q\asymp V^2,\ z\ll J L^2VHC/U\ll_W X^{.592},\ |b|\ll X^{.256}$。

对照 [Pascadi，arXiv:2611.34917v1，定理 1.1](https://arxiv.org/html/2611.34917v1#S1) 的数值上界 $N^{11/12+o(1)}\|\alpha\|_2\|\beta\|_2$，其频率范围 $0<|b|\ll N^{4/3}$ 足够。考虑以下**特定**用法。将互素点上的 $B$ 写成若干 $\alpha_Q\beta_z$ 之和，各项用上述显示界，再三角相加。所有有用的项均须容纳 $Q\asymp V^2$，故 $N\gg V^2$。互素掩码只缩小 Frobenius 范数。忽略次幂因子，这套预算至少为

$$
 \begin{aligned}
 V^{11/6}\sum\|\alpha\|_2\|\beta\|_2
 &\ge V^{11/6}\|B\|_{\rm F}\\
 &\ge X^{-o(1)}\frac{V^{4/3}}{\sqrt L\, C}\sum_{Q,z}|B_{Q,z}|
 \ \gg X^{13/6000-o(1)}\sum_{Q,z}|B_{Q,z}|.
 \end{aligned}                                                       \tag{10}
$$

最后一步用 $4(.326)/3-.025/2-.42=13/6000$。所以即使在合并同一 $(Q,z)$ 之后，逐频率直接分离并套这个上界也劣于对已合并的矩阵取绝对值。这种比较不排除在汇成 $B$ 时已发生抵消，或用不等长估计、联合频率及系数结构得到节省。

同文定理 1.2 若把 $b$ **直接**作为第三变量，取自然 $N\asymp V^2$，所需 $|b|\ll N^{1/14}$ 已迫使 $H\ll V^{1/14}\ll X^{.024}$。此时 $q_*/Y\gg_W X^{.048}$，单列稿 (1) 的 $\rho$ 已足够，因为回代时相对最坏尺度另有因子 $(HY/q_*)^{1/2}\ll X^{-.012}$。此处未把带额外乘数、其余参数区间或其他多线性定理一并否定。

**剩余检验。** 在 (6) 中只取 $|k|>X^{.016}$，要求总和的实部满足 (2)，即足以接回该族的原绝对误差。另一选择是在 (1) 删去第二节各项后估其余。两者都保留真实行权。单靠 (8) 或 (10) 还不能推出该族全解，亦不推出三连精确密度。

## 6　小例反查

内存枚举 $i,j$ 为 $5,7$ 两种排列，$P,R_1,R_2$ 在 $17,19,23,29,31$ 中互异，得四个合法行。取 $l=4,d_3=3,t=1,\ C=23,\ 12\le c_\nu\le69,\ y_\nu\in\{1,3\}$，以及 $(h_1,h_2)=(1,2),(2,3),(-1,-2),(-3,-1)$。一边直接枚举 (4) 的全部提升，另一边枚举 (5) 的整数对，比对双向唯一性。共 665 项相符，含 64 项 $P\mid a$、268 项 $v<0$、4 项 $k=0$。逐项以整数同余和精确分数核对 $v$ 的单位性及 (7) 的正负号，均通过。本例仅测局部代数，不代替解析估计或形式证明。
