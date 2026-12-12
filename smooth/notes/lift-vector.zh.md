# A　一个端点条件下的大素因子计数向量

> [本线工具目录](../README.md) · 2026-12-12 数学工作稿。原有试验和状态说明按当时范围阅读，引用外部定理时仍需核对假设。

本页只用普通前缀，不平均平移量。第 33 轮允许在超过平方根的素数中任意选取颜色。这里将第 117 号短和证明中的主角色中心改为短距离内稳定的乘性均值，结合[增长稿](growing.zh.md)得到两点上的整张计数向量估计。纸面推导沿用 007 和 117 的输入，未涉及第三个位置的独立性。

## 1　一个可替换的乘性标签

令 $A\ge10^4,\ W,\zeta=1/(1200W)$ 为增长稿的固定常数，$\mathcal L=\log X,\ L=\mathcal L^{1/A}$。令

$$
       b_L(n)=n\bigg/\prod_{\exp(L^{1/8})<p\le\exp L}p^{v_p(n)} .
$$

取任意实完全乘性函数 $H$，满足

$$
 |H(n)|\le1,\quad H(1)=1,\quad H(p)=1\quad(p\le e^{2L}),\qquad
 \sum_{p\le X}\frac{1-H(p)}p\le .05\log\log X.                         \tag{1}
$$

记 $\bar H=X^{-1}\sum_{n\le X}H(n)$。则对任意固定 $h\ne0$、任意 $|\Phi|\le1$、任意模一的完全乘性函数 $\chi$，一致有

$$
 \boxed{\quad
 \left|X^{-1}\!\!\sum_{\substack{1\le n\le X\\1\le n+h\le X}}
   \Phi(b_L(n))\chi(n)(H(n+h)-\bar H)\right|\ll_h L^{-\zeta}.
 \quad}                                                              \tag{2}
$$

这里 $H,\Phi,\chi$ 均可随 $X$ 选择。若 (1) 的小素数恒等只在删去 $p\le e^{2L}$ 后成立，可先把这些素数上的函数值改为 1，回到原区间时为每个端点另付

$$
              O\left(\sum_{p\le e^{2L}}\frac{1-H(p)}{p-1}\right).     \tag{3}
$$

确实，对乘积逐因子望远镜，再用 $X^{-1}\sum_{n\le X}v_p(n)\le1/(p-1)$。使用 (3) 时需保证原函数的其余条件，且中心同步变更。

### 均值稳定性

记 $g=H*\mu$，则
$g(p^j)=H(p)^{j-1}(H(p)-1)$ 于 $j\ge1$。对任意固定 $C>0,\ |\log(Y/X)|\le CL$，有

$$
 \sum_{d\le Y}\frac{|g(d)|}d
 \le\prod_{p\le Y}\left(1+\frac{1-H(p)}{p-1}\right)\ll_C\mathcal L^{.05}.
$$

这里 $p>X$ 的补充只多 $O_C(1)$ 的素数倒数和。又

$$
 \sum_{d\le Y}|g(d)|\log d
 \le2\sum_{m\le Y}|g(m)|\sum_{p^j\le Y/m}j\log p
 \ll Y\mathcal L^{.05}.
$$

内和用 Chebyshev 界。补上 $\log(Y/d)\le Y/d$，得 $\sum_{d\le Y}|g(d)|\ll Y\mathcal L^{-.95}$。因此

$$
 \frac1Y\sum_{n\le Y}H(n)=\sum_{d\le Y}\frac{g(d)}d
                                +O_C(\mathcal L^{-.95})
            =\bar H+O_C((1+L)\mathcal L^{-.95}).                      \tag{4}
$$

最后一步把 $X,Y$ 之间按倍长分段。实截止取整也已计入。

### 117 的短和及图转移

核查替换 $a_y-\rho(u)$ 为 $H-\bar H$ 时改变的步骤。沿用上引短和证明的 $D,\Lambda=\log D\in[L^{.995}/2,2L]$。
 
* 次弧 Ramaré 分解抽出的素数 $\le\sqrt D\le e^L$ 均满足 $H(p)=1$。四次矩中系数模不增，中心常数模不超过 1。
* 主弧按模 $q\le\Lambda^{1/2}$ 分解。抽去 $(b,q)$ 不改 $H$。主特征用同一实乘性函数短长均值定理，分别用于 $H\chi_0$ 及 $\chi_0$。计算长均值时，展开与 $q'\mid q$ 的互素条件，所有 $e\mid q'$ 满足 $H(e)=1$。原长区间两端除以这些小因子后仍在 (4) 的允许范围。故组合后的长均值误差至多 $O_C(q(1+L)\mathcal L^{-.95})$，足以给所需的 $\Lambda^{-.8}$ 界。
* 非主特征 $\chi'$ 的距离平方下界，原短和证明式 (5) 给出 $(1/3)\log\log Z'+O(1)$，其中 $Z'$ 为换元后的长尺度。替为 $H\chi'$ 时，所有扭曲频率上一共至多损 $.05\log\log X+O_C(1)$。因 $\log Z'\sim\log X$，仍大于 $(1/5)\log\log Z'$。故同一 MRT 附录估计可用。

由此得到 117 短和式 (2) 相同的 $O_C(L^{-.09})$ 结论。增长稿 §2 的图素数均 $\le e^L$；即使放大后标签读到 $X$ 以上，乘法恒等式也保持。增长稿 §3 的部分项只用固定频率的短和及有界性。令其 $\ell=1$、取固定移位 $|h|$、$T=0$，$H-\bar H$ 最大模 2 只增加常数，得 (2)。这是单个乘性标签的替换，未把两个移位上的乘积直接放进短和定理。

## 2　对整个计数向量的条件误差求和

给定正整数 $k,D$，$k\le\log L$。将 $(X^{1/k},X]$ 内的素数任意分为 $D$ 个互不相交的类，允许不覆盖。令

$$
       V_i(m)=\sum_{p\text{ 属第 }i\text{ 类}}v_p(m),\qquad
       \boldsymbol V(m)=(V_1(m),\ldots,V_D(m)).
$$

对 $m\le X$，各坐标和至多 $k$。令 $n$ 均匀取自 $\mathcal I=\{1\le n\le X:1\le n+h\le X\}$，用 $\Pr$ 表示该概率。对 $R=b_L(n),\ V=\boldsymbol V(n+h)$，有

$$
 \sum_{r,\nu}
   |\Pr(R=r,V=\nu)-\Pr(R=r)\Pr(V=\nu)|
       \ll_h 20^k\binom{D+k}{k} L^{-\zeta}.                          \tag{5}
$$

同样允许 $\chi(n)$ 作为共同的模一完全乘性权放在联合项与第一边际中，这时按加权平均解释。

证明时取 $-1\le z_i\le1$，在第 $i$ 类素数上置 $H(p)=z_i$，其余置 1。由 $k\le\log L$，所有入选素数都超过 $e^{2L}$，且总距离费用至多 $2\log k+O(1)$，对大 $X$ 满足 (1)。令

$$
  P_\Phi(\mathbf z)=
   \mathbb E_\mathcal I\Phi(R)\mathbf z^V-
      \mathbb E_\mathcal I\Phi(R)\,\mathbb E_\mathcal I\mathbf z^V .
$$

以 (2) 及 $O_h(1/X)$ 的端点改动得 $\|P_\Phi\|_{\infty,[-1,1]^D}\ll_h L^{-\zeta}$，总次数至多 $k$。

固定一个 $\nu$，只保留其有正指数的变量，其余设零，不改 $\mathbf z^\nu$ 的系数。剩下 $j\le k$ 个变量。按 Chebyshev 多项式展开，总次数仍至多 $k$。用 $T_i(\cos t)=\cos(it)$ 的正交性，各系数至多 $2^j\|P_\Phi\|_\infty$。递推 $T_{i+1}=2zT_i-T_{i-1}$ 给出单项式系数绝对和至多 $(1+\sqrt2)^i$。故目标系数模至多

$$
   2^j\binom{j+k}{k}(1+\sqrt2)^k\|P_\Phi\|_\infty
       \le20^k\|P_\Phi\|_\infty .
$$

对这个 $\nu$ 独立选择 $\Phi(r)$ 为相应差的共轭符号，即得到先对 $r$ 取绝对值求和的界。最后至多 $\binom{D+k}{k}$ 个 $\nu$，得 (5)。因而允许在读出 $R$ 后选择对计数向量的有界检验函数。

## 3　按大小排列的完整对数向量

把 $m\le X$ 的素因子按从大到小排列，保留重数，取其对数除以 $\mathcal L$，不足处补零，得到 $\mathbf u_X(m)\in\ell^1$。设 $n'$ 是与 $n$ 独立的 $\mathcal I$ 上均匀整数。令 $F$ 是两个向量的任意实函数，最大模至多 1，按两项 $\ell^1$ 距离的和为 1-Lipschitz。则

$$
 \left|\mathbb E F(\mathbf u_X(n),\mathbf u_X(n+h))
   -\mathbb E F(\mathbf u_X(n),\mathbf u_X(n'+h))\right|
       \ll_h\frac{\log\log L}{\log L}.                               \tag{6}
$$

这里比较两个真实边际，未使用任何极限模型。

取充分大 $X$ 下的
$k=\lfloor\zeta\log L/(20\log\log L)\rfloor,\ D=k^2$，按 $1/k^2$ 的对数指数网格分色。则 $20^k\binom{D+k}{k}\le(20e(k+1))^k\le L^{\zeta/2}$。对第一列只读 $b_L(n)$ 中超过 $X^{1/k}$ 的素因子，第二列按计数向量读出同范围素因子并在格内向下取整。两列舍掉小因子的预期 $\ell^1$ 代价各至多

$$
    \frac{1+O_h(1/X)}{\mathcal L}
           \sum_{p\le X^{1/k}}\frac{\log p}{p-1}\ll 1/k .
$$

格宽舍入另付 $k/k^2$。对独立副本也作同样近似，再用 (5) 即证 (6)。若只需 $\ell^\infty$ 距离，可直接取 $D=k=\lfloor\zeta\log L/10\rfloor$，误差 $O_h(1/\log L)$。

这些结论控制固定两个位置上整个素因子大小向量的可见偏差，并可替换为若干正实完全乘性权。它们没有将第三个整数的素性或光滑性并入第一个粗部标签，故不能直接推出三连。
