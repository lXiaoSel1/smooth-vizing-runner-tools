# A　三处真大素因子在短余因子区域的联合上界

> [本线工具目录](../README.md) · 2026-12-12 数学工作稿。原有试验和状态说明按当时范围阅读，引用外部定理时仍需核对假设。

这里单独推导一条上筛界，不依赖固定差二点定理。取 $X$ 实数，$L=\log X$，$n$ 遍历 $2\le n<\lfloor X\rfloor$。下标 $i$ 取 $-1,0,1$。在每个 $n+i$ 上都存在大于 $\sqrt X$ 的素因子时，分别记为 $p_i$，写 $n+i=k_ip_i,\ v_i=1-\log p_i/L$。各 $p_i$ 唯一。定义非负测度

$$
   \lambda_X=\frac1X\sum_{n:\ \text{三处均有 }p_i}\delta_{(v_{-1},v_0,v_1)},
 \qquad
   \mathcal D=\{\mathbf v\in[0,1/2)^3:\ \textstyle\sum_i v_i<1\}.
$$

对支撑紧含于 $\mathcal D$ 的任意连续非负函数 $\Psi$，有

$$
 \boxed{\displaystyle
 \limsup_{X\to\infty}\int\Psi\,d\lambda_X
       \le 48\int_{\mathcal D}\frac{\Psi(\mathbf v)}{(1-\sum_i v_i)^3}
                                                                  \,d\mathbf v .}  \tag{1}
$$

允许相对于非负八分体的紧支撑，因而可碰坐标面。也允许区间盒的指标乘上述权，端点可任意包含或不含。这里没有求得等号。常数 48 来自一个三维 Selberg 上筛和取平方根截断。下文给出所用上筛的推导。

## 1　从三个余因子到一维筛

先以 $w_i=\log k_i/L$ 替代 $v_i$。两者差为 $-\log((n+i)/X)/L$，绝对值超过任意固定 $\eta>0$ 的整数比例趋零。先对 $\mathbf w$ 取固定闭盒 $\prod_i[a_i,b_i]\subset\mathcal D$。记 $\sigma=\sum b_i<1$。有 $k_i\le X^{b_i}$。对每个三元组 $\mathbf k$，先检查 $n\equiv-i\bmod k_i$ 相容。任何两模的最大公约数须整除下标差，所以奇素数至多整除一个 $k_i$，而 2 同时出现时只可能在两外端，且两端指数的较小者为 1。

固定整数 $W\ge5$，写 $P_W=\prod_{p\le W}p$。对 $p\le W$ 逐个要求

$$
                  v_p(n+i)=e_i,\quad e_i=v_p(k_i)\quad(i=-1,0,1).
$$

这里 $v_p$ 表示整数上的 $p$ 进赋值。因 $p_i>\sqrt X$，这是必要条件。此事件在模 $p^{1+\max_i e_i}$ 中的比例记为 $\rho_p(\mathbf e)$。定义

$$
 A(\mathbf k)=\prod_{p\le W}\rho_p(\mathbf e_p)
      \prod_{p>W}\left(p^{-\sum_i e_i}\,1_{\#\{i:e_i>0\}\le1}\right).
$$

不可行组的 $A$ 为零，直接丢掉。基准同余事件是模
$\operatorname{lcm}(k_{-1},k_0,k_1)P_W$ 的不超过 $P_W$ 个余类，比例恰为 $A$。因为固定整除后，每个小素数再至多有 $p$ 个提升可选。

取固定 $0<\gamma<(1-\sigma)/2,\ z=X^\gamma$，只筛掉 $W<p\le z,\ p\nmid k_{-1}k_0k_1$ 这些素数。它们若整除 $\prod_i(n+i)$，则某一商不可能为 $>\sqrt X$ 的素数。记允许的 $d\le z$ 为由所筛素数构成的平方自由数，包含 1。对由这些素数构成的任意平方自由 $m$，基准事件再要求 $m\mid\prod_i(n+i)$ 的计数为

$$
                 X A(\mathbf k)g(m)+O_W(3^{\omega(m)}),
                 \qquad g(m)=3^{\omega(m)}/m .                        \tag{2}
$$

这是中国剩余定理，因为在每个所筛素数上有三个不同根。这里对 $p>W$ 且 $p\mid\prod k_i$ 的商的素性没有附加要求，只会放宽。

## 2　所用 Selberg 权的常数

定义 $h(d)=\prod_{p\mid d}3/(p-3)$，$G_{\mathbf k}(z)=\sum_{d\ {\rm allowed}}h(d)$。取实系数 $\lambda_1=1$，以
$(\sum_{d\mid\prod_i(n+i)}\lambda_d)^2$ 上界过筛事件的指标，$d$ 只走允许集合。由 (2)，主项系数为

$$
   \sum_{d,e}\lambda_d\lambda_e g([d,e])
     =\sum_r y_r^2/h(r),\qquad y_r=\sum_{d:\ r\mid d}g(d)\lambda_d .
$$

这里利用 $1/g((d,e))=\sum_{r\mid(d,e)}1/h(r)$。取 $y_r=\mu(r)h(r)/G_{\mathbf k}(z)$。倍数反演给出

$$
 \lambda_d=\frac{\mu(d)}{G_{\mathbf k}(z)}
       \prod_{p\mid d}(1+h(p))
       \sum_{\substack{r\ {\rm allowed}\\r\le z/d,\ (r,d)=1}}h(r).
$$

于是 $\lambda_1=1,\ |\lambda_d|\le1$，因为把 $d$ 的全部因子乘入 $r$ 仍给出互异允许项。主项系数恰为 $1/G_{\mathbf k}(z)$。总余项每组至多
$O_W((\sum_{d\le z}3^{\omega(d)})^2)=O_W(z^2\log^4(2z))$，最后只用 $3^{\omega(d)}\le\tau_3(d)$。乘 $X^\sigma$ 后仍是 $o_W(X)$。

去掉 $d$ 与 $\prod_i k_i$ 的互素限制所得的和记为 $G(z)$，则

$$
 G(z)\le G_{\mathbf k}(z)
             \prod_{p>W,\ p\mid\prod_i k_i}(1-3/p)^{-1},\qquad
 G(z)\sim\frac{(\log z)^3}{6}\,
 C_W,\qquad
 C_W=\prod_{p\le W}(1-1/p)^3
            \prod_{p>W}\frac{(1-1/p)^3}{1-3/p}.                       \tag{3}
$$

首式按被移除素数分解每个 $d$。后式可直接将
$1_{(d,P_W)=1}\mu^2(d)h(d)$ 写成 $\tau_3(d)/d$ 与一个绝对可和函数的 Dirichlet 卷积。对 $p>W$，后者的素数幂形式为 $(1+3T/(p-3))(1-T/p)^3$，非常数项的模之和为 $O(p^{-2})$。取 $T=1$ 得常数。再用三次调和求和
$\sum_{d\le z}\tau_3(d)/d=(\log z)^3/6+O(\log^2(2z))$
和控制收敛即可。

## 3　三重调和平均与局部因子

记

$$
 F(\mathbf k)=A(\mathbf k)k_{-1}k_0k_1
             \prod_{p>W,\ p\mid\prod_i k_i}(1-3/p)^{-1}.
$$

对固定盒有

$$
 \sum_{\mathbf w\ {\rm in\ box}}\frac{F(\mathbf k)}{\prod_i k_i}
   = (C'_W\prod_i(b_i-a_i)+o_W(1))L^3,\qquad
 C'_W=\prod_p(1-1/p)^3
     \sum_{\mathbf e\ge0}\frac{F_p(\mathbf e)}{p^{\sum_i e_i}} .        \tag{4}
$$

右侧乘积记号表示每个素数都含其后的整笔和，$F_p$ 是定义中各素数的因子。验证时，分别对每个坐标作 Möbius 反演。对 $p>W$，原局部函数在零向量取 1，在只有一个正坐标时取 $(1-3/p)^{-1}$，其余取 0。反演后一阶项为 $O(1/p)$，更高阶各项一致有界，其带 $p^{-\sum e_i}$ 的绝对总和为 $O(p^{-2})$。小素数有限个，原局部函数 $p^{\sum e_i}\rho_p\le2$，由 §1 的公约数限制可见。所以反演系数的三重调和绝对和有限。对每个固定除数组分别作三次调和求和并控制收敛即得 (4)，不要求小素数零向量因子非零。

当 $p\le W$ 时，$\sum_{\mathbf e}\rho_p(\mathbf e)=1$，因为各估值事件互斥穷尽，估值无穷大的例外比例为零。当 $p>W$ 时，(4) 中局部和为 $1+3p/((p-1)(p-3))$。故

$$
                  C'_W/C_W=\prod_{p>W}(1+3/(p(p-1)))\longrightarrow1.
$$

由 (2)–(4) 得 $\mathbf w$ 盒的归一计数上极限至多

$$
     \frac{6C'_W}{\gamma^3 C_W}\prod_i(b_i-a_i).
$$

先取 $X\to\infty$，再令 $W\to\infty,\ \gamma\uparrow(1-\sigma)/2$。所得为 $48(1-\sigma)^{-3}$ 乘盒体积。对连续非负权取有限小盒的上和，再令网格趋零。对 $\mathbf v$ 的固定盒只需先将 $\mathbf w$ 盒向外扩大 $\eta$ 并扣除 §1 的例外，随后 $\eta\downarrow0$。这给出 (1) 和所述边界版本。

开单纯形外未从本证明得到相同支配。开单纯形内的上界也不将任何一处的素数换成模型密度。
