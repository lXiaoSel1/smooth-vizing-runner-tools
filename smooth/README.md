# 三连光滑与短区间

关键对象是以共同阈值 $\sqrt X$ 检查三个相邻整数，预测密度为 $(1-\log 2)^3$。模 12 证书把 12 个余类、11 个间距的 132 项极限接到上界。M08 是所需输入，P08 只给带前提的结论。要得到精确密度，还要在同一整数的三个位置控制相关性。C302、C305、C403、C404、C406 给出了不同的待验目标。

- [主证书](phase/L10-P12-D1_2_3-J1_2_3_4_6-phase.json)可用 [逐边检查](phase/replay.py) 或 [独立变换](phase/independent.py) 核对。两者均仅依赖标准库。后者重算 13 份表，共 473,088 条边。
- [选表程序](phase/search.py)另需 NumPy 与 highspy。请从空目录执行，它会在当前目录新建候选。浮点目标只用于搜索，每份输出仍须逐边检查。附带的[有限矩检验](moment_samples.py)仅供试验。
- 缩短 Granville 区间是独立应用。[G06 的固定版本](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/95b0311b711e8101709f32cff09021d58878fe7e/lean/Conjectures/Goldbach/GranvilleUniformLogarithmicallyShortenedSmoothIntervalCount.lean)给出统一计数。这里沿用方法分类，把本地的条件推导和社区的完整定理分开。

## 工具卡与对应题目

共 12 组可复用工具、5 组条件归约。题号只在本研究方向内有效。最新一批和较早题目共 36 道，精确声明、假设、依赖及出处见 [tasks.json](tasks.json)。一题可涉及多个工具，这里按主要用途索引。

### A01　固定余类与短步长的二点律

**可复用工具** · 本组·公开输入

共同 √X 截止，任意固定正整数 M、k、任意 c mod M，含非单位类，按 X 归一的二点和趋 s²/M。增长版 L=(log X)^(1/A)，ℓ,h≤L，误差 O(L^(−ζ)+hL^(−.004))，h≤L^.003 可统一节省。

**用途**　P02、P08 的 120 个正步长输入及四层论证。另 12 个零步长用单点律。

**边界**　依赖固定图估计与短和。全长归一不能给出每个增长余类的相对误差。本包没有核验将 M08 接入 P08 后的 Lean 完整链。

题目　[M01](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-principal-smooth-short-mean-positive-part) · [M02](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-nonprincipal-smooth-short-mean-prime-band) · [M03](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-short-minor-arcs-two-lengths) · [M05](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-progression-by-multiplicative-ratio-phases) · [M07](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-dilation-pair-decay-weak-short-window) · [M04](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-centered-smooth-uniform-prefix-fourier) · [M06](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-phase-masked-centered-smooth-short-sums) · [M08](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-all-twelve-residue-smooth-pair-limits)

推导　[crt.zh.md](notes/crt.zh.md) · [growing.zh.md](notes/growing.zh.md)

### A02　冻结阈值与乘二、乘三的前缀换元

**可复用工具** · 本组·社区

0≤Y≤X，切换阈值导致至多 ⌊√Y⌋π(⌊√X⌋) 个前缀标签改变。X≥9 时同阈值下乘 2、3 保持标签。

**用途**　把真实光滑计数搬到分段递推，P02 转移前后矩。

**边界**　转移极限时固定 Y=X/a，原余类极限另给。任意增长 a 不在保证内。

题目　[P01](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-closed-threshold-prefix-discrepancy) · [P02](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-residue-prefix-and-triple-transfer) · [P04](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-dilated-pattern-prefix-cancellation)

推导　[bound.zh.md](notes/bound.zh.md)

### A03　周期势函数与整数证书的有限递推

**可复用工具** · 本组·社区

模 12、五段、长度 12 的二值窗，势界 B。对满足伸缩不变的标签按边相消，边界损失至多 10B。P06 见证重核 18 片源码、122880 边、61440 个势、10 个非负权。

**用途**　P03、P05、P06 为 P08 提供可复验的有限不等式，能替换权表。

**边界**　每张替换表须全边通过。整数核算不复证解析极限，不把旧上界或另一张表多计。

题目　[P03](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-periodic-binary-potential-bound) · [P05](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-five-block-pattern-soundness) · [P06](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-integer-phase-table-feasibility)

### A04　多尺度收缩到普通三连上界

**条件归约** · 本组·社区

W>0、U≥0，递推收缩因子 ΣU/(W+ΣU)。若模 12 全部 12 类、h=0,…,10 的 132 个前缀极限成立，P08 给 limsup Q<6.90171%。P06 的保守预算约 6.90170748935%。

**用途**　免假设三连率已有极限。承接 A01–A03。

**边界**　P08 只证明条件式。独审原纸表的约 6.901706413% 与 P06 预算分开，同一工具。仍未到 6% 或 s³。

题目　[P07](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-weighted-prefix-contraction) · [P08](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-residue-pairs-strict-triple-bound)

### A05　四层环面相交与互素步长转回

**可复用工具** · 本组·公开输入

四个均值各≥.3068 的 [0,1] 函数，两项连续三点积分至少一项≥10⁻¹⁶。借 A01 及稀疏四层和中国剩余定理，普通步长一 liminf Q≥1/[2q(1+q·q!)^q]，q 按原文式 (1) 前选定。

**用途**　把非平凡正密度带回真实三连。

**边界**　显式 q 极大。此界不足 0.1%，更不给 s³。沿用任意固定余类的算术输入。

推导　[crt.zh.md](notes/crt.zh.md)

### A06　两个位置的大素因子联合分布

**可复用工具** · 本组·公开输入

固定非零整数移位。有限颜色计数给总绝对差，有序大素因子向量给有界 Lipschitz 检验，与真实边际的乘积比较。

**用途**　处理正乘性权展开中的二次项，给三维测度的两维投影。

**边界**　限两个位置。完整向量没有对任意可测集合的总变差结论。

推导　[lift-vector.zh.md](notes/lift-vector.zh.md)

### A07　三处余因子联合上筛与奇异部分定位

**可复用工具** · 本组·公开输入

vᵢ=1−log_Xpᵢ，pᵢ>√X。若有一对 vᵢ+vⱼ<2/3，弱极限在该开区绝对连续。(.334,.335)² 的奇异投影至多为二点极限测度的 .000863，质量<1.95×10⁻⁹。

**用途**　定位三连精确值的剩余区域，约束逆元盒。

**边界**　只限奇异部分的数值不可抄作整个盒的质量。三对和均大于 2/3 仍缺一般支配。

### A08　可拆模数逆元计数与余行筛除

**可复用工具** · 本组·公开输入

X^.334≤a,b≤X^.335，(a,b)∣2，X^.38≤C≤X^.42，固定 W 及共同筛因子 d₁d₂d₃≤X^.001，遵守平方自由、互素和指定余类。除双大素因子行外，绝对误差和 O(X^.9985)。

**用途**　逆元盒可只研究 a=Ap、b=Br，p≠r 均为大于 X^.326 的素数，A,B<X^.009。

**边界**　余行上的总估计仍缺。互反稿两种局部剔除分属变换两端，不可连续叠用。

推导　[lift-remainder.zh.md](notes/lift-remainder.zh.md)

### A09　放大后局部短和的逐段选频

**可复用工具** · 本组·公开输入

固定 0<δ<η<.045，X^δ≤Q≤X^η，Y≈XQ，指数窗⊂(.5,.501]，延拓的大素因子标签在长度约 Q 的段上允许逐起点取加性频率最大值，再平均起点。

**用途**　低档四位置和、非同心放大的误差处理。

**边界**　仅限原稿的段长和相位。不能把起点平均删去，也未同时控制两端高阶相关。

推导　[lift-local.zh.md](notes/lift-local.zh.md)

### A10　中心大素因子行的联合均方判据

**条件归约** · 本组

R=log Y→∞，R≤L₁^(ζ/12)，可取 Y=log X。两个单端偏差已可消去。若非负计数 T_Y≤s²vM_Y+O((R/log R)^.51)，v=s(1−s)，则 Q→s³。

**用途**　把中心化三点误差压缩为同一行的联合检验。

**边界**　缺反向上界。只估任一单端、删去同一行条件或仅知平均步长均不足。

题目　[C301](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-binary-row-off-diagonal-energy) · [C302](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-slow-divisor-endpoint-energy) · [C303](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-two-radius-binomial-tail) · [C305](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-thin-binomial-endpoint-arc) · [C306](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-prime-power-weighted-prefix-mean) · [C304](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-short-arc-polynomial-extraction)

推导　[lift-slow.zh.md](notes/lift-slow.zh.md)

### A11　窄盒内用非负二次积检验四位置

**条件归约** · 本组

两端指数 I,J⊂(.5,.501]，中心 K⊂(.999,1]，0<δ<η<.045。低档二次积已有基线下界和两边际。

**用途**　把带符号四位置问题变成补一个非负计数上界，服务局部三点比例。

**边界**　反向与高档均未补齐。一个小盒的结论也不能替代全域。

推导　[lift-square.zh.md](notes/lift-square.zh.md)

### A12　用接近一的正乘性权检验三连

**条件归约** · 本组

Hₜ(p)=(1−t log_Xp)^(2−t)，p≤X，0<t≤1/4。若沿固定 tᵢ↓0，对每个 D>0，三点偏差或中间权偏差的 limsup 绝对值为 O_D(tᵢ^D)，则 Q→s³。

**用途**　分离可用 A06 处理的低阶项与尚缺的混合矩。

**边界**　单个系数归零不够。高阶条件与实际三阶偏差未证。

题目　[C401](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-centered-divisibility-quadratic-budget) · [C403](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-large-center-squared-log-test) · [C404](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-squared-log-centered-triple-moment) · [C405](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-sparse-triple-power-uniqueness) · [C406](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-positive-multiplicative-triple-flatness) · [C407](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-prime-cutoff-argument-approximation) · [C402](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-prime-moment-truncation-transfer)

推导　[lift-positive.zh.md](notes/lift-positive.zh.md)

### A13　局部重叠表和分拆信息的反验

**模型检验** · 本组

21 格窗、相邻窗共享变量及所指定的单点、二点、等差三点条件可局部相容。对两类实际整数再加乘二约束会矛盾。

**用途**　排除仅靠这些边际或有限标记就确定真实三点律的推断。

**边界**　抽象分布未由整数实现，不能作为三连猜想反例。

### A14　对数扭转转倒数相位与闭窄弧控制

**可复用工具** · 本组·社区

N=√x，H≥5 固定，0<c≤1。给定全部截断端点的相位和界，非负权取 M=⌊H/c²⌋，用零频与 1 到 M−1 的界控制宽度 c²/(2H) 的闭窄弧。

**用途**　G01、G02 把高频界转为移动乘积窗所需的能量界。

**边界**　零频方差须另给。固定一个频率或一个终点不够。

题目　[G01](https://www.goldbach.tech/api/v1/tasks/L-goldbach-granville-uniform-reciprocal-phase-window-bound) · [G02](https://www.goldbach.tech/api/v1/tasks/L-goldbach-granville-fejer-strip-variance-budget)

### A15　移动乘积窗的双投影单射配对

**可复用工具** · 本组·社区

对 G03 指定布尔标签及能量 E，构造至少 |S|−E/(Hd²) 对，乘积在 (x,x+c√x]，两投影分别单射。

**用途**　把小坐标正主项和薄弧能量转为配对数。

**边界**　两投影单射仍允许相同乘积。需另付去重成本。

题目　[G03](https://www.goldbach.tech/api/v1/tasks/L-goldbach-granville-finite-moving-window-thin-pair-selection)

### A16　窄弧倍数计数与素因子例外筛除

**可复用工具** · 本组·社区

在任意有限样本上，用 1、素数 p 和异素数积 pq 的整除误差控制不同小素因子数尾部。倒数弧的倍数差异需闭弧差异及二阶指数和两项输入。

**用途**　G04、G05 剔除 G06 中的异常坐标。

**边界**　重数和大素数另算，移动窗需损失 o(cN)，固定 c 结果不能直接照搬。

题目　[G04](https://www.goldbach.tech/api/v1/tasks/L-goldbach-granville-thin-set-prime-divisibility-deviation) · [G05](https://www.goldbach.tech/api/v1/tasks/L-goldbach-granville-reciprocal-strip-multiple-discrepancy)

### A17　高扭曲相反相位的光滑二点和

**可复用工具** · 本组·公开输入

L=(log N)^(1/A)，固定 h≥1、θ>0，N≤Y≤NL，N^1.1≤|T|≤N³。两端可各自去掉 N^θ 光滑掩码，前缀归一和为 O(L^(−ζ))。

**用途**　缩窗所需高频输入 H。直接图估计和双副本比较共用短和，计一次。

**边界**　高频纸面输入按指定版本和参数理解。G07 有社区证明记录，本包没有独立重编其依赖。

题目　[G07](https://www.goldbach.tech/api/v1/tasks/L-goldbach-granville-uniform-high-twist-smooth-pair-prefix-decay)

### A18　Granville 对数缩窗的统一计数化归

**条件归约** · 本组·公开输入

若 H、Dickman 固定幂、零频方差及 Δ 均值等输入成立，取固定 0<δ<ζ/(2A)。任意 α,ε>0，对每个充分大实数 x 和 (log x)^(−δ)≤c≤1，窗口内 x^α 光滑数至少 b c√x/(log x)^(log 2+ε)。

**用途**　G06 逐起点计数。b 和起算处可依赖 α,ε，δ 不依赖二者。

**边界**　本项归类依据本地条件推导，社区已有 G06 的完整声明。缩窗不推出三连。

题目　[G06](https://www.goldbach.tech/api/v1/tasks/L-goldbach-granville-uniform-logarithmically-shortened-smooth-interval-count)

### A19　短和、图估计及乘积去重的旧输入

**输入索引** · 公开·既有社区

固定版本 007、MRT、Ford、Dickman 渐近、Koukoulopoulos–Tao 的 Δ 均值及旧纤维引理，各依原文参数。

**用途**　A01、A17、A18 引用的来源索引。

**边界**　不重复计为本轮工具。已被反驳的 two-copy-word-pair 不采用。旧例外尾声明仍有 Δ 前提。

## 推导与核算说明

- [A　逐余类伸缩给出的普通三连上界](notes/bound.zh.md)
- [A　互素步长的稀疏四层与普通下密度](notes/crt.zh.md)
- [A　增长步长和同余类上的统一条件估计](notes/growing.zh.md)
- [A　用一条正实参数序列检验普通三连](notes/lift-positive.zh.md)
- [A　一个端点条件下的大素因子计数向量](notes/lift-vector.zh.md)
- [A　慢增长的附加除数与两端边际的无条件消去](notes/lift-slow.zh.md)
- [A　用两个二次积上的非负计数替代自选最小素因子](notes/lift-square.zh.md)
- [A　放大后的真实素因子标记在短区间上允许逐段选频](notes/lift-local.zh.md)
- [A　将社区第一题限制到双大素因子行](notes/lift-remainder.zh.md)
- [A　联合标记矩阵只剩配对对角的次弧相关](notes/four-minor.zh.md)
- [A　四位置非同点和中可消去的两次、三次项](notes/four-corr.zh.md)
- [一条有明确门槛的试验](notes/band.zh.md)
- [Granville 短区间稿能给三连光滑问题什么](notes/transfer.zh.md)
- [A　三处真大素因子在短余因子区域的联合上界](notes/lift-density.zh.md)
- [A　越过三个余因子乘积等于全长的界面](notes/lift-crossing.zh.md)
- [A　两列的完整卷积、变模互反与可先付清的范围](notes/lift-reciprocity.zh.md)
- [A　可分解模数上越过 $2/3$ 的一段真实计数](notes/lift-factorable.zh.md)
- [A　一个固定的全整数二次积计数足以推出局部三点精确值](notes/lift-selberg.zh.md)
- [A　两枚余因子指数和越过 $2/3$ 后的奇异质量](notes/lift-boundary.zh.md)
- [A　在两个余因子接近等长的区域分配模数](notes/lift-balanced.zh.md)
- [A　整向量二点独立与短乘积因子矩的共同边界](notes/lift-partition.zh.md)
- [A　任意固定指数缺口下的有号因子矩](notes/lift-parity.zh.md)
- [A　第一盒的可拆余因子行与双大素数余项](notes/lift-irving.zh.md)

## 按题号查工具

|题号|主工具|题目摘录|
|---|---|---|
|[P01](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-closed-threshold-prefix-discrepancy)|A02|闭平方根阈值变动的有限计数。给定实数 0≤Y≤X，若 n 是正整数且每个整除 n 的素数 p 均满足 p²≤T，令 x_T(…|
|[P02](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-residue-prefix-and-triple-transfer)|A02|固定前缀的余类矩和三连传递。令 x_T(n) 指示 n>0 且每个素因子平方≤T，s=1−log 2。对整数 0≤r<12、…|
|[P04](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-dilated-pattern-prefix-cancellation)|A02|伸缩模式的精确前缀恒等式。取 d=2 或 3。先证当实数 X≥9 时，正整数的每个素因子平方≤X 的指示量在下标乘 d 后不…|
|[P03](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-periodic-binary-potential-bound)|A03|十二相位势函数的区间下界。下标从零起。给定整数值函数 E、V、μ 和非负整数 C。对任意零一序列 w，令 wᵢ 的前十项为 …|
|[P05](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-five-block-pattern-soundness)|A03|五段模式的有限三连递推。取 J={1,2,3,4,6}，D={2,3}，整数 W>0，B≥0。假设整数表 C,A,T,U,V…|
|[P06](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-integer-phase-table-feasibility)|A03|模十二的整数势表可行性。取 W=10¹⁰、B=10¹¹，证明存在整数表 C,A,T,U,V，满足 U 非负、势 V 的绝对值…|
|[P07](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-weighted-prefix-contraction)|A04|多尺度三连递推的定量闭合。取 J={1,2,3,4,6}、D={2,3}、整数 W>0 和 J×D 上的非负整数权 U，H=…|
|[P08](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-residue-pairs-strict-triple-bound)|A04|模十二二点律下的三连严格上界。令 s=1−log 2。先证明对整数 W>0、J₀,J₁,J₂，题中把两个带符号项分别取端点最…|
|[G01](https://www.goldbach.tech/api/v1/tasks/L-goldbach-granville-uniform-reciprocal-phase-window-bound)|A14|倒数相位的定量有限转移。取自然数 a≤b、i<j≤H，实数 0<Y≤a、任意实数 Q 与 K≥0。令 I 为整数区间 [a,…|
|[G02](https://www.goldbach.tech/api/v1/tasks/L-goldbach-granville-fejer-strip-variance-budget)|A14|闭薄弧的有限加权控制。给有限指标集、实相位 uₙ、非负实权 aₙ、正整数 M 和 B≥0。对每个 1≤k<M，设 Fouri…|
|[G03](https://www.goldbach.tech/api/v1/tasks/L-goldbach-granville-finite-moving-window-thin-pair-selection)|A15|移动乘积窗的薄集配对。取实数 N≥3、0<c≤1、d>0，整数 H≥5 和零一标签。小坐标 S 是闭窗 [cN/(3H),c…|
|[G04](https://www.goldbach.tech/api/v1/tasks/L-goldbach-granville-thin-set-prime-divisibility-deviation)|A16|薄集整除矩及例外预算。给有限自然数样本及有限素数集，Z 计每个样本元素被其中多少个素数整除，a 为素数倒数和。以 C(r) …|
|[G05](https://www.goldbach.tech/api/v1/tasks/L-goldbach-granville-reciprocal-strip-multiple-discrepancy)|A16|倒数薄集的倍数误差。给 N,Y>0、0≤w≤1、C≥0、正整数 r,R。令 J 为 [Y/r,2Y/r] 内整数，h 数其中…|
|[G07](https://www.goldbach.tech/api/v1/tasks/L-goldbach-granville-uniform-high-twist-smooth-pair-prefix-decay)|A17|待核高频二点研究目标。问是否有统一 A≥2、ζ>0，使每个固定 0<θ<1 与正整数 h 各有 C>0、N₀≥2。置 L=(…|
|[G06](https://www.goldbach.tech/api/v1/tasks/L-goldbach-granville-uniform-logarithmically-shortened-smooth-interval-count)|A18|待核研究目标。是否存在统一实数 δ>0，使对任意固定 α,ε>0，都有 b>0、x₀≥2，对每个实数 x≥x₀ 及同时满足 …|
|[C301](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-binary-row-off-diagonal-energy)|A10|双端二值同行计数。取非空有限自然数集 I，大小 H，其上有两个零一函数 f、g。对任意实数 s，令 a、b、c 分别为 f−…|
|[C302](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-slow-divisor-endpoint-energy)|A10|开放研究目标。慢增长附加除数的双端能量。实数 X 趋于无穷，N=⌊X⌋−1，s=1−log 2。用 S(m) 指示正整数 m…|
|[C303](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-two-radius-binomial-tail)|A10|二半径控制的薄层截断。设 I 为有限自然数集，bⱼ 为复系数，W≥0，A>0。若在两个半径 u=1/200、2/125 上都…|
|[C305](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-thin-binomial-endpoint-arc)|A10|开放研究目标。真实薄层的短弧均值。实数 X→∞，N=⌊X⌋−1，R=log log X，T=R/(20 log R)，W=l…|
|[C306](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-prime-power-weighted-prefix-mean)|A10|截断素因子权的前缀估计。取整数 H≥1，实数 Z、0<u≤3、K≥0。令 f(n)=u^ω，其中 ω 是正整数 n 的不超过…|
|[C401](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-centered-divisibility-quadratic-budget)|A12|素数整除权的二次误差。设 H 是自然数，I 是素数组成的有限集，wₚ 为任意实数，可有正负。令 μ=Σₚ∈I wₚ/p，G(…|
|[C403](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-large-center-squared-log-test)|A12|开放研究目标。大素数中心的平方对数检验。实数 X 趋于无穷，令 uₚ=log p/log X，Z(m)=Σₚ∣ₘ vₚ(m)…|
|[C404](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-squared-log-centered-triple-moment)|A12|开放研究目标。三处平方对数中心矩。对每个实数 X>1，把每个素数 p 的权记为 uₚ=log p/log X。对正整数 m …|
|[C405](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-sparse-triple-power-uniqueness)|A12|三指数幂级数的唯一性。取自然数三元组 k=(a,b,c)，令 wₖ=a+b√2+c√3，tᵢ=1/(i+4)，i 为自然数。…|
|[C406](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-positive-multiplicative-triple-flatness)|A12|开放研究目标。正实乘性权的三处全阶检验。实数 X>3，对素数 p≤X 置 Hᵧ(p)=(1−y log p/log X)^(…|
|[C407](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-prime-cutoff-argument-approximation)|A12|素因子阈值的辐角逼近。设 I 为有限自然数集，ε>0，实权 uⱼ≥0 满足 Σⱼ∈I uⱼ≤1，且每个 \|uⱼ−1/2\| 都…|
|[C304](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-short-arc-polynomial-extraction)|A10|短弧提取常数项。有限自然数集 I，复系数 bⱼ，W≥0，A>0。令 J={j∈I \| W/200<j<2W/125}，Fₖ(…|
|[C402](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-prime-moment-truncation-transfer)|A12|带重数的素因子矩截断。给定自然数 H、有限素数集 I 和 0≤uₚ,c≤1。对 1≤n≤H 设 \|zₙ\|≤1，Σₚ∣ₙ vₚ…|
|[M01](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-principal-smooth-short-mean-positive-part)|A01|主角色的平方根光滑短均值。证明存在绝对常数 C>0，对所有充分大的实数 X 同时处理 Z>0、\|log(Z/X)\|≤(log…|
|[M02](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-nonprincipal-smooth-short-mean-prime-band)|A01|非主特征的平方根光滑短均值。证明存在绝对 C>0，对所有充分大实数 X，若 Z>0、\|log(Z/X)\|≤(log X)^(…|
|[M03](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-short-minor-arcs-two-lengths)|A01|两个长度下的次弧估计。设 D 充分大、X≥D，f 为正整数上的复乘性函数，f(1)=1 且模至多 1。记 Λ=log D。若…|
|[M05](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-progression-by-multiplicative-ratio-phases)|A01|用两端乘性比值表示模十二余类。固定正步长 h、0≤r<12 和 ε>0。找有限个复系数 zᵢ 及在正整数上模一的完全乘性函数…|
|[M07](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-dilation-pair-decay-weak-short-window)|A01|由较弱短和推出双端消去。求整数 A≥10000 和 ζ>0。给定正整数 h 和 B>0，对充分大的 L、X≥exp(Lᴬ) …|
|[M04](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-centered-smooth-uniform-prefix-fourier)|A01|中心化光滑标签的前缀短和。设 L 为充分大实数，X≥exp(L^10000)，X/2≤Y≤X exp(200L)，正整数 D…|
|[M06](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-phase-masked-centered-smooth-short-sums)|A01|乘性相位下的中心化短和。固定完全乘性模一函数 u，在与 6 互素的正整数上有固定周期。设 L 充分大，X≥exp(L^100…|
|[M08](https://www.goldbach.tech/api/v1/tasks/L-erdos-smooth-triples-all-twelve-residue-smooth-pair-limits)|A01|模十二的全部平方根光滑二点极限。取任意固定整数 0≤r<12 与 h≥0。对实数 X，把 1≤n≤X 中 n≡r 模 12 …|
