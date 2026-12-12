# A　增长步长和同余类上的统一条件估计

> [本线工具目录](../README.md) · 2026-12-12 数学工作稿。原有试验和状态说明按当时范围阅读，引用外部定理时仍需核对假设。

## 1　可以单独引用的式子

按第 117 号稿取充分大的绝对常数 $A,W$，其中 $W\ge10,\ e^5 C_3/\sqrt W\le e^{-1}$。记

$$
 L=(\log X)^{1/A},\qquad \zeta=\frac{1}{1200W},\quad
 I=(\exp(L^{1/8}),\exp L],\qquad b_L(n)=n/\!\prod_{p\in I}p^{v_p(n)}
$$

（乘积取素数）。设 $X$ 为充分大实数，$C\ge1$ 固定，$|\log(Y/X)|\le CL$，$1\le h,\ell\le L$ 为整数，$b$ 为任意整数，$\sigma=\pm1$。设 $|\Phi|\le1$，$\chi$ 为处处模一的完全乘性函数。令

$$
 G(n)=\Phi(b_L(n))\chi(n),\quad
 f_\theta(n)=1_{\{P^+(n)\le X^\theta\}}-(1+\log\theta)
 \quad(1/2\le\theta\le1).
$$

下式对所有这些参数一致（允许随 $X$ 改变），在整个求和中 $\chi$ 共用一个。取 $H=f_\theta$，也可取 $H(n)=n^{iT}f_\theta(n)$ 或 $n^{iT}$，后两种要求 $X^{1.1}\le |T|\le X^3$。则

$$
 \boxed{\displaystyle
 \left|\frac1Y
 \sum_{\substack{1\le n\le Y,\ n\equiv b\pmod\ell\\ n+\sigma h\ge1}}
                  G(n)H(n+\sigma h)\right|
       \ll_C L^{-\zeta}+h L^{-.004}.}                                 \tag{1}
$$

因此 $h\le L^{.003}$ 时统一为 $O_C(L^{-\zeta})$。分母为全长 $Y$，改成按该类的长度归一须乘 $O(\ell)$。不要求 $h,\ell$ 互素或 $b$ 可逆。先固定其余参数，再按 $b_L(n)$ 对内和选相位，可将每个 $b_L(n)$ 所在的内和取绝对值后相加。$b_L$ 同时保留所有极小与所有较大的素因子及重数。

## 2　只把保留图换到步长一

设 $J_0=\lfloor\zeta\log L\rfloor,\ \eta=e^{-J_0},\ K=e^{4J_0}$。以下采用 007 §2 的**固定** $h_{\rm graph}=\ell_{\rm graph}=1$ 数据，按分段稿 §1删去填充库 $Q$ 中的 $p\le\exp(L^{1/8})$，在新库上重新定义 $S,w,\rho_j$ 及各截断。所用的删库论证见独审。关键的填充平方费用仍为 $O(1/L)$，因倾斜对数比特征函数在 $[-2,2]$ 由

$$
 O\!\left(\left(\frac{1+L^{1/8}|t|}{1+L|t|}\right)^{6/5}\right)
$$

控制，远段幂次 $21/20>1$。各中心库 $P_i$ 全在 $I$。每条边 $r=qd$ 的素因子与 $h\ell$ 互素。记 $w_q=4^{\omega(q)}$，$V_*$ 为各中心库倒数和之积，原格记为 $\mathcal S_j$。仍有 $S_0=\sum_{j,(q,d)\in\mathcal S_j}w_q/r\in[SV_*/2,SV_*]$。

先按从小到大的次序把标签记为 $A_0,A_1$，小端的目标余类为 $b'$（正向 $b$，反向 $b-h$），统一小端上界为 $Y$，代价 $O(h/Y)$。令 $T=0$ 对应未扭曲的 $H$，$u(r)=\overline{\chi(r)}r^{-iT}$。把 117 式 (3) 换成 $T_j=Ye^{j\eta}$ 和

$$
 \frac1{T_j}\sum_{1\le n\le T_j}\sum_{(q,d)\in\mathcal S_j}
 w_q1_{q\mid n}\prod_{p\mid d}(1_{p\mid n}-1/p)\,
  u(r)1_{n\equiv b'r\bmod\ell} A_0(n) A_1(n+hr).                 \tag{2}
$$

全整除项令 $n=rm$。因 $r$ 模 $\ell$ 可逆，余类复原。两标签抽去 $r$ 的乘性常数和 $u(r)$ 精确相消。截止 $Ye^{-\eta}<T_j/r\le Y$ 只损失 $O(\eta+1/Y)$ 的相对总权。全程不改变 $X$。

分别对 $0\le b_0<h$ 写 $n=hx+b_0$。在全部**图素数** $p\in Q\cup\bigcup P_i$ 上取同一个 CRT 解

$$
             h c_{b_0}\equiv b_0\bmod p,\qquad v=x+c_{b_0}.
$$

可取正解。对每个整数 $s$，$p\mid n+hs$ 当且仅当 $p\mid v+s$。所以 (2) 中的整除权在 $v,v+r$ 上逐点成为步长一的整除权。此时**直接在 $v$ 上定义** 007 的全部删除和保留条件，包括罕见事件。无需比较两种步长各自定义的罕见事件。向量取原来的 $A_i(h(v-c_{b_0})+b_0)$，无定义处以零延拓。CRT 只用于重写整除关系，未对任何标签作周期延拓或对整个图素数的周期取平均。

按以下四项核对巨大起点和自伴性。

* 每格每行的 $v$ 构成连续区间，长度 $N=T_j/h+O(1)\ge\exp(L^A/2)$。007 引理 3.1，源码第 24–40 行对任意区间位置及全部偏移一致。它的模数取 1。只比较截断状态所需的电路。$c_{b_0}$ 的大小不出现在误差中。引理 4.6 的证明，第 435–565 行去掉标签、相位和同余条件后，非负费用每格为相同的乘积模型费用加有限比较误差。每行乘 $N/T_j$，各行权重和为 $\lfloor T_j\rfloor/T_j\le1$。故对格求和仍只付 117 式 (7)，另有可忽略的指数小量。
* 写 $e(t)=\exp(2\pi i t)$。掩码用

$$
       \ell^{-1}\sum_{a\bmod\ell}e(an/\ell)e(-ab'r/\ell).
$$

因 $r=v'-v,\ n=h(v-c_{b_0})+b_0$，两个相位合起来按 $v,v'$ 分开，分别并入两端向量。把边标量 $u(r)$ 分成实、虚两份，分别在同一无向边的两个方向乘上相同的实数。每份仍是实自伴矩阵。007 定理 5.4，源码第 208–217 行对长度至少 $\exp(L^A/2)$ 的任意起点区间取平均。第 224–285 行的每个数值闭词只新增与起点无关、模至多 1 的标量，有限比较与逐词消去仍成立。后续正上界、行界不增。这一步与粗部稿 §2相同。恰在此处才按 $a$ 取平均，不要求各 $a$ 或各 $\chi$ 有共同的好起点集。
* 007 §8 原文从该矩界、逐块的行界及自伴性推出的好块范数与坏块比例原样适用。令 $M=\lceil e^{103L}\rceil$。区间若为 $v_0+1,\dots,v_0+N$，取块起点 $v_0,\dots,v_0+N-1$；(8.9) 的两向量均方各至多 $2MS$，直接由 §3 的截断权推论逐偏移相加，任意标签仅用模至多 1。按 117 §3 的光滑正方向截取后再合并实虚两份，原来的两个端点标签不需对称。
* 将 $v$ 减去 $v_0$ 只用于数覆盖次数。内点 $M\le v-v_0\le N$ 被 $M-r$ 个块覆盖，首尾异常位置合计至多 $2M$。依 (8.10)–(8.13) 的绝对行界，归一化的边界费至多

$$
 O\!\left(K5^{400\log L}(8W)^{J_0}
         (e^{100L+1}/M+M/N+1/N)/L\right)\ll e^{-L}.
$$

这里位移是 $r$，没有将 $hr$ 误当成原矩阵的位移。行权重和及 Fourier 平均都至多 1。因此每格保留项仍为
$O(SK(C_3\sqrt W)^{J_0}/L+e^{-L})$。

## 3　部分整除项仍在原尺度上估

每个非空的替代档集写 $d=d't$，其中 $t$ 取自替代档。固定 $q,d',j$，在 (2) 中先抽去 $qd'$，得 $Z=T_j/(qd')$ 及

$$
 Z^{-1}\sum_{k\le Z}\sum_{t\in\mathcal T}\frac{u(t)}{t}
      1_{k\equiv b't\bmod\ell} A_0(k)A_1(k+ht).
$$

如 117 §2 切成至多两个 $[D,2D)$，$D\ge\exp(L^{.995})/2,\ \log D\le2L,\ |\log(Z/X)|\le (C+103)L$。将 $H$ 所在的位置改记为 $k'$。若在右边，令 $k'=k+ht$，改回 $1\le k'\le Z$ 只损 $O(hD/Z)$，$G$ 非正处延拓为零。于是两端为 $H(k')G(k'+\varepsilon ht)$，其中 $\varepsilon=\pm1$，条件变成 $k'\equiv b''t\bmod\ell$，$b''=b'$ 或 $b'+h$。

每个 Fourier 模式 $a\bmod\ell$ 在 $H$ 上只多一个固定加性频率，位移核是

$$
 B(\varepsilon h\xi-ab''/\ell),\qquad
 B(\omega)=\sum_{t\in\mathcal T}u(t)e(t\omega)/t .
$$

由 007 引理 4.2，$\|B\|_\infty\ll L^{-.99}$，$\int|B|^4\ll D^{-1}L^{-3.96}$，四次矩展开逐个加性等式取绝对值即可。复合映射保持圆上的均匀概率。故这里也按 $a$ 平均，无需逐类收费。

把 $k'=s+m$ 对 $1\le m\le D$ 平移平均，另一端的短和用 $1-2hD\le m'\le(1+2h)D$，通过对 $\xi$ 积分选出 $m'=m+\varepsilon ht$。起点改为 $1\le s\le Z$ 再费 $O(D/Z)$。在 $|B|\le L^{-1.005}$ 上 Parseval 给 $O(\sqrt hL^{-1.005})$。余下弧的测度至多 $O(D^{-1}L^{.06})$。用 $G$ 端的 $O(hD)$ 和 117 短和式 (2) 在 $H$ 端固定频率的平均 $O(DL^{-.09})$，归一后为
$O(hL^{.06-.99-.09})=O(hL^{-1.02})$。高 $T$ 情形用粗部稿 §3及独审；$\theta\ge1/2$ 时短段分解的小素数均不过门槛，删去的素数倒数和一致为 $O_C(1)$，同一证明适用。

合计并除以 $S_0$，117 式 (9) 的各项中只有部分项须替换为
$O(h2^{J_0}\eta^{-1}L^{-.005})=O(hL^{-.004})$；其余为 $O_C(e^{-J_0})$。这证明 (1)。全文没有在 $c_{b_0}$ 附近调用任何短和输入。

## 4　真实内段和增长三角

沿用三角稿的 $0<\delta<1/4,\ \alpha=1/2+\delta,\ \beta=1-\delta,\ J=f_\beta-f_\alpha+\kappa,\ \kappa=\log(\beta/\alpha)$。改用确定的

$$
 B_0=L^{\zeta/100},\qquad \mathcal P=\{p\text{ 奇素数}:\log B_0<p\le B_0\},
 \qquad \lambda=\sum_{p\in\mathcal P}1/p\longrightarrow\infty.
$$

在 $p\mid m-1,\ q\mid m+1$ 上置 $A'=p+q,\ B'=p-q,\ 2pq w_{pq}=A'm+B'$。以下 $m$ 均在 $2\le m<\lfloor X\rfloor$，$\mathbb E$ 按 $1/X$ 归一。

**单锚点可保留完整段外信息。** 对每个 $\sigma=0,\pm1$ 均有

$$
 \sum_{p\ne q\in\mathcal P}
 \ \sup_{\Phi,\chi}\left|
 \mathbb E\,1_{\{p\mid m-1,\ q\mid m+1\}}\,
     \Phi(b_L(m+\sigma))\chi(m+\sigma)(J(w_{pq})-\kappa)
              \right|\ll B_0^3 L^{-\zeta}.                             \tag{3}
$$

指示不成立时被积式取零。令 $n=A'(m+\sigma)$，只需对模 $A'pq$ 的一类用 (1)。位移 $B'-A'\sigma\ne0$，模至多 $2B_0$。$J(w_{pq})=J(n+B'-A'\sigma)$，$b_L(n)=A'b_L(m+\sigma)$，$\chi(A')$ 为单位常数。按原 $X$ 归一只多 $O(B_0)$，端点费 $O(B_0/X)$。对 $\sigma=0$，可在 $\Phi$ 内直接限制原真中点 $J(m)=1$；对 $\sigma=\pm1$，可保留该侧完整光滑指标。未证明同时条件于这三个锚点。

**三角稿中全部三条二阶矩也对该增长速率成立。** 两条不同边的四项整除条件若相容，合为模 $M\le B_0^4$ 的一类。写 $m=m_0+Mk$，$1\le m_0\le M$，每个 $w_i=a_i k+b_i$，其中 $1\le a_i\le B_0^5,\ |b_i|\le2B_0^5$。两根相异，故 $1\le|a_2b_1-a_1b_2|\le4B_0^{10}$。将两处分别乘以 $a_2,a_1$，用 (1) 对模 $a_1a_2$ 的一类估计，取 $G=J-\kappa$（由 $b_L$ 决定），另一端用两个 $f_\theta$ 相减。截止为 $Xa_1a_2/M+O(B_0^{10})$，首尾调整 $O(B_0^{10})$ 个整数，按原 $X$ 归一每对交叉项至多 $O(B_0^{10}L^{-\zeta})$。对角项由
$(J-\kappa)^2=\kappa(1-\kappa)+(1-2\kappa)(J-\kappa)$
及 (3) 即得。总误差 $O(B_0^{14}L^{-\zeta})=O(L^{-\zeta/2})$，包含 CRT 计数取整费用。

因此三角稿式 (3)–(4)的好集、匹配和无放回公式可取此明确的 $B_0(X)$。坏点质量 $O_\delta(\lambda^{-1/4})$，好点可匹配至少 $\lambda-O_\delta(\lambda^{7/8})$ 对互异行列。$k=\lfloor\lambda^{1/3}\rfloor$ 时无放回公式的最终加性误差为 $O_\delta(\lambda^{-1/4})$，因好点上的相对误差至多 $O_\delta(k\lambda^{-3/4}+k^2/\lambda)$。各互异大素数仍是真实整数的大素数，排除碰撞只需 $4B_0^2<X^\alpha$。这项转移没有给出 $D_\delta=\mathbb E J(m) f_{1/2}(m-1) f_{1/2}(m+1)=o(1)$。
