# A　越过三个余因子乘积等于全长的界面

> [本线工具目录](../README.md) · 2026-12-12 数学工作稿。原有试验和状态说明按当时范围阅读，引用外部定理时仍需核对假设。

沿用[联合上筛](lift-density.zh.md)的非负实测度 $\lambda_X$，三处均须有大素数 $p_i>\sqrt X$，坐标 $v_i=1-\log p_i/\log X$，$i$ 枚举 $-1,0,1$。该稿直接按三枚余因子同时列同余，只能处理 $\sum_i v_i<1$。本页改用一对完整的逆元变量。

## 1　范围

以 $a,b,c$ 同时标记三处的一种顺序及其三个余因子。写 $\sigma=v_a+v_b$。在

$$
       0\le v_a,v_b<1/2,\qquad 1/3<\sigma<2/3,\qquad
                                      1/3<v_c<1/2
$$

内，任取非负连续紧支撑的 $\Psi$，有

$$
 \boxed{\displaystyle
  \limsup_{X\to\infty}\int\Psi\,d\lambda_X
          \le48\int\frac{\Psi(\mathbf v)}{(2/3-v_a-v_b)^3}\,d\mathbf v .}      \tag{1}
$$

也允许紧含于该区的固定盒指标，边界任意包含。例如 $(.28,.32,.46)$ 附近的 $\sum v_i>1$。本式给出三个窗宽的乘积上界。沿用联合上筛主稿时只能对两个坐标用二点律。

把 (1) 的三种选择同联合上筛合并，三个坐标中只要某两个之和 $<2/3$，就在上面两个估计之一的开区域内。因为若 $\sum v_i\ge1$，这对坐标之和 $>1/2$，第三个坐标 $>1/3$。每个弱极限的任一两维投影由[增长稿](growing.zh.md)的固定差二点律支配于 $dv_i\,dv_j/((1-v_i)(1-v_j))$，故坐标面 $v_i=0,1/2$ 及边界 $v_i+v_j=2/3$ 无质量。由可数局部覆盖可知，弱极限对三维 Lebesgue 测度的奇异部分若非零，必集中在

$$
              v_i+v_j>2/3\quad(i\ne j).
$$

换成真素数指数 $x_i=1-v_i$，即所有 $x_i+x_j<4/3$，特别是每个 $x_i<5/6$。这里仅限定奇异部分能出现的位置。即使奇异部分为空，密度也可能偏离独立主项。

## 2　带固定公因子的矩形计数

对整数 $q\ge2,\ (t,q)\le D$ 和两个连续整数区间 $I,J$，其长度记为 $H,K$，有

$$
 \#\{(x,y)\in I\times J:\ (y,q)=1,\ xy\equiv t\bmod q\}
 =HK\,\frac{\varphi(q)}{q^2}
    +O_{D,\epsilon}\big(q^\epsilon(q^{1/2}+H/q+K/q)\big).           \tag{2}
$$

用 [Drappeau，HDR §1.1.1 第 10 页所列经典 Weil 界](https://drappeau.perso.math.cnrs.fr/documents/hdr-eng.pdf#page=10)。写
$S(r,s;q)=\sum_{y\bmod q}^* e((ry+s\bar y)/q)$，其中 $e(t)=\exp(2\pi it)$。在 $(r,s,q)=1$ 时界为 $O_\epsilon(q^{1/2+\epsilon})$，模数不要求为素数。一般先把 $g=(r,s,q)$ 提出，原和是约化和的 $\varphi(q)/\varphi(q/g)\le g$ 倍，所以还可乘 $g^{1/2}$。约化模为 1 时直接用平凡界。

展开两区间按模 $q$ 的归一 Fourier 系数。零频分别为 $H/q,K/q$，非零频 $0<|r|\le q/2$ 的模为 $O(1/|r|)$，即使区间长于 $q$ 也成立。双零频给主项。双非零频对 $S(r,st;q)$ 用上界，公因子至多 $(r,q)$。仅有一频非零时，用 Ramanujan 和界 $|S(r,0;q)|\le(r,q)$，另一方向有 $(st,q)\le D(s,q)$。因
$\sum_{1\le r\le q}(r,q)/r\le\tau(q)(1+\log q)$，吸收除数对数损失即得 (2)。

## 3　不使筛权依赖矩形中的变量

仍令 $L=\log X$。先按 $(\log a,\log b,\log c)/L$ 取固定盒，其三个区间分别为 $I_a,I_b,I_c$，紧含于 §1 的区域。只需取足够细的闭盒。令
$\sigma_+=\sup I_a+\sup I_b$，取

$$
                0<\gamma<1/3-\sigma_+/2,\qquad z=X^\gamma .
$$

记 $m$ 为第三处整数，另两处为 $m-h_a,m-h_b$，其中 $h_a,h_b$ 是互异的非零整数，$|h_i|,|h_a-h_b|\le2$。第三处写成 $m=c\ell$。

固定 $a,b$ 和整数 $W\ge5$。先要 $a\mid m-h_a,\ b\mid m-h_b$，且在 $p\le W$ 上要求这两处的赋值分别恰为 $v_p(a),v_p(b)$。记该事件关于 $m$ 的比例为 $A(a,b)$，其模数可取

$$
            q_0=[a,b]\prod_{p\le W}p .
$$

不相容的 $a,b$ 跳过，其余有 $(a,b)\le2$，且事件由至多 $\prod_{p\le W}p$ 个模 $q_0$ 的类组成。对 $p>W$ 的局部比例是
$p^{-v_p(a)-v_p(b)}1_{p\nmid(a,b)}$，对 $p\le W$ 则为两个指定赋值的联合比例。另要求 $(\ell,q_0)=1$，因为真 $\ell>\sqrt X$ 是素数，且 $a,b<\sqrt X$。这一步不要求 $c$ 与 $\prod_{p\le W}p$ 互素。

把 $c$ 的允许区间按固定 $1+\eta$ 的比率划成若干段 $I\subset[C,(1+\eta)C]$，端点只取一次。对每段放宽为矩形

$$
              c\in I,\qquad 1\le\ell\le X/C.
$$

所有有效原项均包含在内，矩形内其余项稍后用非负权上界。记其两边整数个数为 $H,K$。

只用 $W<p\le z,\ p\nmid ab$ 的素数筛除

$$
                  (m-h_a)(m-h_b)\ell
$$

的素因子。因为 $p\nmid ab$，对真项而言这样筛合法。固定由所筛素数组成的平方自由 $d$，条件 $d\mid(m-h_a)(m-h_b)\ell$ 等价于唯一分配 $d=d_a d_b d_\ell$，分别整除这三个因子。确实，$p\mid\ell$ 则 $m\equiv0\bmod p$，不可能命中另外两处；那两处也不能同时命中。此时

$$
 q=q_0d_a d_b,\qquad
 \ell=d_\ell y,\quad y\le K/d_\ell,\quad (y,q)=1,\qquad
 cy\equiv t\,\overline{d_\ell}\bmod q,                              \tag{3}
$$

其中 $t\bmod q$ 从原来每个基准类向模 $d_a,d_b$ 分别添加 $h_a,h_b$ 的条件得到。新质因子与 $t$ 互素。又 $t\equiv h_a\bmod a,\ t\equiv h_b\bmod b$，故 $(t,q)\le 4\prod_{p\le W}p$。商 $y$ 在模 $d_a d_b$ 上必为单位，因为 $cy$ 为单位。这就证明了 (3) 中增加的互素条件是必要的。反过来 (3) 与原分配等价。

对每个类用 (2)。把 $\lfloor K/d_\ell\rfloor$ 换成 $K/d_\ell$ 给主项至多 $O(H/q)$ 的误差。合并各类后的主项是

$$
 HK A(a,b)\frac{\varphi(q_0)}{q_0}
        \frac1{d_\ell}\prod_{p\mid d_a d_b}\frac{p-1}{p^2}.
$$

三种分配逐素数相加，主项筛密度因此为

$$
                         g(p)=3/p-2/p^2 .
$$

这里的 $c$ 在整个区间内自由变化，所筛素数和所用系数均与它无关。若在 (3) 之后又要求 $p\nmid c$，上述局部密度便不能沿用。

## 4　误差的全体求和

在每个矩形中用[联合上筛 §2](lift-density.zh.md)的平方权，$g$ 改为上述值，$h(p)=g(p)/(1-g(p))$。系数模仍至多 1。展开两重 $d,e\le z$，以 $[d,e]$ 代替 §3 的 $d$，分配数至多 $3^{\omega([d,e])}=X^{o(1)}$。有 $ab/2\le q\ll_W ab z^2$。在所有 $a,b$ 及 $O_\eta(\log X)$ 个矩形上相加，(2) 的三种总费用可分别界为

$$
 \begin{array}{ll}
 q^{1/2}:&X^{3\sigma_+/2+3\gamma+O(\epsilon)+o(1)},\\
 H/q:&X^{\sup I_c+2\gamma+O(\epsilon)+o(1)},\\
 K/q:&X^{1-\inf I_c+2\gamma+O(\epsilon)+o(1)}.
 \end{array}                                                       \tag{4}
$$

首行用 $a,b$ 合计至多 $X^{\sigma_+}$ 种，另两行用 $\sum_{a,b}1/(ab)\ll L^2$，且 $H\ll X^{\sup I_c}, K\ll X^{1-\inf I_c}$。因 $2\gamma<2/3-\sigma_+<1/3<\inf I_c,\ \sup I_c<1/2$，三行均可取充分小固定 $\epsilon$ 使之为 $o(X)$。

## 5　主项恢复

由联合上筛 §2 的同一卷积证明，全部未禁 $p>W$ 的 Selberg 分母渐近于 $C_W(\gamma L)^3/6$，其中

$$
 C_W=\prod_{p\le W}(1-1/p)^3
       \prod_{p>W}\frac{(1-1/p)^3}{1-g(p)}.
$$

排除 $p\mid ab$ 对分母倒数至多带来 $\prod_{p>W,\ p\mid ab}(1-g(p))^{-1}$。于是 $a,b$ 的总主因子是

$$
 \sum_{\substack{\log a/L\in I_a\\\log b/L\in I_b}}
          \frac{F(a,b)}{ab},\qquad
 F(a,b)=ab A(a,b)\frac{\varphi(q_0)}{q_0}
                      \prod_{p>W,\ p\mid ab}(1-g(p))^{-1}.
$$

这笔和等于 $L^2(C'_W |I_a||I_b|+o_W(1))$。与联合上筛 §3 同样，双坐标 Möbius 反演后 $p>W$ 的一阶非恒定系数 $O(1/p)$，其余有界，故反演的双调和绝对和有限。对 $p\le W$，因 $p^{v_p(a)+v_p(b)}$ 乘指定联合赋值比例至多 2，亦绝对可和。小素数的赋值概率和为 1，另有 $\varphi(q_0)/q_0$ 的局部因子，因此其对 $C'_W$ 的因子为 $(1-1/p)^3$。在 $p>W$ 处，不能同时整除 $a,b$，对 $C'_W$ 的因子为

$$
 (1-1/p)^2\left(1+\frac{2}{p(1-g(p))}\right),\qquad
       \frac{C'_W}{C_W}=\prod_{p>W}\left(1+\frac2{p(p-1)}\right)
                    \longrightarrow1.
$$

另外 $\sum_I HK\le(1+\eta)X\sum_{\log c/L\in I_c}1/c$，因每个 $c\in I$ 有 $1/C\le(1+\eta)/c$。其调和和为 $L|I_c|+O(1)$。除以 $X$，主项上极限至多

$$
            \frac{6(1+\eta)C'_W}{\gamma^3 C_W}
                                |I_a||I_b||I_c|.
$$

先取 $X\to\infty$，再令 $W\to\infty,\ \eta\downarrow0,\ \gamma\uparrow1/3-\sigma_+/2$。对真素因子坐标的盒先略向外扩大余因子盒，因 $1-\log(n+i)/L=o(1)$ 在概率意义下对三处同时成立。最后放掉扩大并用小盒上和，得到 (1)。

本页没有将除数的算术级数误差直接套给素数。完整逆元计数只用于平方上筛展开后的两个整数变量，费用和剩余的三处分布主项分开计算。检索中的 [Blomer，三重除数相关](https://arxiv.org/pdf/1512.03278#page=1)按移位作平均，并未在此充作固定移位输入。
