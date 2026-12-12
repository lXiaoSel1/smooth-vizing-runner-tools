# Granville 短区间稿能给三连光滑问题什么

> [本线工具目录](../README.md) · 2026-12-12 数学工作稿。原有试验和状态说明按当时范围阅读，引用外部定理时仍需核对假设。

**可以据此检验真实的两个外端。** 在任意固定的倒数小数部分区间里，两端同时光滑的比例仍趋于 $s^2$，约 9.41586528%。中间整数若放宽到最大素因子不超过 $X^{3/4}$，同一批里三个条件同时满足的比例下极限至少为 0.58825977%。中间也要求 $\sqrt X$ 时，这个推理不再给正数。它没有改进既有普通前缀的 6.90171% 上界。

**对照后更正。** 以下 (1) 在本题的参数上，已有 [A 线增长步长估计 (1)](growing.zh.md) 和非作者复核覆盖，旧界还带定量节省。Granville 给了第二条证明路径。真正值得合并的是反向应用，见缩短窗口的推导。

**证据范围。** 本文是 2026-12-12 的本地纸面推论，采用 [Granville 预印本 2ddb40ee](https://github.com/Goldbach-Proofs/granville-smooth-intervals/tree/2ddb40ee5b7756eb9108bd92e940d1b3c9c5531a) 的解析输入和 A 线固定间距二点律的既有复核。预印本作者 lXiaoSel1，v1。下文的论证不以 Granville 主定理为已证定理。它只调用该稿第 2、3 节及附录 A 的相关估计。各条应用均保留其输入的证据等级。没有作全球优先权主张。

## 1　两个问题的量词

[主文](https://github.com/Goldbach-Proofs/granville-smooth-intervals/blob/2ddb40ee5b7756eb9108bd92e940d1b3c9c5531a/paper/granville.tex#L28-L50)主张每个足够大的实数 $x$ 和预先固定的 $\alpha>0$ 对应的 $(x,x+\sqrt x]$ 内必有一个 $x^\alpha$ 光滑数。[附稿](https://github.com/Goldbach-Proofs/granville-smooth-intervals/blob/2ddb40ee5b7756eb9108bd92e940d1b3c9c5531a/paper/counting.tex#L23-L32)把宽度改成任意固定 $c\sqrt x$，给出 $\gg_{\alpha,c,\epsilon}\sqrt x/(\log x)^{\log 2+\epsilon}$ 的个数下界。二者均只要求窗口里命中单个位置。没有相邻三个位置的主项。

A 线考察所有实数 $X\to\infty$。写 $S_a(n)=1_{\{P^+(n)\le X^a\}},\,P^+(1)=1,\ S=S_{1/2}$，且 $s_a=1+\log a$ 对 $1/2\le a\le1$，$s=s_{1/2}$。目标是

$$
 Q(X)=X^{-1}\sum_{2\le m\le \lfloor X\rfloor-1} S(m-1)S(m)S(m+1)
       \longrightarrow s^3=0.0288928480858\ldots .
$$

使用预印本的中间引理时应取 $x=X^2,\ N=X,\ \alpha=1/4$。如果把 $\alpha$ 取成 $1/2$，辅助标签会放宽到 $X$，对这里的数几乎没有筛选作用。

## 2　可以实用的两点引理

取 $0<l<u\le1$ 固定，$m\in(lX,uX]$ 兼顾上述截点。对两个固定且不同的整数偏移 $i,j$，固定 $1/2\le a,b\le1$ 和 $0<\delta<K<\infty$，有

$$
 \sup_{\delta\le |t|\le K}
 \left|\frac1X\sum_m S_a(m+i)S_b(m+j)e(tX^2/m)\right|=o(1),
 \qquad e(z)=\exp(2\pi i z).                                      \tag{1}
$$

任一或两个标签均可去掉。原稿[引理 3.1](https://github.com/Goldbach-Proofs/granville-smooth-intervals/blob/2ddb40ee5b7756eb9108bd92e940d1b3c9c5531a/paper/granville.tex#L102-L130)字面只讲固定非零整数频率与共同阈值。以下给出推广所需的检查。

不妨 $i<j$，取 $h=j-i,\ T=2\pi t X^2/h$。两函数 $S_a(n)n^{-i_{\rm im}T}$ 与 $S_b(n)n^{i_{\rm im}T}$ 完全乘性，模不超过 1，$i_{\rm im}=\sqrt{-1}$。在每个固定素数上的乘积最终为 1。用 [附录 A 的 (A) 到 (B)](https://github.com/Goldbach-Proofs/granville-smooth-intervals/blob/2ddb40ee5b7756eb9108bd92e940d1b3c9c5531a/paper/granville.tex#L172-L190)。该处 (A) 仅施加在第一函数上。取 $U=CX$ 且 $C>0$ 固定，先固定足够大的 $L$，再令 $X\to\infty$。原稿 [引理 2.1](https://github.com/Goldbach-Proofs/granville-smooth-intervals/blob/2ddb40ee5b7756eb9108bd92e940d1b3c9c5531a/paper/granville.tex#L81-L100) 可用，因为 $|T|\asymp X^2$，第一阈值对应 $\alpha=a/2$，MRT 的模数上限至多 $(2L)^5$。于是 (1.2) 的距离项、随 $X$ 的误差均消失，剩下 $O((\log L)L^{-.995})\ll L^{-.8}$。故每个这样的 $L$ 最终满足 (A)，常数独立于 $L$。删去某个标签时用 1 代替相应的乘性函数部分。对任意选择的频率序列 $t=t_X$ 都可使用同一论证。

按两前缀相减，并把变量改为 $n=m+i$，相位为

$$
 \frac{T}{2\pi}\log\frac{m+j}{m+i}
 =\frac{tX^2}{m}-\frac{t(i+j)}{2(m/X)^2}+O_{l,i,j,K}(X^{-1}).
$$

在两外端 $i=-1,j=1$ 情形中间修正项恰为零。一般情形补上连续乘子，其对 $m/X\in[l,u]$ 的连续模一致，可用预先固定的分段常数逼近。若 (1) 失败，取相应坏序列，与上述结论矛盾。这里未把移位差改成随 $X$ 增长的量，也没有声称有幂节省。

**已有输入的直接重建。** 在增长稿式 (1) 取 $\ell=1$，$\chi(n)=n^{-i_{\rm im}T}$，$\Phi(b_L(n))=S_a(n)$。所剥离的素数都不超过 $\exp L<\sqrt X$，故该等式逐项成立。右端用 $n^{i_{\rm im}T}(S_b(n)-s_b)$ 加 $s_b n^{i_{\rm im}T}$ 两项。固定 $h$，有 $X^{1.1}\le |T|\le X^3$ 且 $Y\asymp X$。于是乘上连续修正项之前就有 $O(L^{-\zeta})$ 的归一误差。修正项在 $[l,u]$ 的总变差有统一上界，分部求和保留该量级。前段 $m<lX$ 后续只按有界性舍去。这条推导没有使用 Granville 的附录 A。

设 $J\subset\mathbb R/\mathbb Z$ 是固定长度正的区间。在满足 $\{X^2/m\}\in J$ 的整数上，任一上述单点、二点的条件比例分别趋于 $s_a,\ s_a s_b$。事实上非零整数频率由 (1) 处理，零频率由已有二点律处理。对 $Y=\lambda X$ 的前缀，$X^a$ 与 $Y^a$ 的切换损失至多 $O_\lambda(X\sum_{p\text{ 在两阈值间}}1/p+1)=o(X)$，固定平移只损失 $O(1)$ 项。三角多项式逼近与区间的连续上下包络给出所述比例。分母为 $(u-l)|J|X+o(X)$。全前缀取 $l\downarrow0$，最前 $lX$ 项的绝对费用至多 $lX$。不允许令 $|J|$ 随 $X$ 任意缩小。

## 3　在真实三个位置上能拿到多强

在上述筛选内取均匀 $m$，设 $L=S(m-1),R=S(m+1),M=S_\gamma(m)$，$1/2\le\gamma\le1$。逐点有 $LMR\ge LR-L(1-M)$。两个期望均已确定，于是

$$
 \liminf\Pr(L=M=R=1)\ \ge\ \max(0,s^2+s\log\gamma).                \tag{2}
$$

当 $\gamma>2/e$ 时严格为正。取 $\gamma=3/4$ 得 $0.005882597764\ldots$。只用这三个位置的单点和二点率，无法越过该门槛。令 $r=s_\gamma,\ z=\max(0,s^2-s(1-r))$，按 $(L,M,R)$ 排列的八格概率可取

$$
 \begin{array}{c|cccccccc}
 &111&110&011&101&100&001&010&000\\\hline
 &z&sr-z&sr-z&s^2-z&s-sr-s^2+z&s-sr-s^2+z&r-2sr+z&1-2s-r+2sr+s^2-z
 \end{array}
$$

前七项依定义非负。最后一项为 $(1-2s)(1-r)+s^2-z\ge0$。它们和为一，单点、二点率都正确。令相位另取独立均匀变量，仍满足各固定相位区间的这部分统计。此模型只证这组边际信息不足，未模拟整数的乘性或所有移位。真实的三连已有正下密度纸证。

**更贴近原稿的一项用途。** 每个固定 $c>0$，取 $X/2<m\le X$，记所有正整数 $k$ 中 $X^2<mk\le X^2+cX$ 的个数为 $w_X(m)$。它恰为 $\lfloor \{X^2/m\}+c/(m/X)\rfloor$。固定区域上有界，跳跃集合二维面积为零。上面的区间结论给出 $m/X$ 与小数部分的联合矩形极限，故可用黎曼上下和取该权。其平均因子为

$$
 \int_{1/2}^1\int_0^1 \lfloor v+c/u\rfloor\,dv\,du=c\log2 .
$$

所以沿全体尺度有

$$
 \sum_m w_X(m)S(m-1)S(m+1)=(s^2 c\log2+o(1))X .
$$

再要求 $P^+(m)\le X^{3/4}$，上述总数除以 $X$ 的下极限至少 $0.0040775060545\,c$。每个 $m$ 最多对应 $\lceil2c\rceil$ 个 $k$，故仍有正比例的不同 $m$。这里计的是**有序因子对**，既没要求 $k$ 光滑，也没把 $mk$ 当作互异计数。此处组合的具体用途在于对每个这样的短乘积窗给出两端统计。若连乘积窗也去掉，(2) 就是旧二点律的直接结果。

## 4　离精确比例还差哪一步

三点目标等价于

$$
 \frac1X\sum_m B_m C_m\to0,\qquad
 B_m=(S(m-1)-s)(S(m+1)-s),\quad C_m=S(m)-s .
$$

等价性只用已有单点、二点率展开。哪怕把式 (1) 的三项逐一套给 $B_m$ 和 $C_m$，也不能把两列的点乘替换成两个均值的乘积。原稿 (A) 的第二列需要完全乘性，而 $m\mapsto S(m-1)S(m+1)$ 不具有此性质。取非零频率渐近到零时，固定频带的一致性也不够。[频率检验](band.zh.md)给出可复算的门槛和能否继续的判据。

[仓库形式化清单](https://github.com/Goldbach-Proofs/granville-smooth-intervals/blob/2ddb40ee5b7756eb9108bd92e940d1b3c9c5531a/FORMALIZATION.md)及 [Results.lean](https://github.com/Goldbach-Proofs/granville-smooth-intervals/blob/2ddb40ee5b7756eb9108bd92e940d1b3c9c5531a/Results.lean#L7-L22)显示主目标只是 Prop 定义。六个社区 Lean 输入有出处，不等于主定理、附稿或本应用已通过 Lean。
