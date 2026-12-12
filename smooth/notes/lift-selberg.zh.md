# A　一个固定的全整数二次积计数足以推出局部三点精确值

> [本线工具目录](../README.md) · 2026-12-12 数学工作稿。原有试验和状态说明按当时范围阅读，引用外部定理时仍需核对假设。

本稿直接使用三维盒稿与粗数稿 §2的整除估计。[二次积稿](lift-square.zh.md)的低档公式提供了换元思路，但这里重新选取公共乘数和权，不使用其低档结论。前稿中的 $w_Q(a)\ll_\delta1$ 只在非空行上使用，若援引合模稿原范围还应保留 $2\delta<.045$。本页没有 $\delta$ 或 $\eta$ 参数。

沿用 $N=\lfloor X\rfloor-1,\ U=N+t_3,\ h=t_1-t_3,\ k=t_2-t_3$，其中 $(t_1,t_2,t_3)$ 为 $(-1,0,1)$ 的排列。固定非空半开窗 $I,J,K=(\gamma,\gamma']\subset(1/2,1]$，含义是三个窗均在该范围，$\gamma,\gamma'$ 只标第三窗。记

$$
 \alpha=\sup I,\quad\beta=\sup J,\quad
 \Delta=\min(4/5-\beta/2,\ 1-9\beta/10,\ 6/7-13\beta/21)-\alpha,\qquad
 \theta=\Delta-(1-\gamma)>0 .
$$

例如可取 $I,J\subset(.5,.501],\ K\subset(.999,1]$。令
$x=\int_I du/u,\ y=\int_J du/u,\ b=xy,\ \kappa=\int_K du/u$。
实际三点概率相对预测值的差为
$D_X=\nu_X(I,J,K)-b\kappa$，其中 $\nu_X$ 是按 $X^{-1}$ 归一的原始普通前缀频率。

## 1　计数和结论

任取一个固定 $0<2\lambda<\theta$，置 $Z=X^\lambda$。使用三维盒稿 §4的平方权，明确写为

$$
 G_Z=\sum_{l\le Z}\frac{\mu^2(l)}{\varphi(l)},\qquad
 \frac{\lambda_d}{d}=\sum_{j\le Z/d}\frac{\mu(j)\mu(jd)}{G_Z\varphi(jd)},
 \qquad V(a)=\left(\sum_{d\mid a,\ d\le Z}\lambda_d\right)^2 .
$$

这里 $\mu$ 为 Möbius 函数。取所有整数 $X^\gamma<a\le\min(U,X^{\gamma'})$，记 $H_a=\lfloor U/a\rfloor$，短变量 $q,r$ 独立遍历 $1,\ldots,H_a$，只删

$$
 q=r,\qquad (hq-kr)(hr-kq)=0,\qquad \min(q,r)\le2 .
$$

用星号表示这些删减。新的两处为

$$
  M=a^2qr-hk,\qquad T=a(q+r)+h+k,\qquad
  M+hT=(aq+h)(ar+h),\quad M+kT=(aq+k)(ar+k).
$$

写 $\omega_I$ 为只数 $\log p/\log X\in I$ 的不同素因子数。$\omega_J$ 同理。只取一个格

$$
 \mathfrak B_X=\frac1X\sum_a\frac{V(a)}{H_a}
      \sum_{q,r\le H_a}^{*}
       1_{\{\omega_I(M+hT)=2,\ \omega_J(M+kT)=2\}},
 \qquad L=\frac{\gamma'-\gamma}{\lambda}.
$$

则无条件有

$$
 \boxed{\quad
   \mathfrak B_X\ge b^2L+
       \frac{D_X^2}{\kappa(1-\kappa/L)}+o(1).
       \quad}                                                       \tag{1}
$$

所以只要对一个这样的固定 $\lambda$ 证明
$\limsup_X\mathfrak B_X\le b^2L$，便有这一盒真实三点比例 $b\kappa+o(1)$。该充分条件不含素数短变量、最小素因子筛选、另行控制的大乘数档或附加的趋零参数。仍要读出两个二次积上的真实大素数。本文**没有证明所需上界**。

## 2　总质量与一阶偏差的支付

写 $w_a=H_aV(a)/X$，

$$
 A(n)=1_{\{\omega_I(n+h)=1,\ \omega_J(n+k)=1\}},\quad
 f_a=H_a^{-1}\sum_{q\le H_a}A(aq),\quad c_a=f_a-b .
$$

因 $n=aq\le U$，两个端点均不超过 $X$，相应命中与最大素因子事件完全相同。这里 $\Delta\le1/21$，故 $1-\gamma<1/21$ 且 $2\lambda<1/21$。

上引平方权的对角式给
$\lambda_1=1,\ |\lambda_d|\le\tau(d),\ \sum_{d,e\le Z}\lambda_d\lambda_e/[d,e]=1/G_Z$。
有 $G_Z=\log Z+O(1)$。为核常数，将 $\mu^2(n)/\varphi(n)$ 写为 $n\mapsto1/n$ 与乘性函数 $g$ 的卷积，$g(p)=-g(p^2)=1/(p(p-1))$，其余正素数幂为零。于是 $\sum g=1,\ \sum|g(n)|\log(2n)<\infty$，与调和和合并即得。直接按 $[d,e]$ 整除取整和分部求和，

$$
 \sum_{a\le X}V(a)=\frac X{G_Z}+O(Z^{2+o(1)}),\qquad
 \sum_{a\ {\rm 在窗内}}\frac{V(a)}a
     =\frac{(\gamma'-\gamma)\log X}{G_Z}+o(1) .
$$

第二式误差为 $O(Z^{2+o(1)}X^{-\gamma})$ 加去掉上端至多两个整数的费用。故

$$
 L_X=\sum_a w_a=L+o(1),\qquad
 \kappa_X=\sum_{a\ {\rm prime}}w_a=\kappa+o(1).
                                                               \tag{2}
$$

确实 $H_a$ 取整的总损失 $O(1/\log X)$，素数 $a>Z$ 上 $V(a)=1$，素数倒数和给第二式。尤其 $0<\kappa<L$。原中点每次最多含一枚 $K$ 窗素数，所以

$$
 \sum_{a\ {\rm prime}}w_a c_a=D_X+o(1).
$$

现在证明最重要的全体整数行等式

$$
                        \sum_a w_a c_a=o(1).                        \tag{3}
$$

暂将 $b$ 换成有限素数倒数和的乘积 $s_I(X)s_J(X)$，由 (2) 只变 $o(1)$。展开 $V$，固定 $q\le X^{1-\gamma},d,e\le Z$，取 $n=aq$。条件恰为

$$
 q[d,e]\mid n,\qquad qX^\gamma<n\le\min(qX^{\gamma'},U).
$$

即使 $q$ 与 $[d,e]$ 有公因子，模数仍为乘积。该模数低于 $X^{D_0}$，其中 $1-\gamma+2\lambda<D_0<\Delta$。每个模数所见的三元组数和权合计为 $X^{o(1)}$ 以下，因 $q,d,e$ 都是其除数。于是两次应用粗数稿 (2) 的逐模任意前缀估计，得到有号误差 $O(X^{1-c+o(1)})$，$c>0$。除以 $X$ 即证 (3)，无须假设素数行本身的联合命中率。

## 3　可见主项和另一个非负余项

每个星号点的四处若共享一枚 $p>\sqrt X$，则 $p$ 整除 $h(q-r),k(q-r),hq-kr,hr-kq$ 中某个非零数，或整除固定差 $h-k$。这些数模均小于 $p$，故不可能。因此二次积的双命中恰是 $A(aq)A(ar)$。还有

$$
 (q+r)^2 M\equiv(hq-kr)(hr-kq)\pmod T .
$$

故 $(M,T)\ll X^{2(1-\gamma)}<T$，且 $q,r$ 均不整除 $M$。星号删掉的对数每个 $a$ 至多 $O(H_a)$，全部费用 $\ll X^{-1}\sum_a V(a)=o(1)$。

于是用 (2)、(3) 得

$$
 \mathfrak B_X=\sum_a w_a f_a^2+o(1)
            =b^2 L+\sum_a w_a c_a^2+o(1).
$$

按 $a$ 的素性分为两类，各自的 $w_a$ 加权均值记作 $\bar c_{\rm p},\bar c_{\rm c}$。由 (2)、(3)，分别有

$$
 \bar c_{\rm p}=D_X/\kappa+o(1),\qquad
 \bar c_{\rm c}=-D_X/(L-\kappa)+o(1).
$$

故有更细的等式

$$
 \mathfrak B_X-b^2L=
   \frac{D_X^2}{\kappa(1-\kappa/L)}
   +\sum_{a\ {\rm prime}}w_a(c_a-\bar c_{\rm p})^2
   +\sum_{a\ {\rm composite}}w_a(c_a-\bar c_{\rm c})^2+o(1).
                                                               \tag{4}
$$

这证明 (1)。若三点主项正确，两类内部的波动仍可能存在，所以这里没有证明充分检验的必要性。

## 4　另一个不带平方筛权的版本及其精度

若希望从完全没有 $V$ 的整数和出发，取

$$
 \mathcal A_0=\{a\in\mathbb N:X^\gamma<a\le
              \min(X^{\gamma'},X/\log^2 X)\},\qquad
 L_{0,X}=X^{-1}\sum_{a\in\mathcal A_0}H_a .
$$

记 $\mathfrak B_{0,X}$ 为同一星号计数，但限于 $\mathcal A_0$ 且权 $V=1$。令 $b_X=s_I(X)s_J(X)$。则

$$
 \mathfrak B_{0,X}-b_X^2 L_{0,X}
       \ge D_X^2/\kappa+o(1).
$$

确实，(3) 此时只用模数 $q$，保留 $b_X$ 有幂节省。删点费用至多 $O(1/\log^2 X)$。遗漏素数行质量至多 $\sum_{X/\log^2 X<p\le X}1/p=o(1)$。故直接对保留的素数行作 Cauchy 即可。这里
$L_{0,X}\sim(\gamma'-\gamma)\log X$，须把总误差控制到绝对 $o(1)$，仅有相对 $o(1)$ 不够。若 $\gamma'=1$，不能不加处理地保留最末的 $H_a=1$ 等短行。其未加筛权的对角成本并不趋零。

原式 (1) 用短除数平方将所需精度恢复为固定主项上的 $o(1)$。相应的实际缺口可写为对所有小整数 $q,r$ 汇总，控制共同长变量 $a$ 上的四个仿射式 $aq+h,aq+k,ar+h,ar+k$ 的联合命中上界。四个模数的乘积仍大于 $X^2$，(3) 的整除估计只在一个 $A$ 上使用，不能在 (4) 之前直接再用一次。
