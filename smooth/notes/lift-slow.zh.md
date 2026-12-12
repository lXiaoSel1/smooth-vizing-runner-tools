# A　慢增长的附加除数与两端边际的无条件消去

> [本线工具目录](../README.md) · 2026-12-12 数学工作稿。原有试验和状态说明按当时范围阅读，引用外部定理时仍需核对假设。

本稿用于普通三连的全平方根截点。先把同心平均稿与调和测度稿所需的附加除数限到任意慢增长的一段。再由[增长稿 (1)](growing.zh.md)处理每行的两个单端偏差。这一步利用了真实光滑标签和中点所有指定除数的位置，给出汇总后的绝对误差。最后将全体素数行偏差所需的均方上界化成只用两个非负格的检验。以下沿用这些纸面输入的证据等级。

## 1　实际量与结论

取 $N=\lfloor X\rfloor-1,\ L=\log X,\ L_1=L^{1/A}$，$A,\zeta$ 与增长稿一致，$s=1-\log2,\ v=s(1-s),\ S(n)=1_{\{P^+(n)\le\sqrt X\}}$。任取实数 $Y=Y(X)$ 满足

$$
 Y\longrightarrow\infty,\qquad R=\log Y\le L_1^{\zeta/12}.
$$

例如可以只取 $Y=\log X$。下文行指标始终为

$$
 p>\sqrt X\ \text{为素数},\quad d\le Y\ \text{为任意正整数},
 \qquad a=pd\le N,\quad H_a=\lfloor N/a\rfloor .
$$

不同行的 $a$ 不重复。定义

$$
 \begin{aligned}
 B(n)&=(S(n-1)-s)(S(n+1)-s),\qquad B(1)=0,\\
 c_a&=H_a^{-1}\sum_{q\le H_a}B(aq),\qquad
 m_{a,\pm}=H_a^{-1}\sum_{q\le H_a}(S(aq\pm1)-s),\\
 M_Y&=X^{-1}\sum_a H_a,\qquad E_Y=X^{-1}\sum_a H_a c_a^2 .
 \end{aligned}
$$

所有短变量均为正整数。令 $U_s(0)=s,\ U_s(1)=0,\ U_s(2)=1-s$，计

$$
 T_Y=\frac1X\sum_a\frac1{H_a}
  \sum_{\substack{q,r\le H_a\\q\ne r}}
   S\big((aq-1)(ar-1)\big)\,U_s\big(S(aq+1)+S(ar+1)\big).
$$

故 $T_Y$ 只在两个负移位都光滑时计费。如果两个正移位也都光滑，给 $1-s$，如果两个正移位都不光滑，给 $s$。有无条件关系

$$
 \boxed{\begin{aligned}
 M_Y&=(\log 2)(R+\gamma_{\rm E})+o(1),\\
 X^{-1}\sum_a H_a(|m_{a,-}|+|m_{a,+}|)
     &\ll L_1^{-\zeta/4},\\
 T_Y&=s^2v M_Y+E_Y+o(1).
 \end{aligned}}                                                     \tag{1}
$$

$\gamma_{\rm E}$ 为 Euler 常数。特别地，$T_Y\ge s^2v M_Y+o(1)$。反向只要对任一上述 $Y$ 有

$$
   T_Y\le s^2v M_Y+
             O\left(\left(\frac{R}{\log R}\right)^{.51}\right),       \tag{2}
$$

即可推出普通三连比例 $s^3+o(1)$。可把最后误差换成更强的 $O(R^\beta)$，其中任意固定 $\beta<.51$ 均可。所需上界仍未证明。

## 2　全部指定行的边际误差

因 $d\le Y$，一致有 $\log(N/d)=\log X+O(R)$。Mertens 素数倒数和给

$$
 M_Y=\sum_{d\le Y}\frac1d\sum_{\sqrt X<p\le N/d}\frac1p+o(1)
    =(\log2)\sum_{d\le Y}\frac1d+O((R+1)^2/L)+o(1).
$$

取整费至多 $X^{-1}\sum_{d\le Y}\pi(N/d)\ll(R+1)/L$。这也给出删掉 $T_Y$ 同点项的总费用。调和和渐近即证第一式。

对每一行任意指定实符号 $|\epsilon_{p,d}|\le1$，取中点权

$$
 W(n)=\sum_{\substack{p>\sqrt X,\ p\mid n\\ d\le Y,\ d\mid n/p}}
                              \epsilon_{p,d}\qquad(1\le n\le N).
$$

因 $p$ 大于 $\exp L_1$，而 $d\le\exp(L_1^{\zeta/12})<\exp(L_1^{1/8})$，整个 $W(n)$ 由 $b_{L_1}(n)$ 决定。这里 $b_{L_1}$ 只剥走素因子处在 $(\exp(L_1^{1/8}),\exp L_1]$ 的部分。任意 $n$ 至多含一个合格 $p$，故

$$
 X^{-1}\sum_{n\le N}|W(n)|^2
 \le \sum_{d,e\le Y}\frac1{[d,e]}
 \le\sum_{k\le Y}\frac1k\left(\sum_{j\le Y/k}\frac1j\right)^2
 \ll(1+R)^3.
$$

在 $|W|\le L_1^{\zeta/2}$ 上，将 $W$ 除以此上界，按增长稿取 $\chi=1,\ h=\ell=1,\ \theta=1/2$，得到加权单端均值至多 $O(L_1^{-\zeta/2})$。其余以二次矩付 $O((1+R)^3 L_1^{-\zeta/2})=O(L_1^{-\zeta/4})$。现在取 $\epsilon_{p,d}$ 为实际单端行偏差的符号，分别得到 (1) 第二式。该估计允许先读出整行再选择符号。把 $d$ 换成跨越填充素数带的任意大除数时，$W$ 未必还由 $b_{L_1}$ 决定。

## 3　非负两格

在同一行独立有放回地抽 $q,r$。先用

$$
 S\big((aq-1)(ar-1)\big)=S(aq-1)S(ar-1),\qquad
 U_s(i+j)=v+(i-s)(j-s)\quad(i,j\in\{0,1\}).
$$

第一式即使乘积超过 $X$ 也严格成立，阈值始终固定。此行的期望恰为

$$
                  v(s+m_{a,-})^2+(c_a+s m_{a,+})^2 .
$$

因此与 $s^2v+c_a^2$ 的差只需付 $O(|m_{a,-}|+|m_{a,+}|)$。按 (1) 第二式合计，再去掉同点，即得第三式。相较只用每个固定 $d$ 的消失误差，这里需要全部 $d\le Y$ 合计后仍为 $o(1)$。

## 4　为何只用这些慢增长除数就够

令 $R_0=R/(20\log R),\ Z=\exp R_0$，令 $\omega_Z(q)$ 数 $q$ 中不超过 $Z$ 的不同素因子。取

$$
 F(z)=\frac1X\sum_{\sqrt X<p\le N}\sum_{q\le H_p} B(pq)(1+z)^{\omega_Z(q)} .
$$

原三连所缺的 $D$ 仍为 $F(0)$。下证在 $|z|\le2,\ |1+z|\ge1/10$ 上，若 $E_Y\ll R_0^{.51}$，则

$$
            |F(z)|\ll
       \min\left(R_0^{|1+z|-1},\ R_0^{(.51+|z|^2)/2}\right).         \tag{3}
$$

第一项。令 $u=|1+z|$。同心平均稿 §2 的对数权求和在此给

$$
 \sum_{q\le H} u^{\omega_Z(q)}
 \ll H\{\log(2\min(Z,H))\}^{u-1}.
$$

具体地，倒数和中的 Euler 因子在 $\ell\le Z$ 为 $1+u/(\ell-1)$，其余为 $1+1/(\ell-1)$。乘积上界为
$O(\log(2H)\{\log(2\min(Z,H))\}^{u-1})$。乘以 $\log n$ 时的素数幂和只多一个不超过 3 的系数，故如原证除去 $\log(2H)$ 即可。按 $2^j\le N/p<2^{j+1}$ 分档，用 Chebyshev 界，$H_p<Z$ 部分总费 $O(R_0^u/L)=O(R_0^{u-1})$，$H_p\ge Z$ 部分直接用倒数和。此处 $u\in[1/10,3]$ 保证小档累计一致。

第二项。展开 $d\mid q$ 只涉及平方自由且 $P^+(d)\le Z$ 的 $d$。对 $d\le Y$ 用同心平均稿的 Cauchy，$pd$ 不重复，内部整数长度正是 $H_{pd}$，故该部分

$$
 \ll E_Y^{1/2}\prod_{\ell\le Z,\ \ell\ {\rm prime}}(1+|z|^2/\ell)^{1/2}
 \ll E_Y^{1/2} R_0^{|z|^2/2}.
$$

对 $d>Y$ 以 $|B|\le1$ 和 $H_{pd}\le X/(pd)$ 估计。用 Rankin 指数 $1/R_0$ 及大素数 $p$ 倒数和有界，费用至多常数倍

$$
 Y^{-1/R_0}\prod_{\ell\le Z,\ \ell\ {\rm prime}}
              (1+2\ell^{1/R_0}/\ell)
       \ll R^{-20}R_0^{2\exp(1)}\ll R^{-14}.
$$

以上证明 (3)，尾部估计没有给 $d>Y$ 的行均方加入假设。

由 (1)、(2) 得 $E_Y\ll R_0^{.51}$，故可把调和测度稿 §§2–3 的解析不等式中 $\log X$ 换为 $R_0$。其多项式曲线在 (3) 的紧域内，得到 $|D|\ll R_0^{-10^{-9}}=o(1)$。若只用同心稿的六等分证明，则将 (2) 的指数换为 .295，同样有 $D=o(1)$。再由该稿 §4 的普通二点输入，普通三连率为 $s^3-D+o(1)$。

本页的两格上界是充分条件。若它失败，并不推出普通三连错误，失败可能来自真实类内波动。均方反验中 $a=pd$ 的算术例只取 $d\le Y$ 也给 $E_Y\gg R$，所以缩短辅助除数段本身不能自动给出 (2)。
