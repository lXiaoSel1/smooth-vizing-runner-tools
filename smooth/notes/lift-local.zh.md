# A　放大后的真实素因子标记在短区间上允许逐段选频

> [本线工具目录](../README.md) · 2026-12-12 数学工作稿。原有试验和状态说明按当时范围阅读，引用外部定理时仍需核对假设。

本页处理联合标记稿中不同乘数的共同放大 $m=e\ell qr$。放大后有 $m\le2XQ,\ q,r\in[Q,2Q)$，每一处需要读取的是 $m+h q$ 等整数。对一般 $m$ 而言可能超过 $X$，须把最大素因子事件延拓成除数和。本文证明该延拓在长度 $\asymp Q$ 上的局部加性傅里叶最大值趋零，允许每个起点选择不同频率。

外部输入为 [Matomäki–Radziwiłł–Shao–Tao–Teräväinen，Higher uniformity of arithmetic functions in short intervals II，v2，定义 4.1、定理 4.2(iii)](https://arxiv.org/html/2411.05770v2#S4) 及[同文引理 3.2、3.5(iv)](https://arxiv.org/html/2411.05770v2#S3)，另用[逐模素数逆元和定理 3](https://www.imo.universite-paris-saclay.fr/~etienne.fouvry/Fou-Shpar-Ternary-form.pdf#page=11)。本页核对这些外部定理的实际消费条件，未复验整篇外部证明。与117 的固定频率式相比，这里起点平均在取频率最大值之后，且放大区间按 $XQ$ 而非 $X$ 计。

## 1　结论与短乘数的插入

固定 $0<\delta<\eta<.045,\ X^\delta\le Q\le X^\eta,\ Y\asymp XQ,\ H\asymp Q$ 为短段长度，取 $H$ 整数。$I\subset(.5,.501]$ 是固定半开区间，

$$
 Z(n)=\sum_{p\in I_X}(1_{p\mid n}-1/p),\qquad
 I_X=\{p\ {\rm prime}:\log p/\log X\in I\}.
$$

则对所有这样的尺度一致有

$$
 \boxed{\quad \frac1{YH}\sum_{Y\le x\le 2Y}
       \sup_{\alpha\in\mathbb R}
       \left|\sum_{x<n\le x+H} Z(n)e(\alpha n)\right|=o(1).\quad}      \tag{1}
$$

这里 $e(u)=\exp(2\pi i u)$，$x$ 按整数计，等价地可按实起点积分，端点误差 $O(1/Y)$。所有 $n\le 4Y$ 上 $|Z(n)|\le3$，因三枚不同大素数的积超过 $4Y$。

固定 $\beta=\min(\delta/100,.0001)$，先取任意固定 $0<\kappa<\beta/2$。令

$$
  \mathcal B=\{p\ {\rm prime}:Y^\kappa<p\le Y^\beta\},\quad
  \omega(n)=\sum_{p\in\mathcal B}1_{p\mid n},\quad
  S=\sum_{p\in\mathcal B}1/p,\qquad f(n)=Z(n)\omega(n).
$$

在 $[1,4Y]$，$\omega(n)=O_\kappa(1)$。逐个和逐对整除计数给
$\sum_{n\le4Y}(\omega(n)-S)^2\le4YS+O(Y^{2\beta}(1+S))$。因此在 (1) 中用 $f/S$ 换 $Z$ 的平均代价 $O(S^{-1/2})+o(1)$，主常数与 $\kappa$ 无关。$S\to\log(\beta/\kappa)$。只需先对每个固定 $\kappa$ 证明 $f$ 满足 (1)，最后令 $\kappa\downarrow0$。

因库中素数都小于 $\sqrt X$，有 $Z(pn)=Z(n)$，所以 $f=1_{\mathcal B}*Z$ 恰是 Dirichlet 卷积。作为第二系数可把 $Z$ 截到 $n\le4Y$，不改变所用区间，并在全体整数上有界。

## 2　任意固定频率的幂次界

先证对任意 $1\le s\le 2H$ 及区间 $J_0\subset[Y/2,3Y]$，

$$
        \sum_{n\in J_0} f(n) f(n+s)\ll_{\kappa} Y X^{-.005}.          \tag{2}
$$

展开两个 $\omega$，给定 $b_1,b_2\in\mathcal B$，若相容，则 $n$ 落在 $d=[b_1,b_2]\le X^{.001}$ 的一个类。保留 $b_1=b_2$ 的可能性。取 $p\in I_X$ 使 $p\mid n$，则 $n+s$ 在模 $pd$ 的一个确定类，上述类与模数的公因数 $g\mid d$，因为 $0<s<p$。除去 $g$ 后是模 $M=pd/g$ 的单位类 $B$。对 $r\in I_X,\ r\ne p$，计 $r\mid n+s$ 等同计

$$
         u=(n+s)/(g r)\equiv B\bar r\bmod M .
$$

上端可超过 $M$，此时每个完整周期给精确一项，只有不足一周期的部分产生非恒定频率。

给定 $p,d$，把 $r$ 区间按相邻端点比 $1+X^{-.006}$ 切分。对每块分别把 $u$ 的上下端用该块极值夹住。固定端点后，离散区间 Fourier 级数中非零频率 $j$ 的系数 $O(1/|j|)$，$|j|\le M/2$。若 $p\nmid j$，约分后的模仍含 $p$，位于 $(\sqrt X,X^{.502}]$。按逐类稿 §2取 $r$ 前缀差和倍长段，低于 $X^{.44}$ 的平凡计，更长的段上应用 Fouvry–Shparlinski 定理 3。两项主幂为至多 $X^{.501\cdot15/16}$ 及 $X^{.502/4+.501\cdot2/3}$，加任意充分小的固定幂与对数仍低于 $X^{.470}$。若 $p\mid j$，平凡总费至多 $O(X^{.501}\log X/p)$。故每块固定端点的总误差 $\ll X^{.470}$。整数取整只需每个 $r$ 付 $O(1/M)$。夹逼主项费用在每个 $p,d$ 下至多 $O(Y X^{-.006}/(pd))$。

按 $p,b_1,b_2$ 总计，非恒定项至多 $X^{.470+.006+.501+.001+o(1)}$。因
$\sum_{b_1,b_2}1/[b_1,b_2]\le S^2+S$，夹逼代价 $O_\kappa(Y X^{-.006})$。两单边整除计数、补回 $p=r$ 的主项及取整费用一共 $O_\kappa(X^{.503}+Y/\sqrt X)$。中心化后主项相消，得到 (2)。

于是对长度 $H'\le H$ 的任何固定子段及任意固定 $\alpha$，展开平方并按差 $s$ 分组，有

$$
   \frac1Y\sum_{Y\le x\le2Y}\left|
       H^{-1}\!\sum_{x+a<n\le x+a+H'} f(n)e(\alpha n)\right|^2
       \ll_\kappa H^{-1}+X^{-.005},\quad 0\le a\le H-H'.              \tag{3}
$$

同点只用 $f=O_\kappa(1)$。频率、偏移和子段长度可以随 $X$ 选，但在这一步须先于起点确定。

## 3　共同乘性相位的排除

令 $\mathcal L=\log Y$。对每一固定 $A,C>0$、每个 $|T|\le Y^3$，除 $O_{\kappa,A,C}(Y\mathcal L^{-A})$ 个整数起点外有

$$
  \sup_{\substack{J\subset(x,x+H]\ {\rm 区间}\\
                   1\le b\le\mathcal L^C,\ a\bmod b}}
       \left|\sum_{\substack{n\in J\\ n\equiv a\bmod b}} f(n)n^{iT}\right|
                     \ll_{\kappa,A,C} H\mathcal L^{-A}.              \tag{4}
$$

例外集可依赖 $T$，无需同时控制所有 $T$。两个端点可先按步长
$\lfloor H/\mathcal L^{A+3}\rfloor$ 的整数格取整，费用 $O_\kappa(H\mathcal L^{-A-3})$。只需多项式对数个固定子段，非空格段长度 $H_1\ge H/(2\mathcal L^{A+3})$。在以下两步所需对数幂均可预先放大。

若 $|T|\le(Y/H)Y^\beta$，则

$$
 n^{iT}=x^{iT} e\!\left(\frac{T(n-x)}{2\pi x}\right)
               +O(Y^\beta H/Y).
$$

线性频率可在长 $O(Y^\beta/H)$ 的固定区间上按步长 $1/(H\mathcal L^{A+3})$ 取网格，替换费用按 $n-x$ 计。再用加性特征展开余类，全部新增频率的数目至多 $Y^\beta\mathcal L^{O_{A,C}(1)}$。式 (3) 的平方界对这些网格点求和并用 Chebyshev，有固定幂节省，因为 $Y^\beta (H^{-1}+X^{-.005})\ll X^{-c_\delta}$。

若 $|T|>(Y/H)Y^\beta$，按 $f=1_{\mathcal B}*Z$ 把素数轴切成 $p\sim M$ 的 $O(\log Y)$ 块，端点可截。对 $n=pv\equiv a\bmod b$，按 $p,v\bmod b$ 分开，至多 $\mathcal L^{2C}$ 组。每组系数是

$$
 A(p)=1_{\{p\in\mathcal B,\ p\text{ 在指定类及块内}\}}p^{iT},\qquad
 B(v)=1_{\{v\text{ 在指定类},\ v\le4Y\}} Z(v)v^{iT}.
$$

两者均受固定除数函数幂控制。取任意充分大的固定 $D$，令 $W=\mathcal L^D$。对所有 $|t|\le YW/H_1$，有
$|T-t|\ge |T|/2$ 且 $|T-t|\le Y^4$。因 $M\ge Y^\kappa/2$，这段范围在 $M$ 的任意固定对数幂之上且不超过 $M^{10/\kappa}$。故同文引理 3.2 的 $\Lambda$ 版本给出

$$
       \sup_{|t|\le YW/H_1}
            \left|\sum_{p\sim M}A(p)p^{-1-it}\right|\le W^{-1/3}.
$$

这里该引理的星号允许在素数轴上取算术级数的截段。选其参数大于 $10/\kappa$ 并足以支付 $D$；素数幂的费用 $O(M^{-1/2}\log^2 M)$，再分部求和除去 $\log p$。

以 $\varepsilon=\kappa/4$ 用引理 3.5(iv)。有 $Y^{2\varepsilon}\le H_1,\ Y^\varepsilon\le M\le H_1Y^{-\varepsilon}$，且 $W\le Y^{\varepsilon/1000}$。每组短和至多 $H_1/W^{1/10}$，除去测度
$O(Y\mathcal L^{O(1)}/W^{1/10})$ 的例外集。子段起点平移至多 $H$，用 $[Y,2Y]$ 及 $[2Y,4Y]$ 两个区间覆盖（后一段相应将引理的尺度换为 $2Y$ 并略增参数余量）。整数长度的和在每个单位起点半开区间内不变。取 $D$ 足够大支付全部网格、块、余类及例外并集，证明 (4)。

## 4　应用 Type II 逆定理

反设 (1) 对固定 $\kappa$ 的 $f$ 版本失败，则沿子列有正比例的起点分别存在 $\alpha_x$ 使短和模大于固定正倍数 $H$。取外部定理 4.2 的参数 $\Delta=\mathcal L^{-2}$，底空间为圆周，函数为 $u\mapsto e(u)$，次数和维数均为 1，$g_x(n)=\alpha_x n$。整个区间是星号最大值允许的一个进程。定义 4.1 的 Type II 系数平方及四次矩条件由两轴有界性满足，短轴在 $[Y^\kappa,Y^\beta]$。定理的第一种可能 $H\ll\Delta^{-O(1)}Y^\beta$ 不成立。因而有同一个

$$
 |T|\ll \mathcal L^{O_\kappa(1)}(Y/H)^2\le Y^3
$$

和某个 $b\le\mathcal L^{C_0}$，使至少 $Y\mathcal L^{-C_0}$ 个起点上的 $e(\alpha_x n)n^{-iT}$ 按模 $b$ 的总变差范数至多 $\mathcal L^{C_0}$，其中 $C_0$ 是固定常数。此处计整数时可在每个单位区间预选同一个 $\alpha_x$。对每个模 $b$ 的剩余类分部求和，并在 (4) 取 $C=C_0,\ A>3C_0+10$，不可能还有这么多起点的原和达到固定正倍数 $H$。这就证明 $f$ 的断言，按第 1 节令 $\kappa\downarrow0$ 得 (1)。

本页尚未处理两端同列的联合标记。其用途是在放大坐标上检验素数位移的平均，再分辨哪些整除限制能够保留。
