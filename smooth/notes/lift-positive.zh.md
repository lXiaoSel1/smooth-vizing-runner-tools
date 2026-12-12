# A　用一条正实参数序列检验普通三连

> [本线工具目录](../README.md) · 2026-12-12 数学工作稿。原有试验和状态说明按当时范围阅读，引用外部定理时仍需核对假设。

本页把完整三连所需的有号估计换成一族实正的完全乘性权。这些权在原区间上都可任意接近 1，只用固定正参数，且不需要在判据中选取任何素数区间或除数上限。实际两点项由[计数向量稿](lift-vector.zh.md)支付。仍需控制三点项。本页另给出该项的第一个可能非零的系数。

## 1　两个充分条件

记 $L=\log X,\ \mathcal I=\{2,\ldots,\lfloor X\rfloor-1\}$，$\mathbb E$ 为在 $\mathcal I$ 的均匀平均。对素数 $p\le X$ 置 $u_p=\log p/L$，对 $0<t\le1/4$ 定义实完全乘性权

$$
 H_t(p)=(1-tu_p)^{2-t}
$$

并在 $p>X$ 处取 1。对所有 $n\le X$，有 $(1-t)^{2-t}\le H_t(n)\le1$。这由 $\sum_p v_p(n)u_p\le1$ 和 $\log(1-tu)\ge u\log(1-t)$ 得到。记

$$
 H_{t,j}^{\,0}(n)=H_t(n+j)-\mathbb E H_t(n+j),\quad
 T_X(t)=\mathbb E\,H_{t,-1}^{\,0}(n)
           H_{t^{\sqrt2},0}^{\,0}(n)H_{t^{\sqrt3},1}^{\,0}(n).
$$

若有一条固定实数序列 $t_i\downarrow0,\ 0<t_i\le1/4$，满足

$$
   \forall D>0,\qquad \limsup_{X\to\infty}|T_X(t_i)|=O_D(t_i^D)
            \quad(i\to\infty),                                     \tag{1}
$$

则原始普通三连率趋于 $(1-\log2)^3$。特别地，对每个固定 $i$ 证明 $T_X(t_i)=o(1)$ 即足够。也可用

$$
 \mathbb E H_t(n-1)H_{t^{\sqrt2}}(n)H_{t^{\sqrt3}}(n+1)
  -(\mathbb E H_t(n-1))(\mathbb E H_{t^{\sqrt2}}(n))(\mathbb E H_{t^{\sqrt3}}(n+1))
$$

代替 $T_X(t)$。这里 $\mathbb E$ 始终只按原始 $n$ 取平均。

另一个充分条件只改变中间位置。令 $S(n)=1_{\{P^+(n)\le\sqrt X\}},\ s=1-\log2,\ B(n)=(S(n-1)-s)(S(n+1)-s)$。在 (1) 中单独把 $T_X(t)$ 换成

$$
                    Q_X(t)=\mathbb E\, B(n)H_t(n)                   \tag{2}
$$

也足够。两条充分条件可择其一。消去每一固定正参数下的三点误差比只给出单一平方根截点的精确比例更强，本文没有反向蕴含。

## 2　可直接控制的部分

对 $0<t\le1/4$，$0\le1-H_t(p)\le2u_p$。因此

$$
 \sum_{p\le X}\frac{1-H_t(p)}p=O(1),\qquad
 \sum_{p\le\exp(2L_1)}\frac{1-H_t(p)}{p-1}\ll L_1/L,\qquad L_1=L^{1/A}.
$$

先把 $p\le\exp(2L_1)$ 的函数值改成 1，所得函数由计数向量稿的 $b_{L_1}$ 决定。一个位置用该稿 (2) 的粗部权，另一位置用实完全乘性标签，复原费用由该稿 (3) 给出。故任意两处不同位置和任意两参数 $0<t,t'\le1/4$，有

$$
                    |\mathbb E H_{t,i}^{\,0}H_{t',j}^{\,0}|
                      \ll L_1^{-\zeta}+L_1/L .
$$

这里固定移位至多 2，边界费用 $O(1/X)$。这证明第一个条件的两种写法相容。普通二点输入另给 $\mathbb E B=o(1)$ 及 $\mathbb E S(n+i)S(n+j)=s^2+o(1)$ 于固定不同位置。

对 $P_2(m)=\sum_{p\mid m}v_p(m)u_p^2$，在 $1\le m\le X$ 一致有

$$
 \log H_t(m)=-2t\frac{\log m}L
       +t^2\left(\frac{\log m}L-P_2(m)\right)+O(t^3).
$$

这是因为每个正整数 $k$ 都有 $\sum v_p u_p^k\le1$。按 $m=n+j$ 平均时，$\log m/L$ 与 1 的平均绝对差为 $O(1/L)$。先固定 $t$ 再送 $X\to\infty$，令 $P_{2,j}^{\,0}(n)=P_2(n+j)-\mathbb E P_2(n+j)$，得

$$
 \begin{split}
 T_X(t)&=-t^{2(1+\sqrt2+\sqrt3)}
           \mathbb E\prod_{j=-1}^1 P_{2,j}^{\,0}(n)
             +O(t^{2(1+\sqrt2+\sqrt3)+1})+o_X(1),\\
 Q_X(t)&=-t^2\mathbb E B(n)P_2(n)+O(t^3)+o_X(1).
 \end{split}                                                       \tag{3}
$$

故在 (1) 的口径下，第一条已有 $O(t^{2(1+\sqrt2+\sqrt3)})$，第二条有 $O(t^2)$。这两个固定幂均不足以达到全部阶数。式 (3) 明确给出尚未消掉的首个候选系数。

## 3　参数延拓为何足够

令 $\mathcal D=\mathbb C\setminus[1,\infty)$。在 $\mathcal D$ 内取主支对数，令

$$
 A_z(m)=\sum_{p\mid m}v_p(m)\operatorname{Log}(1-zu_p),\qquad
 H_z(m)=\exp((2-z)A_z(m)).
$$

任意固定紧集 $K\subset\mathcal D$ 上有 $|\operatorname{Log}(1-zu)|\ll_K u$ 于 $0\le u\le1$，由对 $u$ 求导即得。故 $m\le X$ 时 $|A_z(m)|+|H_z(m)|\ll_K1$。将三处参数暂独立，令

$$
       \mathcal T_X(z_1,z_2,z_3)=
       \mathbb E H_{z_1,-1}^{\,0}H_{z_2,0}^{\,0}H_{z_3,1}^{\,0}.
$$

这族全纯函数在 $\mathcal D^3$ 上局部一致有界。由紧子多圆盘上的 Cauchy 估计及对角抽列，每个 $X\to\infty$ 子列都有在紧集上一致收敛的子子列，极限全纯。

若 (1) 成立，每个这样的极限 $T$ 都满足

$$
             T(t_i,t_i^{\sqrt2},t_i^{\sqrt3})=O_D(t_i^D)
               \quad\text{对每个固定 }D>0 .
$$

将 $T$ 在原点展开，限制到该曲线后各幂指数为 $a+b\sqrt2+c\sqrt3$，$a,b,c$ 非负整数。因 $1,\sqrt2,\sqrt3$ 在有理数上独立，各指数互异，每个有界区间只有有限项。若有非零系数，取其最小指数 $d_0$，除以 $t_i^{d_0}$ 后收敛到这个非零系数。其余项趋零可由任一充分小固定 $t_0>0$ 处的绝对收敛控制。这与 $D>d_0$ 矛盾。故 $T$ 在原点邻域为零，再逐变量延拓得 $T\equiv0$。每个子列极限相同，故
$\mathcal T_X(z_1,z_2,z_3)\to0$ 于任意固定三参数。对 (2) 用同一单变量论证，则 $\mathbb E B(n)H_z(n)\to0$ 于每个固定 $z\in\mathcal D$。

## 4　从复平面边界读出真实素数截点

对 $0<\epsilon<1/100$，取 $z=2+i\epsilon$，定义实数

$$
          J_\epsilon(m)=-\frac1\pi\Im\frac{H_z(m)-1}{2-z}.
$$

有绝对常数界 $|J_\epsilon(m)|\ll1$，且对于 $J(m)=1-S(m)$、
$j=-1,0,1$，

$$
       \mathbb E|J_\epsilon(n+j)-J(n+j)|
                \ll\sqrt\epsilon+1/\log X .                         \tag{4}
$$

确实 $u_p\le1/3$ 的部分对 $A_z$ 贡献的模为 $O(1)$，虚部为 $O(\epsilon)$。$u_p>1/3$ 的项按重数至多两个，且 $|1-zu_p|\ge\epsilon/3$。于是 $|A_z|\ll1+\log(1/\epsilon)$，虚部仍绝对有界。由指数函数展开

$$
             \frac{H_z(m)-1}{2-z}
                    =A_z(m)+O(\epsilon(1+\log^2(1/\epsilon))).
$$

若所有 $|u_p-1/2|>\sqrt\epsilon$，大于 $1/3$ 的这些项的辐角各为 $-\pi 1_{u_p>1/2}+O(\sqrt\epsilon)$。至多一项超过 $1/2$，其重数为 1。可能落在例外带的整数比例，由带内素数倒数和至多 $O(\sqrt\epsilon+1/\log X)$，包括恰在端点的素数。故有 (4)。

固定 $\epsilon$ 时，中心化的 $J_\epsilon$ 是同位置 $H_z,H_{\bar z}$ 中心化后的固定线性组合。由 §3，(1) 推出三个这样的中心化 $J_\epsilon$ 乘积均值趋零。用 (4) 及一致有界性，先 $X\to\infty$ 后 $\epsilon\downarrow0$，得到三个真实中心化 $J$ 的乘积均值趋零。加上二点输入即得普通三连比例。若使用 (2)，则 $\mathbb E B=o(1)$ 和 §3 给 $\mathbb E B(n)J_\epsilon(n)\to0$，再用 (4) 得 $\mathbb E B(n)J(n)\to0$，结论相同。

这一步只需要紧域内的极限，不能将 $\epsilon$ 事先定成随 $X$ 急降的量。(1) 检验中任意一个固定幂次的控制都还可能留下更高阶项。对真实序列，本文尚无超越 (3) 中首个可能三点系数的消去。
