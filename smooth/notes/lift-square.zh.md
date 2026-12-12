# A　用两个二次积上的非负计数替代自选最小素因子

> [本线工具目录](../README.md) · 2026-12-12 数学工作稿。原有试验和状态说明按当时范围阅读，引用外部定理时仍需核对假设。

沿用合模稿、粗数稿和方向平均稿中的真实位置。针对固定的

$$
 I,J\subset(.5,.501],\qquad K=(\gamma,\gamma']\subset(.999,1],
 \quad 0<\delta<\eta<.045 ,
$$

本稿把低档四位置检验换成一个单侧计数。两枚素数在同一普通前缀上独立取值，排除相等，全部算术行权由该档以外的素因子确定。新的两处为 $M+hT,M+kT$，满足 $T\nmid M$。本文能证明该计数的下界及两个单边分布，尚缺上界。即使补上上界，仍要另控高档。

## 1　非负计数与结论

写 $N=\lfloor X\rfloor-1,\ U=N+t_3,\ h=t_1-t_3,\ k=t_2-t_3$，其中 $t_1,t_2,t_3$ 为 $-1,0,1$ 的一个排列。令 $x=\int_I du/u,\ y=\int_J du/u,\ v_x=x(1-x),\ v_y=y(1-y)$。取 $Q=2^j X^\delta\le X^\eta,\ j\ge0$，记 $\Pi_Q$ 为 $[Q,2Q)$ 内全体素数的积。对每个整数 $a\ge\sqrt X$ 取

$$
 \begin{split}
 w_Q(a)&=1_{(a,\Pi_Q)=1}
   \#\{e\mid a:\ X^{1-\gamma'}\le e\le X^{1-\gamma},
                                 \ P^-(a/e)\ge 2Q\},\\
 \mathcal H_Q(a)&=\{q\ {\rm prime}: Q\le q<2Q,\ aq\le U\},
 \qquad H=|\mathcal H_Q(a)|.
 \end{split}
$$

$P^-(1)=+\infty$。这里 $w_Q(a)\ll_\delta1$，因为 $a/e$ 由至多 $1/\delta$ 个带重数的大素因子选出，空行不计。对任意关于 $a,Q,q,r$ 的权记

$$
  [D]=\frac1X\sum_{Q,a:H>0}\frac{w_Q(a)}{H}
               \sum_{\substack{q,r\in\mathcal H_Q(a)\\q\ne r}}D .
$$

定义

$$
 M=a^2qr-hk,\qquad T=a(q+r)+h+k,\qquad
 G=\omega_I(M+hT),\qquad G'=\omega_J(M+kT),
$$

其中 $\omega_I$ 只数 $\log p/\log X\in I$ 的不同素因子。令 $U_x(0)=x,\ U_x(1)=0,\ U_x(2)=1-x$，$U_y$ 同理。主质量是明确的有限和

$$
 \mathfrak m=\sum_{j=2}^{\lfloor1/\delta\rfloor}\frac1{j!}
   \int_{\substack{u_i\ge\delta,\ \min_i u_i\le\eta\\
                         \gamma<\sum_i u_i\le\gamma'}}
                    \prod_{i=1}^j\frac{du_i}{u_i} .
$$

有

$$
 \begin{split}
 [1]&=\mathfrak m+o(1),\\
 [1_{G=i}]&=\mathfrak m\binom2i x^i(1-x)^{2-i}+o(1)\qquad(0\le i\le2),\\
 [1_{G'=i}]&=\mathfrak m\binom2i y^i(1-y)^{2-i}+o(1).
 \end{split}                                                     \tag{1}
$$

记 $\mathfrak R_X=[U_x(G)U_y(G')]$。则

$$
 \boxed{\liminf_X\mathfrak R_X\ge v_xv_y\mathfrak m,\qquad
  \limsup_X\mathcal C_{\delta,\eta}(B)
        \le \limsup_X\mathfrak R_X-v_xv_y\mathfrak m.}              \tag{2}
$$

对固定 $\delta,\eta$，右侧为零当且仅当原低档四位置和趋零。在粗数稿的充分条件中，只需对低档证明
$\limsup_X\mathfrak R_X\le v_xv_y\mathfrak m+o(\delta)$，可先固定 $\eta$ 再令 $\delta\downarrow0$。此处给出的计数只收两边均为偶数的四种格，按 $(0,0),(0,2),(2,0),(2,2)$ 依次赋权
$xy,x(1-y),(1-x)y,(1-x)(1-y)$。

## 2　删除同档重复因子与两个端带

从旧的每行 $(e,\ell,Q)$ 出发。该行用 $a=e\ell$，要求

$$
 q\in\mathcal H_Q(a),\qquad \ell\ge q,\quad P^-(\ell)\ge q,\quad
                                  X^\gamma<\ell q\le X^{\gamma'} .
$$

旧行自动有 $a\ge\sqrt X$ 及 $e\le X^{1-\gamma}$。新行分别对 $w_Q(a)$ 中每个 $e$ 计一次，直接用整个 $\mathcal H_Q(a)$。以下证明新旧行增删的点 $(e,\ell,Q,q)$ 合计 $o(X)$。

先放到共同范围 $e\le X^{1-\gamma},\ P^-(\ell)\ge Q,\ \ell\le X/(eQ)$。按粗数稿 §4的平方上筛，$Y\ge Q$ 时 $\#\{b\le Y:P^-(b)\ge Q\}\ll Y/\log Q$。因而固定 $e,Q$ 的点数至多 $O(X/(e\log^2 Q))$，并有

$$
 \frac1X\sum_{\text{共同范围的行}}\frac Q{\log Q}\ll \frac1\delta .
                                                               \tag{3}
$$

若 $\ell$ 含同档素数 $p$，对 $\ell/p$ 再用此上筛，截点 $X/(epQ)\ge Q$。由于 $\sum_{Q\le p<2Q}1/p\ll1/\log Q$，全部这些点至多

$$
 O\left(X\sum_e\frac1e\sum_Q\frac1{\log^3 Q}\right)
       =O_\delta(X/\log X).
$$

若 $e$ 含同档素数，按
$\sum_{e\le X^{1-\gamma},\,p\mid e}1/e\ll(\log X)/p$ 也仅付同阶。删去后二者都无同档因子，故 $P^-(\ell)\ge2Q$。又 $a\ge\sqrt X,\ e\le X^{.001}$ 保证 $\ell\ge q$。

在 $n=aq\le X/\log^4 X$ 中，每个 $n$ 至多有 $1/\delta$ 个候选 $q$，每个 $q$ 定出一档。给定 $a$，因 $P^-(\ell)\ge Q$，至多有 $2^{1/\delta}$ 个候选 $e$。这一段共 $o(X)$ 个点。其余有 $X/\log^4 X<n\le X$，旧条件为 $n/X^{\gamma'}\le e<n/X^\gamma$。与新范围的对称差落在两个端带
$[X^{1-b}/\log^4 X,X^{1-b}]$，$b=\gamma,\gamma'$。每带整数倒数和 $O(\log\log X)$，乘 $X\sum_Q1/\log^2 Q\ll_\delta X/\log X$ 即为 $o(X)$。

以上点数误差也控制逐行归一化的双和。若 $H$ 个点变成 $H+1$ 个点，在每项有界时，先按新分母计新增项，再处理旧项的分母变化，费用分别至多常数的 2 倍与 1 倍。空行同样成立。因此各有界双和及行均方在换行时只变 $o(1)$。恢复或去掉同点的总费用至多

$$
 X^{-1}\sum_{e,Q} X/(eQ)\ll_\delta X^{-\delta}\log X .
$$

在旧行中令 $s=\ell q,\ R=2\max Q$，点数恰为对 $X^\gamma<s\le X^{\gamma'}$、$X^\delta\le P^-(s)<R$ 求和的 $\lfloor U/s\rfloor$。这是因 $R^2<X^\gamma$，每个这样的 $s$ 唯一给 $q=P^-(s)$。上筛给 $\#s\ll_\delta X/\log X$，故除以 $X$ 后只余 $\sum_s1/s+o(1)$。重复素因子部分不超过
$(1+\log X)\sum_{d\ge X^\delta}d^{-2}=o(1)$。将剩余素因子任意排序后除以 $j!$，用素数调和和及固定格逼近，边界的连续测度为零，且 $\log R/\log X=\eta+O(1/\log X)$。于是得 (1) 首式。

## 3　二次积与单侧量

写 $A(q)=1_{x(aq+h)\in I}$，$B_0(q)=1_{x(aq+k)\in J}$，此处 $x(n)=\log P^+(n)/\log X$。由

$$
 M+hT=(aq+h)(ar+h),\qquad M+kT=(aq+k)(ar+k)
$$

可得 $G=A(q)+A(r),\ G'=B_0(q)+B_0(r)$。两边每个因子不超过 $X$。同一边的两因子不可能共享 $p>\sqrt X$，因为这将迫使 $p\mid h(q-r)$ 或 $p\mid k(q-r)$。事实上跨边也不会共享，行列式 $h r-kq$ 或 $h q-kr$ 非零且模小于 $\sqrt X$。故只需在每个二次积上数不同素因子，无须给两枚大素数另排次序。

记 $F_1(q)=A(q)-x,\ F_2(q)=B_0(q)-y,\ P(q)=F_1(q)F_2(q)$。从有限素数倒数和改为极限 $x,y$ 的费用是 $o(1)$，因 (3) 对固定 $\delta$ 有界。对旧行定义

$$
 \mathcal E(D)=X^{-1}\sum_{\text{旧行}:H_0>0}
                \frac1{H_0}\left|\sum_{q\text{ 在旧行}}D(q)\right|^2 ,
$$

其中 $H_0$ 为该行点数。对任意 $0<\xi<1$，$H_0<\xi Q/\log Q$ 的行对有界单位 $D$ 共付 $O(\xi/\delta)$，其余行可用旧均方的 $1/\xi$ 倍。反向用 $H_0\le(1+o(1))Q/\log Q$。于是若 $C(D)$ 表示合模稿的低档非同点和，则

$$
 \limsup_X C(D)\ \le\ \limsup_X\mathcal E(D)
 \ \le\ O(\xi/\delta)+\xi^{-1}\limsup_X C(D).                    \tag{4}
$$

取 $D=F_i$，合模稿 §1 的单端估计与 $\xi\downarrow0$ 给 $\mathcal E(F_i)=o(1)$。由 Cauchy 行均值的一阶误差也是 $o(1)$。转到新行后，分别对 $A(q),A(q)A(r)$ 平均，得到 $x\mathfrak m,x^2\mathfrak m$ 加 $o(1)$。第二个窗同理。这就给了 (1) 的两个分布。

直接验算三种取值可见

$$
 U_x(G)-v_x=F_1(q)F_1(r),\qquad U_y(G')-v_y=F_2(q)F_2(r).
$$

由 (1)，两单项的平均分别为 $v_x\mathfrak m+o(1),v_y\mathfrak m+o(1)$。乘开再用 §2 的换行估计，得到精确到消失误差的关系

$$
 \boxed{\quad \mathfrak R_X-v_xv_y\mathfrak m
             =[P(q)P(r)]+o(1)=\mathcal E(P)+o(1).\quad}             \tag{5}
$$

这证明下界。由 (4) 和合模稿 $C(B)=C(P)+o(1)$，得到 (2) 及固定参数下的等价。此处 $B$ 为旧稿的 $A(q)B_0(q)-s_I(X)s_J(X)$，没有用联合命中数替代任一单端均值。

## 4　实际变换了什么

对每个保留下来的点，$q,r$ 均不整除 $M$。置 $b=q+r$，则

$$
 b^2M\equiv (h q-kr)(h r-kq)\pmod T .
$$

右侧非零且模为 $O(Q^2)$。因此 $(T,M)\ll Q^2<T$，新方向绝不整除中心。原来从 $s$ 唯一挑出 $q=P^-(s)$ 的条件已从内和消失。新式的代价可以具体定位，令 $c=qr$，则

$$
 T=ab+h+k,\qquad M=a^2c-hk,\qquad b^2-4c=(q-r)^2.
$$

固定 $a$，在整数 $b\asymp Q,\ c\asymp Q^2$ 的矩形中至多 $O(Q^2/\log^2 Q)$ 对来自不同素数，且还要保留普通前缀。无权遍历整个矩形的两点平均不能直接代入 (5)。固定 $b$ 后要同时照顾 $(b\pm\sqrt{b^2-4c})/2$ 的素性，本检验只要求所有 $b$ 合计，不要求对每个 $b$ 估计。现有单端估计给出了 (1) 的全部边际，尚不能控制四个偶数格的加权合计上界。
