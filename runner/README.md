# 孤独跑者

这里的好时间相对于一名指定跑者。更换参照者后须重新检查速度条件。模意义下总有格点、单位时间内有正测度、每个跑者都能孤独是三种不同的要求。

- [重叠证书](overlap/replay.py)核对 5.1 与 F06 共用的输入，重建 [cert.json](overlap/cert.json)，并用有理数扫描端点。两个取等值是 31/1008 和 1957/42900。F06 仍有其他条件。
- [模 443 重放](transfer443/replay.py)与[独立核对](independent.py)共用六份社区数值表。输出开头的 −114 是修正前反例。对第三族的第 (3,9) 格改权后，四族最小剩余权为 517、1061、80、6。合并重排、逐项变号和共同单位后得到 44,212 类，326 类在忽略正负后仍有十二个互异方向。这些类别不穷尽所有速度。
- [三元重叠](triple_check.py)、[短关系](grid_check.py)、[大模数](grid_large_check.py)与[有限化示例](grid_finite_check.py)用于 20 人特殊构型。后者未遍历完整面树。

## 工具卡与对应题目

共 17 组可复用工具、1 组条件归约。题号只在本研究方向内有效。最新一批和较早题目共 63 道，精确声明、假设、依赖及出处见 [tasks.json](tasks.json)。一题可涉及多个工具，这里按主要用途索引。

### D01　有理秩降维与严格格点见证

**可复用工具** · 社区

k 个非零实差速写成 Cα，有理秩 r。严格阈值下，共同正时间等价于共同相位。m 个附加行按指定系数选公倍数 L，q≥max(3,2m+2)，在 qL−1 格上保证严格超过 1/q。

**用途**　为高有理秩族找见证。

**边界**　稠密轨道只传递严格不等式，边界需另判。

题目　[1.1](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-rational-grid-count) · [1.2](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-rational-phase-transfer)

### D02　带误差的三进制共同平移

**可复用工具** · 社区

上三角每行对角偏离 ±1/3 与右侧圆距之和≤1/4。可为任意初相选同一三值向量达 ≥1/12。

**用途**　把具相应三进制近似的模数族传回时间。

**边界**　对所有余数不存在自动近似保证。

题目　[2.1](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-three-choice-shift) · [2.2](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-ternary-residue-shift)

### D03　同一带符号余数的时长下界

**可复用工具** · 社区

N≥7，e=⌊N/2⌋+1 项余数均为 ±u，其余是 M 的倍数，D=M/gcd(M,|u|)≥N²，严格好时长≥η/(2N²)，η 分奇偶见题面。

**用途**　处理单方向余数族。

**边界**　与 9.3 任意余数及人数分组不同。

题目　[2.3](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-equal-residue-safe-measure)

### D04　闭窗禁时预算与最小永久门槛

**可复用工具** · 社区

N≥2，速率 w>0，长 L。最坏禁时为 U(wL)/w，U(y)=2⌊y⌋/N+min({y},2/N)。2≤m<N/2 时总费≤L 允许取等。

**用途**　为已有共同安全窗加入 m 个速度，可允许重复。

**边界**　须先有原组整窗安全。

题目　[3.1](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-forbidden-time-maximum) · [3.2](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-budget-threshold) · [3.3](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-common-safe-time)

### D05　短分母见证与同时失败计数

**可复用工具** · 社区

2≤D≤2N，先排除 D 整除任一差速。D≤N 时即合格，否则须存在单位 b 让所有余数避开 ±b。N=20 的指定 16 个分母可按固定偶位联合计数。

**用途**　小分母筛选与剩余规模核算。

**边界**　未过筛不意味着没有其他时刻。

题目　[4.1](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-reduced-denominator-test) · [4.2](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-primitive-residue-failure-count)

### D06　核心禁区重叠节省

**可复用工具** · 本组

3≤n≤11 个互异正整数速度，圆距≤1/20 算坏。好时长≥1−n/10+3/190+(n−3)7/500。

**用途**　5.1 第一合取覆盖 F06 全部 518 字节前件。138 个例外分类不另计。

**边界**　内部纸审和独立精确复算通过，主站状态另列。

题目　[5.1](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-core-forbidden-overlap) · [K01](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-periodic-time-splitting-and-speed-dilation) · [K04](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-shortest-congruence-square-and-phase-separation) · [K09](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-primitive-speed-extension-by-ratios) · [K02](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-closed-bad-arc-pair-overlap-formula) · [K03](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-primitive-triple-grid-and-central-arc-bounds) · [K05](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-nonadditive-triple-line-packing-bound) · [K11](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-bad-set-insertion-and-saving-induction) · [X01](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-centered-residue-common-arc-length) · [K06](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-low-overlap-ratios-and-triple-saving) · [K07](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-primitive-triple-candidate-cutoff) · [K08](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-finite-overlap-candidate-enumeration) · [K10](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-relaxed-speed-families-and-saving-certificates) · [X02](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-exact-overlap-exceptions-and-equality-witnesses)

推导　[proof.zh.md](notes/proof.zh.md)

### D07　小系数方向的格点空隙积分

**可复用工具** · 社区

p>400 素数，11 项 Vᵢ=paᵢ+cᵢu，绝对值互异，cᵢ∈{1,2,3}。双向计空隙，三倍人数分支和 401、409 高权比按题面。

**用途**　给 20 人特殊余数族的全盖测度上界。

**边界**　有限速度比修正仅在指定模数适用。

题目　[5.2](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-weighted-grid-gap-cover) · [5.3](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-triple-projection-cover-bounds) · [5.4](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-small-prime-cross-weight)

### D08　闭弧三角夹逼与短模关系低秩检验

**可复用工具** · 社区

闭弧长 K/n，夹逼次数≤n−1。11 项非零模 p 余数，p≥10¹² 素数，支撑≤3、高度≤19 的关系模秩≤8，则任意实初相的严格好位移比例>1/2000。

**用途**　F01 双弧交、F02 低秩及 6.2、6.3 较小素数的秩门和关系图合并。

**边界**　高度 19 的门槛不能照搬到所有 p>400。

题目　[6.1](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-closed-arc-trigonometric-sandwich) · [6.2](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-three-support-relation-ranks) · [6.3](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-two-support-relation-components) · [F01](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-short-relation-free-closed-arc-intersection) · [F02](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-height-nineteen-low-rank-shift-density)

### D09　高秩模关系恢复共同单位

**可复用工具** · 社区

同 D08 的 p、项数、支撑与高度，若秩≥9，存在同一 U≠0 与非零整数 aᵢ 使 uᵢ=aᵢU mod p，(Σ|aᵢ|)²≤575029477442178p。

**用途**　F03 把高秩分支转为弧长问题。

**边界**　K=Σ|aᵢ|，还须 p>CK 才能以格距进入好弧。

题目　[F03](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-short-relation-common-unit-coefficient-bound)

### D10　分斜率扩弧、分量计数及恢复真实时间

**可复用工具** · 社区·本组

异斜率组补长≥1081/9500，整数 C≥9，全盖测度≤(20/11)(1/10+1/C)。同斜率走 F05 的本原分量界。结合 D06、D08、D09，19 个互异正整数绝对差速中恰 8 个为 p 倍数，同点出发，T₂₃≤p<T₂₆ 给 ≥1/(220p)，p≥T₂₆ 给 ≥79/(9500p)。

**用途**　F06 对固定参照者的纸面组合，Tⱼ=575029477442178j²+1，p 为素数。

**边界**　F04、F05 已证。F06 与 6.6 主站分别核对，后者还有结构析取。p>400 到 T₂₃ 之间并无统一覆盖。

题目　[6.5](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-same-slope-enlarged-arc-measure) · [F04](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-moving-arc-cover-measure) · [F05](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-primitive-speed-strong-gap-count) · [F06](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-prime-divisibility-common-time)

### D11　多锚最坏重叠与低分分支重放

**可复用工具** · 社区·本组

模 401，11 个宽 41 条带。锚分>50 保证有余点。F11 增锚不降分，F12 的 1–9 加 (12,71) 或 (135,150) 两组用 1、7、9 和末项四锚保证≥51。

**用途**　双锚、三锚、四锚及轨道去重只计一次。

**边界**　两组均不能仅靠某一三锚过线。某个锚组失败不等于全盖。

题目　[6.4](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-two-anchor-shift-count) · [9.1.1](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-two-anchor-orbit-replay) · [9.1.2](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-three-anchor-shift-certificate) · [F11](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-four-anchor-low-branch-replay) · [F12](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-two-four-anchor-separation-certificates)

### D12　模 443 十二条带证书与方向类扩展

**可复用工具** · 社区·本组

12 条宽 43，任意相位。R04 原两组各保底 1 点，内部复算提高到 2、4 点。含原组的扩展共 44212 个按变号、置换、同一单位去重的多重集类，326 类模正负两两互异。

**用途**　给 21 人族的连续时间转移提供 h 个余点。

**边界**　R04 主站只覆盖两组。扩展四族分别保底 2、3、1、1 点，不能相加。

题目　[R04](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-twelve-strips-modulo-four-hundred-forty-three) · [T02](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-weighted-phase-cells-for-multiple-survivors) · [T03](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-simultaneous-weighted-strip-families)

推导　[paper.zh.md](notes/paper.zh.md) · [transfer443-independent.zh.md](notes/transfer443-independent.zh.md)

### D13　从格点转为连续好时长及单格外溢修正

**可复用工具** · 本组·社区输入

固定参照者，任意相对初相。8 个非零整数差速为 443 倍数，另 12 个整数差速符合 D12。0<886r≤44 时严格好时长≥[h(1−16r)−12(886r−43)₊]/443。

**用途**　r=1/21 时给 ≥5h/9303，应用于 9.3、9.4 的指定子族。

**边界**　更换参照者要复查。只在右端为正时给存在性。

题目　[T01](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-strict-time-from-modular-strip-surplus)

推导　[transfer443-independent.zh.md](notes/transfer443-independent.zh.md) · [paper.zh.md](notes/paper.zh.md)

### D14　闭阈值面树与整除参数压缩

**可复用工具** · 社区·本组

固定人数、有理门槛 0<α<1/2。用零式、整除、局部赋值和 CRT 恢复。7.1 要有理线性规划见证，7.4 限 400<p<T 的终端组和指定局部信息。

**用途**　固定维数的理论判定，可保留整除条件。

**边界**　没有实际遍历全部 19 维，亦未得任意人数的统一结论。

题目　[7.1](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-closed-face-divisibility-tree) · [7.2](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-homogeneous-divisibility-reduction) · [7.3](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-local-valuation-compression) · [7.4](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-terminal-crt-velocity-recovery)

### D15　指定端点面递归与同一时刻定位

**可复用工具** · 社区·本组

19 个正整数差速，端点固定于 1/20 或 19/20。至少 10 个固定端点有社区递归，9、8 端点由纸面分支扩展，周期门槛分别为 12100、150000。F07 允许任意两正模数和半开目标区间。

**用途**　二分恢复、确定性分箱和共同参数解决同一指定面是否有解。

**边界**　F08–F10 当前状态另列。不能只依据一个面无解排除其他面或全开区域。

题目　[9.2.1](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-face-subgrid-closed-bad-count) · [9.2.2](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-large-period-binary-witness) · [9.2.3](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-pinned-face-branch-certificate) · [F07](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-two-grids-common-parameter) · [F08](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-ten-open-face-compression) · [F09](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-sparse-eleven-binary-grid) · [F10](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-eleven-open-face-reduction)

### D16　实短关系与好时刻下密度

**可复用工具** · 社区

19 个非零实差速。实等式的有理秩 R(838)≤8 时任意初相好时刻下密度>93927/10⁸，R(6798)≤9 且零初相时>33460/10⁸。

**用途**　8.2 反向给无严格好时刻时高度 680、2791 的短关系。

**边界**　实等式与模关系分开，严格好时刻排除压线。

题目　[8.1](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-short-relations-lower-density) · [8.2](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-true-integer-relations-rank)

### D17　从较少人数结论推出速度和界

**条件归约** · 社区

假设每个 m<19 的正整数差速族均有 ≥1/(m+1) 的共同时间。19 项本原正整数反例速度和≤29118232291370609660313。

**用途**　把反例搜索化为有限高度。

**边界**　所有较小规模的统一输入须先满足。未实际穷举。

题目　[8.3](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-primitive-sum-conditional-bound)

### D18　未覆盖的素数整倍和全体实速度

**研究目标** · 本组

6.6 要原结构析取。9.3 要 N≥20、p>N²、恰 ⌊2N/5⌋ 个倍数且允许任意非零余数。9.4 要每个 N≥2 的实速度和每位参照者。

**用途**　标出 D06–D17 的应用边界。

**边界**　这些目标不计工具。

题目　[6.6](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-large-prime-common-shift-measure) · [9.3](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-prime-block-arbitrary-residues) · [9.4](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-full-conjecture)

### D19　有误差的共同平移与跨模数转移

**可复用工具** · 本组·社区输入

奇数 q，k 个方向的宽 w 条带任意相位至少空 h 格。若 q 个平移满足逐项逼近，外组逐项 r+eᵢ≤w/(2q)，核心 c 人，则严格好时刻下密度≥(h/q)(1−2cr−2Σ核心eⱼ)₊，整数差速可取一周。

**用途**　用 D11、D12 的有限证书处理其他模数和近似方向。p≥120666 的指定余数构造覆盖 N=21 至 25 的子族。

**边界**　共同单位、短代表同余与误差预算须逐项满足。N=26 并集界已不保正。独立复算及纸审通过。

推导　[offsets.zh.md](notes/offsets.zh.md)

## 推导与核算说明

- [从模 443 的十二条带到任意初相的连续好时长](notes/paper.zh.md)
- [一个有限格点证书怎样用于别的模数](notes/offsets.zh.md)
- [5.1 的可分离证明稿](notes/proof.zh.md)
- [B · 2.R 的任意余数筛](notes/grid-proof.zh.md)
- [B · 20 人 2.R 在充分大素数下的任意余数](notes/grid-large.zh.md)
- [B · 把 2.R 的无界速度变成可核对的有限证书](notes/grid-finite.zh.md)
- [B · 20 人八加十一，同一生成元的前三个倍数](notes/triple-proof.zh.md)
- [B　超过半数的例外同余时，怎样同时选核心时刻与位移](notes/equal-residue.zh.md)
- [模 443 十二条带及任意初相转移独立复核](notes/transfer443-independent.zh.md)

## 按题号查工具

|题号|主工具|题目摘录|
|---|---|---|
|[1.1](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-rational-grid-count)|D01|有理网格上的共同好点。设 r≥1，m≥0，D 和 L 为正整数，D 整除 L。给定 m 行 r 列的整数矩阵 C，每行指定一…|
|[1.2](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-rational-phase-transfer)|D01|把共同相位传回正时间。给定 k≥1 个非零实数 vᵢ，其有理线性张成空间的维数为 r。证明存在互异的原行编号 bⱼ、正整数 …|
|[2.1](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-three-choice-shift)|D02|带误差的三选一平移。设 e≥1，A 是 e 阶实矩阵，给定每行的符号 σᵢ∈{−1,1}。把 x 到最近整数的距离记为 ρ(…|
|[2.2](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-ternary-residue-shift)|D02|三进制整数位移。固定整数 M≥2、e≥1、a、有序的整数速度 uᵢ 和符号 σᵢ=±1。下标从 1 到 e，ρ 表示到最近整…|
|[2.3](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-equal-residue-safe-measure)|D03|同一有符号余数的严格好时长。固定一位参照者，N≥7 人同点出发。令 e=⌊N/2⌋+1、c=N−1−e。非零整数差速中 c …|
|[3.1](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-forbidden-time-maximum)|D04|单人禁区的最大占时。给定整数 N≥2、任意实数起点 s、窗长 L>0 和速率 w>0。把 x 到最近整数的距离记为 ρ(x)…|
|[3.2](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-budget-threshold)|D04|单人预算的最小永久门槛。设整数 2≤m<N/2，β=2/N，U(y)=β⌊y⌋+min({y},β)，{y} 为小数部分，K…|
|[3.3](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-common-safe-time)|D04|在总预算取等时找到共同安全时刻。设整数 2≤m<N/2，ρ 为到最近整数的距离，β=2/N，U(y)=β⌊y⌋+min({y…|
|[4.1](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-reduced-denominator-test)|D05|短分母的既约时刻判据。给定整数 N≥2、2≤D≤2N 及 N−1 个正整数差速 vᵢ。证明存在 0<a<D 且与 D 互素的…|
|[4.2](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-primitive-residue-failure-count)|D05|固定偶位的联合失败计数。模 M=178097715235440，取 19 个有序余数，要求与 M 整体互素，偶数位置恰为给定…|
|[5.1](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-core-forbidden-overlap)|D06|核心跑者禁区的重叠节省。在单位时间内，把正整数速度 v 的禁区定义为 vt 到最近整数距离至多 1/20 的时刻集。对 3 …|
|[5.2](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-weighted-grid-gap-cover)|D07|格点空隙的双向加权界。取素数 p>400、模 p 非零的 u、十一条绝对值互异的速度 Vᵢ=paᵢ+cᵢu，系数为 1、2 …|
|[5.3](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-triple-projection-cover-bounds)|D07|三倍方向的投影覆盖界。取素数 p>400、模 p 非零的公共生成元 u，以及 11 个绝对值互异的有符号整数速度 Vᵢ=pa…|
|[5.4](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-small-prime-cross-weight)|D07|401 和 409 的高权速度比。对二倍方向在前、三倍方向在后的速度对，设约分并统一符号后的速度为 r、s，令 d=(3r−…|
|[6.1](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-closed-arc-trigonometric-sandwich)|D08|闭弧的三角多项式夹逼。设整数 1≤K<n，圆上闭弧长 L=K/n，指标为 I。构造次数至多 n−1 的实三角多项式 V、Q，…|
|[6.2](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-three-support-relation-ranks)|D08|三项模关系的两道秩门。取素数 p>400、十一项非零余数 uᵢ 和任意初相 zᵢ。沿同一位移 ℓ 模 p 检查 ρ(zᵢ+ℓ…|
|[6.3](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-two-support-relation-components)|D08|两项模关系图。取素数 p>400、十一项非零余数 uᵢ 与任意初相。若两项余数有一条系数均非零、绝对值至多 378 的整系数…|
|[F01](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-short-relation-free-closed-arc-intersection)|D08|两条闭坏弧的共同命中率。设素数 p≥10¹²，u、v 是模 p 的两个非零余数。若系数绝对值都至多 19 的整数关系 au+…|
|[F02](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-height-nineteen-low-rank-shift-density)|D08|高度 19 下的低秩位移比例。设素数 p≥10¹²，取十一项非零模 p 余数 uᵢ，可以重复。考察所有满足 Σhᵢuᵢ≡0 …|
|[F03](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-short-relation-common-unit-coefficient-bound)|D09|九条短模关系的共同单位。设素数 p≥10¹²，取十一项非零模 p 余数 uᵢ，可以重复。若存在九条在模 p 线性独立的整数关…|
|[6.5](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-same-slope-enlarged-arc-measure)|D10|同斜率合弧与全覆盖时间。给 1≤n≤11 组整数 aᵢ 及正整数 cᵢ，记 K=∑cᵢ、ρ 为到最近整数的距离。固定参数 0…|
|[F04](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-moving-arc-cover-measure)|D10|异斜率闭弧的全盖测度。取十一对整数 aᵢ,cᵢ，其中 cᵢ>0，按斜率 aᵢ/cᵢ 分成至少两组。ρ 表示到最近整数的距离。…|
|[F05](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-primitive-speed-strong-gap-count)|D10|互素速度组的好分量计数。给定十一项互异正整数 dᵢ，全组最大公因数为一。取单位圆上所有 dᵢx 到最近整数的距离都严格大于 …|
|[F06](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-prime-divisibility-common-time)|D10|二十人中八项被素数整除时的共同好时长。记 ρ 为到最近整数的距离。速度组的好时长是 (0,1) 中所有速度 v 同时满足 ρ…|
|[6.4](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-two-anchor-shift-count)|D11|401 点圆格的双锚判据。方向 a 的 41 点块为乘 a 后落在连续 41 个余数中的位置。每个闭禁弧的格点可被一个块包含…|
|[9.1.1](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-two-anchor-orbit-replay)|D11|401 点格的双锚漏判名册。输入是给定有限族，其元素为十一项非零模余数，多重数保留。允许公共非零缩放、各项变号和重排。把每项…|
|[9.1.2](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-three-anchor-shift-certificate)|D11|401 点圆格的三锚证书。给定 11 个非零方向和三个不同的锚下标。沿每个方向取一个 41 点块，首锚平移归零。对另外两锚的…|
|[F11](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-four-anchor-low-branch-replay)|D11|在模 401 的群中，十一条带分别由非零方向 vᵢ 和相位 sᵢ 指定，包含 vᵢx−sᵢ 的最小非负剩余小于 41 的所有…|
|[F12](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-two-four-anchor-separation-certificates)|D11|在模 401 中，方向 v 的相位 s 条带包含 v x−s 的最小非负剩余小于 41 的所有 x。锚分数等于锚内重复数，加…|
|[R04](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-twelve-strips-modulo-four-hundred-forty-three)|D12|这是一个开放的有限覆盖问题。分别取模 443 的十二个方向 1 至 10 加 12、71，以及 1 至 10 加 135、1…|
|[7.1](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-closed-face-divisibility-tree)|D14|闭阈值面树。给定正整数差速和有理阈值 α∈(0,1/2)，把每个坐标指定为开区间 (α,1−α) 或左右端点。证明有非零轨道…|
|[7.2](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-homogeneous-divisibility-reduction)|D14|齐次整除降维。输入正整数速度上的有限分支，含齐次零式、严格正不等式以及公因数整除的真值。证明每个有理闭包行都有正整数清分母乘…|
|[7.3](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-local-valuation-compression)|D14|局部赋值压缩。给有限非零整数行，包含单位坐标行，并以 H 控制所有子式。对每个素数，把已有整数见证给出的全有限行赋值模式压入…|
|[7.4](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-terminal-crt-velocity-recovery)|D14|终端 CRT 恢复。给定 400<p<T 的分组素数及终端整除行。十九条输出行对每组有序正参数均给互异正速度。小素数、坏子式…|
|[9.2.1](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-face-subgrid-closed-bad-count)|D15|贴边子格计数。取正整数 g,L 且 L 整除 g，任意整数速度 v 和实初相。沿 g/L 个位置取步长 Lv/g 的相位小数…|
|[9.2.2](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-large-period-binary-witness)|D15|大周期见证定位。设 r 为一至九个开坐标，初相为整数 aᵢ 除以 20g，子格周期 dᵢ>⌊10r/(10−r)⌋。以两个整…|
|[9.2.3](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-pinned-face-branch-certificate)|D15|指定面递归证书。给十九个正整数差速，至少十个坐标固定于左右端点，其余要严格位于两端之间。判定相容时间格，并证明小周期分支的步…|
|[F07](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-two-grids-common-parameter)|D15|两个圆格的共同参数。给正模数 d、e 及各自的单位 a、b，取 a 的逆元 w。要求同一自然数 t 使 at 模 d 和 b…|
|[F08](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-ten-open-face-compression)|D15|九个指定端点和十个严格坐标。给十九个正整数差速，九项指定为 1/20 或 19/20，另十项须严格在两者之间。证明同一正时间…|
|[F09](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-sparse-eleven-binary-grid)|D15|十一项的确定性分箱。模 h 的十一条圆周轨道有任意有理初相、整数步长，周期均大于 150000。若能分成三个非空组，跨组无两…|
|[F10](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-eleven-open-face-reduction)|D15|八个指定端点与十一个严格坐标。假定有一个对十项有理初相严格命中正确且完备的求解器。十九个正整数差速中八项指定为 1/20 或…|
|[8.1](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-short-relations-lower-density)|D16|短关系与好时刻下密度。给定 19 个非零实差速 vᵢ，可有负号或重复。R(H) 为所有满足 Σhᵢvᵢ=0 且各 \|hᵢ\|≤…|
|[8.2](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-true-integer-relations-rank)|D16|实差速的短整数关系。给定 19 个非零实数 vᵢ，允许重复及负号，初相全为零。若对每个正时刻 t，都有某个 i 使 vᵢt …|
|[8.3](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-primitive-sum-conditional-bound)|D17|较少人数结论下的速度总和界。假设对每个 1≤m<19 与任意 m 个正整数差速，都有一个正时刻使各差速乘时间到整数的距离至少…|
|[6.6](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-large-prime-common-shift-measure)|D18|充分大素数下的共同位移。设素数 p≥T=2609286180043468971676，D²=3⁹·39¹⁶·49²。十一项非…|
|[9.3](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-prime-block-arbitrary-residues)|D18|去掉余数限制的素数整倍子族。设 N≥20 为整数，p 为大于 N² 的素数。固定一名参照跑者，给出 N−1 个两两不同的正整…|
|[9.4](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-full-conjecture)|D18|完整孤独跑者猜想。给定任意整数 N≥2，在周长为一的圆上，N 位跑者同时从同一点出发，以两两不同的恒定实速度运动，速度可正、…|
|[K01](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-periodic-time-splitting-and-speed-dilation)|D06|周期分段与速度缩放。在开单位区间内，正整数速度 v 的坏时刻满足 vt 到最近整数的距离至多 1/20。证明单个坏集长 1/…|
|[K04](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-shortest-congruence-square-and-phase-separation)|D06|本原非加法三元组的最短关系。设 0<a<b<c，总公因数为 1，且 a+b≠c。在 2 至 ⌊√c⌋ 中找最小 h，使 (h…|
|[K09](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-primitive-speed-extension-by-ratios)|D06|本原速度组的有理扩张。给定本原非加法递增正三元种子表 E。称一个正整数集为合法组，若总公因数为 1，且每个递增三元组加法成立…|
|[K02](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-closed-bad-arc-pair-overlap-formula)|D06|闭坏弧双交的精确长度。正整数 x<y 在开单位时间窗中各有一组坏时刻，判定条件是速度乘时间到最近整数的距离至多 1/20。把…|
|[K03](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-primitive-triple-grid-and-central-arc-bounds)|D06|本原三交与中央弧。记 Bᵥ 为 (0,1) 中 vt 到最近整数距离至多 1/20 的坏集，J(x,y) 为双交长。正整数 …|
|[K05](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-nonadditive-triple-line-packing-bound)|D06|非加法三元组的直线计数上界。设正整数 a<b<c 的总公因数为 1 且 a+b≠c。把 ra+sb≡0 模 c 的非零整数关…|
|[K11](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-bad-set-insertion-and-saving-induction)|D06|抽象坏集族的节省量归纳。正整数指标各带 (0,1) 内长 1/10 的可测集，已给有理双交长和三交上界。节省量为组大小除以 …|
|[X01](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-centered-residue-common-arc-length)|D06|用居中余数精确求交长。给定非空有限正整数速度组 D，最大速度为 c。在 (0,1) 内，速度 v 的坏时刻满足 vt 到最近…|
|[K06](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-low-overlap-ratios-and-triple-saving)|D06|低交比与三人起点。对正整数速度 x,y，对不同速度用约分后的 a<b 计算双交数 J=(4ab+f(a+b)−f(b−a))…|
|[K07](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-primitive-triple-candidate-cutoff)|D06|低增量三元组的截断。取本原非加法正整数 a<b<c，用约分双交数 J，设 H 为两大边和，M 为最大两两公因数。三交上界 U…|
|[K08](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-finite-overlap-candidate-enumeration)|D06|放宽三元表的完整计数。在正整数 a<b<c 中，只取本原且 a+b≠c 的组。H 为两大双交数之和，U 为所有适用的公因数、…|
|[K10](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-relaxed-speed-families-and-saving-certificates)|D06|放宽合法组的扩张与节省证书。给定恰好由 c≤90 的本原非加法低增量三元组组成的 1196 项表，低增量指两大双交和减适用三…|
|[X02](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-exact-overlap-exceptions-and-equality-witnesses)|D06|精确例外与取等见证。给定 c≤90 的本原非加法低增量三元表，按双交和与三交上界筛得 1196 项。在该表内改用精确交长，保…|
|[T01](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-strict-time-from-modular-strip-surplus)|D13|在单位圆上任选一名参照者，二十项相对速度为非零整数，初相任意。八项为 443 的倍数，另十二项模 443 为 ±udᵢ，其中…|
|[T02](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-weighted-phase-cells-for-multiple-survivors)|D12|任取正模数、自然数带宽 k、正整数 h。每个坐标允许一组方向，所选首方向为 1。用有限多个坐标集合的直积覆盖首相位为零的全部…|
|[T03](https://www.goldbach.tech/api/v1/tasks/L-lonely-runner-simultaneous-weighted-strip-families)|D12|模 443 给十二方向 d 任取相位 s。余点 x 须使各 dᵢx−sᵢ 的最小非负剩余至少 43。证明以下余点下界，重复选…|
