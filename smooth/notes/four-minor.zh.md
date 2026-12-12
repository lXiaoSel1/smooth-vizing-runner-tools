# A　联合标记矩阵只剩配对对角的次弧相关

> [本线工具目录](../README.md) · 2026-12-12 数学工作稿。原有试验和状态说明按当时范围阅读，引用外部定理时仍需核对假设。

外列选行稿中的 $k=k_Q$ 是一档的素数个数。该稿 §1 的 $e\ell r+k$ 应明确写成 $e\ell r+k_0$，其中 $k_0=t_2-t_3$ 始终是固定平移，本页也照此区分。以下 $E$ 是一个固定比例的连续块，$D$ 是其中均匀抽取的 $d=\lfloor X^\lambda\rfloor$ 元子集。沿用该稿 $0<\delta<\eta<.045$ 与 $c>0$，必要时可将 $\lambda=c/5$ 减小。

## 1　消去纯四次矩阵的非对角元

写 $M_{r,E}$ 表示把 $D=E$ 代入原矩阵。任给预选行权 $|z_{j'r}|\le1$，它可以依赖 $r$ 和整档，但不依赖此后抽取的 $D$。有

$$
 \sup_{r\notin E}\sum_{q,q'\in E}
    |M_{r,E}(z)(q,q')|^2\ll k^2 X^{-c}.                              \tag{1}
$$

固定 $r,q$，考察对称化前的第一项。行向量

$$
     b_{j'}=\sqrt{Q/X}\,1_{\{E\cup\{r\}\subset D_{j'}\}}\,
                         z_{j'r} F_1(e\ell q)
$$

二范数 $O_\delta(1)$，因参与的行数 $O_\delta(X/Q)$。第二族完整列在这些行上的算子范数由外列选行稿 (2)至多 $O(\sqrt{k X^{-c}})$。这里 $E$ 整块合格，因而无需再按 $q'$ 的允许区间切分。乘列缩放 $\sqrt{Q/q'}\le1$，即得固定 $q$ 行的平方和界。另一项交换两族后同样，按 $q$ 求和即得 (1)。

于是对均匀抽取的 $D$，

$$
 \mathbf E_D\, k^{-1}\sum_{r\notin E}
 \left\|M_r(z)-\operatorname{diag}M_r(z)\right\|_{\rm HS}^2
           \ll_{B_0} d^2 X^{-c}=o(1).
$$

因非对角元的入选率为 $d(d-1)/(|E|(|E|-1))$。因此除 $o(1)$ 比例的 $D$ 及对每个这样的好子集至多 $o(k)$ 个外列外，非对角元整体的 Frobenius 范数趋零。可同时对任意固定有限套权成立，特别包括 $z=P$ 及四种标签。不能把这里的概率换成 $d(d-1)/(|E|(|E|-1))$ 来控制配对对角，其入选率为 $d/|E|$。

## 2　两个真实外端的合模误差允许逐类改变截点

取

$$
  P(n)=F_1(n)F_2(n),\quad P(n)=0\ (n\notin\mathcal N),\qquad
  L_e=\lfloor X/(eQ)\rfloor,\quad Y_{eq}(\ell)=P(e\ell q)\ (1\le\ell\le L_e).
$$

存在 $\tau_0,\sigma>0$，使任意 $b\le X^{\tau_0}$、$0\le a<b$ 都有

$$
 \sum_{e\le X^{1-\gamma}}\sum_{q\in\mathcal P_Q}
      \sup_{J_0}\left|\sum_{\substack{1\le\ell\le L_e,\ \ell\in J_0\\
                             \ell\equiv a\bmod b}} Y_{eq}(\ell)\right|
                         \ll X^{1-\sigma},                           \tag{2}
$$

其中 $J_0$ 是任意实区间，所有常数可取与档号无关。左侧按 $e,q$ 分别取绝对值和截点。所用外部输入只有三维盒稿 §3核过的 [Irving，定理 1.1](https://arxiv.org/pdf/1301.6372v2#page=2)。

证明时先取 $.001+\eta<D_0<.046$，再取 $\tau_0$ 充分小。固定 $p\in I_X$，令 $d_0=eqb$。条件 $p\mid e\ell q+h,\ \ell\equiv a\bmod b$ 使 $e\ell q+k_0$ 在模 $pd_0$ 的单一余类中。它模 $p$ 的值是 $k_0-h\ne0$，与模数的公因数为

$$
            g=(eqa+k_0,eqb)\le (k_0,eq)b\le2b.
$$

除去 $g$ 后是模 $M=pd_0/g$ 的单位类。第二处大素数 $s\in J_X$ 必须异于 $p$，余因子 $u=(e\ell q+k_0)/(gs)$ 受单位同余限制，且 $u\le X/(gs)<M$。取两个前缀之差，可令截点依赖 $e,q$。初始 $\ell\ge1$ 的下端也可由前缀相减，主项长度为 $\ell$ 区间的实长度乘 $eq$，若 $\ell=0$ 给非正端点则把前缀截在 0，长度只改 $O(1)$。

与合模稿 §1的差别在于 $g$ 不再限于 1、2。$d_0<X^{D_0}$，每一固定非零频率 $j$ 不被 $p$ 整除时，约分后的模数仍唯一决定 $p$。选取约分因子 $(j,M)\mid j$ 及 $g\le2b$ 后就确定 $d_0$，再还原 $e,q$ 只用 $X^{o(1)}$ 重数。因此总费用至多在原来基于 $D_0$ 的严格幂次预算上再乘 $O(X^{\tau_0+o(1)})$。频率为 $p$ 的倍数时原平凡费用同样足够。取 $s$ 轴细分之前，三条主指数至多

$$
 \tfrac54(.501+D_0)+\tfrac58(.501),\quad .501+D_0+.9(.501),\quad
 \tfrac76(.501+D_0)+\tfrac{13}{18}(.501),
$$

均严格小于 1。先把 $\tau_0$ 及细分代价都压入最小幂差的四分之一内，再略减 $\sigma$。各主项的 $g$ 被模数消掉，给 $\ell$ 区间的长度乘 $s_Is_J/b$。一处大素数的计数只用 CRT，取整总费 $O(X^{.501+.001+\eta})$。常数项及补回 $p=s$ 的主项误差也小于该量。合并中心化即证 (2)。

## 3　哪一部分频率还能支持联合效应

取 $0<\tau<\min(\tau_0,\sigma/12,.01)$。在长度 $L_e$ 上用未归一变换 $\widehat f(j)=\sum_{\ell=1}^{L_e} f(\ell)\exp(-2\pi i j\ell/L_e)$。定义

$$
 \mathfrak M_e=\{0\le j<L_e:\ \exists\,1\le b\le X^\tau,\ 0\le a<b,\
                   \|j/L_e-a/b\|_{\mathbb R/\mathbb Z}\le X^\tau/L_e\},
 \qquad Y'_{er}(\ell)=1_{\{E\cup\{r\}\subset D_{j'}\}}P(e\ell r).
$$

则 $\#\mathfrak M_e\ll X^{3\tau}$。在一条弧内，逐模 $b$ 的剩余类将有理相位提出，对剩余相位作分部求和，只多 $O(1+X^\tau)$。对所有 $b$ 及剩余类求和后，由 (2) 得

$$
 \sum_{e,q}\max_{j\in\mathfrak M_e}|\widehat Y_{eq}(j)|
                 \ll X^{1-\sigma+3\tau}.
$$

记真配对对角的次弧部分为

$$
     \mathcal R(q,r)=\frac QX
        \sum_e\frac1{L_e}\sum_{j\notin\mathfrak M_e}
                 \widehat Y_{eq}(j)\overline{\widehat {Y'_{er}}(j)}
                    \qquad(q\in E,\ r\notin E).
$$

Parseval 和 $|\widehat {Y'_{er}}(j)|\le L_e$ 给出

$$
 \boxed{\ \sum_{q\in E}\sup_{r\notin E}
       |M_{r,E}(P)(q,q)-\mathcal R(q,r)|
                       \ll Q X^{-\sigma+6\tau}=o(k).\ }              \tag{3}
$$

这里第一侧未乘行筛选，第二侧承担全部筛选。两侧同时删去主弧是正交投影恒等式，并未把实际行筛选从两侧都扔掉。该式甚至允许以任意模不超过 1 的向量替代 $Y'_{er}$，只需对角的第二侧也作同一替代。

若该段真实四次和 $\mathcal C_{\delta,\eta}(P)\ge c_*>0$，外列选行稿 §4在抽样之前就给出至少 $c'\log X$ 个档，各有一块 $E$ 使

$$
               \sum_{r\notin E}\ \sum_{q\in E}\mathcal R(q,r)
                                \gg k|E| .                            \tag{4}
$$

两边实值，因主弧关于频率取负对称。更具体地，至少固定正比的 $r$ 各有固定正比的 $q$ 使 $\mathcal R(q,r)$ 大于一个固定正数。确实原对角逐项 $O_\delta(1)$，(3) 仅需删去 $o(k)$ 个 $q$ 就能对全部 $r$ 逐项替换。故剩余问题是配对列在这一组次弧上是否还能有同号的累计相关。即使每个单频都小，也不能直接把增长个数的频率积逐个取绝对值。

## 4　另外核过的实际输入

* [Effective statistics for quadratic congruences，arXiv:2612.12934v1，定理 1](https://arxiv.org/html/2612.12934v1#S1)要求固定平方自由 $D>1$。一侧两处合格给
$(2n+h+k_0)^2\equiv(h-k_0)^2\bmod ps$。右侧为平方，化简到 $D=1$ 仍在定理之外。即使忽略这一条，原定理比较全部分母上的归一根 $\mu/m$ 相差 $O(1/Q)$ 的对；此处模数是两枚指定窗口内素数的积，而且两边要满足 $n r=n' q$ 的精确关系。不能据其 $Q^{13/14+\varepsilon}$ 误差替换 (4)。
* [Polynomial phases in ordinary two-point correlations，v1，第 1 页及 §1](https://hexagonmath.org/pdf/2611.01205v1#page=1)把移位乘积的峰值局部化列为候选结果。其固定函数、单频最大值的命题也没有直接给出这里的变阈值、增长乘数以及全部次弧平方配对。
* [Large prime factors of well-distributed sequences](https://arxiv.org/html/2402.11884#S1)给出的正分布水平结论涉及受限支撑上的大素因子过程。这里 (2) 是随 $X$ 变化的成对标签在小模数下的一致估计。即使直接按该文的受限支撑机制使用，所需另两枚大素数的指数和严格大于 1，不能塞进当前的整除水平。未用该文推导 (1)–(4)。

以上外查只检验这三种可能的插入位置。低档联合标记矩阵的非对角元和主弧已付，(4) 的次弧仍未消去。这里没有得出固定移位三点的精确值。
