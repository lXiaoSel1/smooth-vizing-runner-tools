# 7　同一套记号和要证明的 69 行

> [本线工具目录](../README.md) · 2026-12-12 数学工作稿。原有试验和状态说明按当时范围阅读，引用外部定理时仍需核对假设。

目标是对每对非空有限简单无向图证明

$$
\gamma(G\square H)>\tfrac{1401}{2000}\gamma(G)\gamma(H).
$$

这是 [Wu–Peng v1.1.0，定理 1.1](https://zenodo.org/records/25073823) 的下界。下面给一条删减后的证明路线，仍需逐题形式化。图论输入和有限有理数证书分开复核。原文 PDF · 固定原文源码 · 题卡 · [精确复算](finite.zh.md)

## 一　量词和单位

所有断言都对任意这样的 $G,H$ 及**同一个**积图支配集 $D$ 成立，除非行内另加假设。闭邻域、打包、任意中心覆盖子集用[基础稿](plan.zh.md)的定义。为对齐原文，本节以 $k,l,u,v$ 代替前六族的 $g,h,p,q$。本节的 $p,q$ 是比值，不能混用。令

$$
 k=\gamma(G),\ l=\gamma(H),\ u=\rho(G),\ v=\rho(H),\
 n=kl,\ M=|D|,\ d=M/n,\ p=u/k,\ q=v/l,\ w=pq,\ t=3d-2,
 \quad\mathcal B_H=t+p-q,\quad\mathcal B_G=t+q-p .
$$

$i$-受限集指与图中每个闭邻域最多相交 $i$ 点的集合。$x_h=|A_h|$ 为第 $h$ 列的点数，$A_h=\{g:(g,h)\in D\}$，$y_g=|T_g|$，$T_g=\{h:(g,h)\in D\}$ 按行。集合上的 $x,y$ 指求和。$U_h=V(G)\setminus N_G[A_h]$，$b_h=x(N_H(h))$ 用开邻域。令

$$
 \delta_G(U)=|U|+u-2\gamma_G(U),\quad E_h=x(N_H[h])-k,\quad
 J_h=x_h+x(N_H[h])-(2k-u).
$$

星号 $U_g^*,E_g^*,J_g^*$ 表示换向，$S_g^*=E_g^*+J_g^*$。下文每个方向式都包括同时交换 $G,H$，$k,l$，$u,v$，$p,q$ 的转置。$w$ 不变，$M_{\alpha\beta}$ 转置。

## 二　任意中心与最大打包

取 $P\subseteq V(H)$，$r=|P|,\ B=N_H[P]\setminus P,\ W=V(H)\setminus N_H[P]$。令 $s=\gamma_H(W),\ \Delta=r+s-l$。用 1.1 的任意最小覆盖把 $W$ 分为 $\pi_1,\ldots,\pi_s$。令

$$
 X_i=\bigcup_{h\in\pi_i}A_h,\ F_i=V(G)\setminus N_G[X_i].
$$

行 $g$ 落在 $P,B,W$ 的点数记为 $a_g,b_g,w_g$，别与列的 $b_h$ 混淆。置

$$
 m_g=\#\{i:g\in F_i\},\quad c_g=\#\{i:g\in X_i\},\quad
 K_g=y_g-a_g-m_g,\quad L_g=w_g-c_g .
$$

$K,L$ 是全行求和，$E,J$ 在 $P$ 上求和，$V=\sum_i\delta_G(F_i)$，
$\omega=\sum_h(|P\cap N_H[h]|-1)_+x_h$。行替换后需要的恒等式为

$$
 3M-rk-l(2k-u)=E+J-2\omega+(2k-u)\Delta+K+2L+V+
       2\sum_i(|X_i|+\gamma_G(F_i)-k).\tag{A}
$$

再固定两侧各一个最大打包 $P_G,P_H$。$P=P_H$ 时使用下标 $H$，如 $W_H,\Delta_H$。把 $(E,J,K,L,V)$ 各除以 $n$ 得 $(e_H,j_H,k_H,\ell_H,d_H)$，令 $\eta_H=\Delta_H/l$。所需预算为

$$
 e_H+j_H+k_H+2\ell_H+d_H+(2-p)\eta_H\le\mathcal B_H .\tag{B}
$$

另一方向照此转置。这里 $d_H$ 是归一后的覆盖缺额，$d$ 是整个支配集的点数比。

## 三　选出相邻行不干扰的打包

记 $\xi_h=x(N_H[h])-|\bigcup_{h'\in N_H[h]}A_{h'}|$。对每个 $h\in P_H$，按 7.5 选打包 $R_h\subseteq U_h$，随后所有式子用相同选择。置

$$
 \xi_H=\sum_h\xi_h/n,\quad z_H=\sum_h(u-|R_h|)/n,\quad
 t_g=\#\{h:g\in R_h\},\quad \tau_g=(t_g-\Delta_H)_+,\quad t_g^0=t_g-\tau_g .
$$

这里两项求和及计数的 $h$ 都限于 $P_H$。令 $V_P^G=P_G,V_B^G=B_G,V_W^G=W_G$，另一侧同理。对 $\alpha,\beta\in\{P,B,W\}$，取

$$
 M_{\alpha\beta}=|D\cap(V_\alpha^G\times V_\beta^H)|/n,\qquad
 (k_{H\alpha},\ell_{H\alpha},T_{H\alpha},I_{H\alpha})
   =n^{-1}\sum_{g\in V_\alpha^G}(K_g,L_g,t_g,\tau_g).
$$

$I_H=\sum_\alpha I_{H\alpha}$。用

$$
 \mu_H=n^{-1}\sum_{h\in P_H}(b_h-|U_h|),\qquad
 j_{0H}=(nl)^{-1}\sum_g t_g^0 S_g^*,\qquad
 j_{1H}=(nl)^{-1}\sum_g\tau_g S_g^* .
$$

两项 $j_{0H},j_{1H}$ 对应原文的 $\mathrm{ej}_{0H},\mathrm{ej}_{1H}$。不用 $I_y$，在原 60 维坐标索引 51、54 放零。其余坐标依原文第 18 页表格的顺序。**不存在每条不等式各选一个不同 $D$ 或不同 $R_h$ 的自由。**

## 四　有限区间上的局部常数

令 $R_d(x)=(d-x)/(1-x)$，只在 $x<1$ 使用。$L_q$ 是 $G$ 中所有 2-受限集大小除以 $k$ 的统一上界，$L_p$ 对应 $H$ 除以 $l$。在 $H$ 方向，7.6 输出 $E_g^*+cy_g\ge\sigma l$ 的四对

$$
 (1,1-q),\quad(2,2-\tfrac32 q-\tfrac12 L_p),\quad
 \left(r-1,r-1-\tfrac r2q-\tfrac r6 L_p-rR_d(p)\sum_{j=4}^{r}1/j\right),\ r=4,5.\tag{C}
$$

7.7 对 $G$ 中 2-受限集 $S$、$1/2\le\theta\le1$ 给

$$
 (t+q)n\ge\theta(q-\theta)|S|l+
 \theta(2-\theta)\sum_{g\in S}E_g^*+
 [\theta+\min(\theta^2,2(1-\theta)^2)]\sum_{g\in S}y_g .          \tag{D}
$$

以下进入 $d=1401/2000$、$q\le p$ 的支配集。令 $a=251/500$，叶盒 $R=[p_0,p_1]\times[q_0,q_1]\subseteq[0,a]^2$。先置

$$
 L_q=\min\{4(t+q_1)/(2-q_1),\,2R_d(q_0)\}
$$

及其转置。每轮把 $q_1,p_0,L_p$ 代入 (C) 的 $q,p,L_p$，取正右端得到方向 $H$ 的列表。取 $\theta=7/12$，对 $c>1$ 置

$$
 w_2=\frac7{72(c-1)},\quad w_1=\frac{119}{144}-w_2,\qquad
 D(x)=\theta(x-\theta)+w_1(1-x)+w_2\sigma.
$$

只在两权非负、$D(q_0),D(q_1)>0$ 时，用 $\max_{i=0,1}(t+q_i)/D(q_i)$ 与原 $L_q$ 取小。**两方向先用旧值生成两份列表，再更新。执行两轮，然后重算列表。** 用最后一轮的值约束

$$
 (1-q+\eta_H)L_q\ge d-q+w+e_H-j_H-k_H-3d_H.                     \tag{E}
$$

数值上所有 97 个证明盒两边各得四对，每个还会生成第二对，详见下一节。

## 五　删减后真正被使用的图论式

下表用论文一基行号。每一组可以证明对称的完整等式，验证器只要求最后一份证书的 69 个行号。同一行在各盒的系数随端点变化。没有删除推导其他行时仍需的中间事实。

| 行 | 所需结论 |
|---|---|
| 1–11 | 盒端点、顺序及 $w=pq$ 的四个角不等式，用 $(p-p_i)(q-q_j)$ 的符号。剪枝还要 $p-q\le t,\ p+q-pq\le d$ |
| 12–31 | $k_{H*}=k_H,\ \ell_{H*}=\ell_H$，星表示求和。$(M_{*P},M_{*B},M_{*W})=(q-w-e_H+j_H,w+2e_H-j_H,d-q-e_H)$ |
| 49–52 | (B) 与 $z_H+\xi_H\le j_H$ |
| 53–74 | $\sum_\alpha T_{H\alpha}=w-z_H,\ I_{H\alpha}\le T_{H\alpha},\ I_{H\alpha}\le k_{H\alpha},\ T_{H\alpha}\le M_{\alpha B}$ |
| 77–80 | $M_{PP}+T_{HP}+T_{HB}\le w,\quad M_{PP}+M_{PB}-\xi_H+T_{HB}\le w$ |
| 82–88 中的 82、83、85、86、87、88 | $\mu_H\le e_H,j_H$，且 $M_{PP}+M_{PB}+M_{BP}-w\le\mu_H+\xi_G$ |
| 90、91 | $j_{0H}+j_{1H}\le z_H+q\mathcal B_G$ |
| 94–141 中的 12 行 | 下述两条 (F)，仅使用每个原局部对的第二种变换 |
| 142、143 | $M_{PB}+2M_{PW}-k_{HP}-\ell_{HP}\le p-w+p\eta_H$ |
| 148–151 | 两条 (G) 以及转置 |
| 154、155 | (E) |

(C) 最终列表每对取 $c_*=2c-1$，$s_*=2\sigma-1+q_0$。由 $J_g^*=E_g^*+y_g-(1-q)l$ 知 $S_g^*+c_* y_g\ge s_* l$。令 $W_G'=d+t+q-p(2-q)$，与顶点集 $W_G$ 不同。当 $s_*>0,c_*\ge0$ 时，只需

$$
 \begin{aligned}
 s_*(w-z_H-I_H)&\le j_{0H}+c_* d\eta_H,\\
 s_*(T_{HB}+T_{HW}-I_{HB}-I_{HW})&\le j_{0H}+c_* W_G'\eta_H .
 \end{aligned}                                                  \tag{F}
$$

令 $X=M_{BW}-\ell_{HB}+M_{WW}-\ell_{HW}$，$F=M_{WB}+M_{WW}-k_{HW}$。对 $(a',b',C(p))=(1,1,1-p),(2,1,2-3p)$ 需要

$$
 a'X+b'F\ge (1-q)C(p)+C(p)\eta_H+a'(1-q)\eta_G.                 \tag{G}
$$

## 六　转成有理线性约束

在每个盒中把 $w$ 保留作共同变量。第 49、50 行把左侧 $2-p$ 减到 $2-p_1$。第 90、91 行右边 $q\mathcal B_G=tq+q^2-w$，把 $q^2$ 换成 $(q_0+q_1)q-q_0q_1$。在 (F) 中把 $W_G'$ 换成 $d+t+q_1-p_0(2-q_1)$。第 142、143 行右侧 $p\eta_H$ 用 $p_1\eta_H$ 上放。在 (G) 中仅把两项乘 $\eta$ 的系数降到 $C(p_1)$ 与 $a'(1-q_1)$，把 $(1-q)C(p)$ 的乘积用 $w$ 精确写开。在 (E) 中保留整个常数 $L_q$。两方向同步。所有不等式整理成 $r\cdot x+c\le0,\ x\ge0$。

一条叶证书只需非负整数权，使合并的 60 个变量系数均非负、常数严格为正，故不可能有解。区间与排除节点按原文第 19 页，根为 $[0,251/500]^2$。每个切口严格内置，左右都包含公共端点。仅准在 $q_0>p_1$、$p_0-q_1>t$、$p_0+q_0-p_0q_0>d$ 之一成立时排除整盒。25 个排除节点、97 个有理矛盾节点覆盖整个根盒。

**为什么可以不做原文第 5 节的两个附加下界。** 一旦本路线和预留计数成立，就有 $d>0.7005>137/200$，另有 $d\ge p+q-pq$。若 $w\le 7/30$，$2/3+(29/200)w\le 0.7005$。若 $w\ge 7/30$，令 $r=\sqrt w$，凹函数 $2r-(229/200)r^2$ 在 $[\sqrt{7/30},1]$ 的两端都大于 $2/3$，由 $p+q\ge2r$ 得 $d\ge2/3+(29/200)pq$。两个独立输出可以从同一组合得到，不再单独派发它们的长证明。
