# Vizing 支配数

设 $g,h$ 是两因子支配数。母题要求每个笛卡尔积支配集至少有 $gh$ 个顶点。可分别研究局部覆盖、补标签、特定图族和通用常数。

- [有理数重放](replay.py)核对 Wu–Peng 的 $1401/2000$ 路线。由上游数值分箱和本地替换权生成[精简证书](boxes.json)，保留 69 条实际使用的行。97 个叶给出非负线性组合矛盾，25 个靠端点排除。图论输入另见 7.1–7.13。末尾 7.B 是标量松弛测试，没有构造真实图反例。
- [局部矩形](vbase_samples.py)、[补标](label_samples.py)、[分数团](vweight_samples.py)、[小图对](vopen_samples.py)及[计数因子](factor_samples.py)用于有限试验。6.3 和 6.4 仍是研究题。6.5 说明有限范围的传递条件，不能推到任意阶。
- 1.3 的旧稿有一处笔误，已依公开题面改成补集大小至多 m。在 2m 元集合中，恰好这样才能命中所有 m+1 元子集。

## 工具卡与对应题目

共 10 组可复用工具、2 组条件归约。题号只在本研究方向内有效。最新一批和较早题目共 42 道，精确声明、假设、依赖及出处见 [tasks.json](tasks.json)。一题可涉及多个工具，这里按主要用途索引。

### V01　最小覆盖分块与双侧矩形投影

**可复用工具** · 本组·公开输入

U 是互不相邻的互斥团并，T 任意。D 从整个积图选点支配 U×T，则 |D|≥γ_G(U)γ_H(T)。

**用途**　从全图选中心仍可给局部目标收费，包含分裂图的独立目标。

**边界**　任意 U 未必满足团条件。

题目　[6.6](https://www.goldbach.tech/api/v1/tasks/L-vizing-one-edge-drop-and-packing-pair-completion) · [1.1](https://www.goldbach.tech/api/v1/tasks/L-vizing-minimum-domination-block-replacement) · [1.3](https://www.goldbach.tech/api/v1/tasks/L-vizing-split-graph-independent-target) · [1.2](https://www.goldbach.tech/api/v1/tasks/L-vizing-cluster-rectangle-projection-bound)

### V02　打包与余块双重计数

**可复用工具** · 本组·公开输入

任意子集 S 有 2γ_F(S)≤|S|+ρ_F(S)。给定 G 的打包，余区支配数 s，中心外邻区与余区用点 b,w，有 3w+b≥s(2γ(H)−ρ(H))。

**用途**　给积支配集增加可联立的成本约束。

**边界**　同一分块、同一支配集，不可取不同最优解拼接。

题目　[2.1](https://www.goldbach.tech/api/v1/tasks/L-vizing-packing-pairing-completion) · [2.2](https://www.goldbach.tech/api/v1/tasks/L-vizing-packing-column-neighborhood-counts) · [2.3](https://www.goldbach.tech/api/v1/tasks/L-vizing-packing-remainder-block-counts)

### V03　分数团覆盖容量

**可复用工具** · 本组·公开输入

n 个团覆盖每点恰 a 次，X 所收团权≤(n−ag+a)|X|，g=γ(G)。

**用途**　配合静态投影，偶阶完全图线图 L(K₂ₘ) 达系数一。

**边界**　依赖覆盖设计。一般图不能保证同一系数。

题目　[3.1](https://www.goldbach.tech/api/v1/tasks/L-vizing-fractional-clique-cover-capacity) · [3.2](https://www.goldbach.tech/api/v1/tasks/L-vizing-even-complete-line-graph-product)

### V04　同一张动态标签表与配对容量

**可复用工具** · 本组·公开输入

先为 G 的全部 X 指定符合 R1–R5 的规则，再取任意 H、D，有 M|D|≥|Λ|γ(H)。固定配对可用最小命中集验容量。

**用途**　ρ(G)≥γ(G)−1、十点例与指定多块族 γ=3r+1、ρ=r+1 均可给系数一。

**边界**　需 |Λ|≥Mγ(G)。八行静态缺口≥r/5 仅限规定的双叶子族。

题目　[6.3](https://www.goldbach.tech/api/v1/tasks/L-vizing-scaled-certificates-at-packing-deficit-two-or-three) · [4.1](https://www.goldbach.tech/api/v1/tasks/L-vizing-simultaneous-omissions-with-protected-heads) · [8.1](https://www.goldbach.tech/api/v1/tasks/L-vizing-paired-test-demands-as-transversals) · [8.3](https://www.goldbach.tech/api/v1/tasks/L-vizing-edge-critical-blocks-from-minimal-covers) · [4.2](https://www.goldbach.tech/api/v1/tasks/L-vizing-uniform-label-tables-on-cartesian-products) · [8.2](https://www.goldbach.tech/api/v1/tasks/L-vizing-relative-costs-for-a-clique-and-twins) · [4.3](https://www.goldbach.tech/api/v1/tasks/L-vizing-one-center-packing-deficit-table) · [4.4](https://www.goldbach.tech/api/v1/tasks/L-vizing-ten-vertex-static-limit-and-dynamic-labels) · [9.1](https://www.goldbach.tech/api/v1/tasks/L-vizing-simultaneous-labels-on-shared-edge-blocks) · [9.2](https://www.goldbach.tech/api/v1/tasks/L-vizing-eight-rows-for-shared-edge-static-bounds)

### V05　极小反例的联合商像约束

**条件归约** · 本组·公开输入

假设有反例，先最小总阶再最大总边数。固定同一个最小 D，亏损 δ，联合商像损失 c，支配数降 e,f，非平凡合并满足 δ+c≤eh+fg−ef。

**用途**　同时约束两边的所有合并，排除不相容的候选。

**边界**　未排尽所有候选。

### V06　有理分箱、非负组合与压缩整数反证

**可复用工具** · 本组·公开输入

沿用 Wu–Peng 的图论不等式，只在经核四列的闭叶箱应用 7.13。69 行、97 个整数权叶及 25 个排除叶的精确重放支持非空有限图比值>1401/2000。

**用途**　留作通用常数下界的有限证明核对，替换权与图论推导合计一组。

**边界**　70.05% 属上游已有界。未证最少行、最优常数或系数一。

题目　[7.1](https://www.goldbach.tech/api/v1/tasks/L-vizing-trimming-into-limited-sets) · [7.2](https://www.goldbach.tech/api/v1/tasks/L-vizing-redundant-center-row-replacement) · [7.12](https://www.goldbach.tech/api/v1/tasks/L-vizing-two-residual-rectangle-charges) · [7.13](https://www.goldbach.tech/api/v1/tasks/L-vizing-rational-box-relaxation-and-refinement) · [7.14](https://www.goldbach.tech/api/v1/tasks/L-vizing-closed-box-affine-certificate-soundness) · [7.B](https://www.goldbach.tech/api/v1/tasks/L-vizing-sharp-packing-product-correction) · [7.3](https://www.goldbach.tech/api/v1/tasks/L-vizing-arbitrary-center-partition-ledger) · [7.15](https://www.goldbach.tech/api/v1/tasks/L-vizing-two-orientation-real-system-exclusion) · [7.4](https://www.goldbach.tech/api/v1/tasks/L-vizing-reservation-and-exact-density-slice) · [7.5](https://www.goldbach.tech/api/v1/tasks/L-vizing-clean-row-packing-selection) · [7.7](https://www.goldbach.tech/api/v1/tasks/L-vizing-correlated-sampling-on-limited-sets) · [7.10](https://www.goldbach.tech/api/v1/tasks/L-vizing-empty-crossing-witness-count) · [7.6](https://www.goldbach.tech/api/v1/tasks/L-vizing-limited-set-local-cover-charges) · [7.9](https://www.goldbach.tech/api/v1/tasks/L-vizing-exclusive-cells-and-center-capacity) · [7.8](https://www.goldbach.tech/api/v1/tasks/L-vizing-pointwise-limited-bound-and-trimming) · [7.11](https://www.goldbach.tech/api/v1/tasks/L-vizing-truncated-incidence-charge-inequalities) · [7.A](https://www.goldbach.tech/api/v1/tasks/L-vizing-strict-product-domination-bound)

推导　[finite.zh.md](notes/finite.zh.md)

### V07　枚举覆盖与角色表的有限验真

**条件归约** · 本组·公开输入

若逐层扩展、同构见证和角色表小类型 C1–C7 完备，可合成相应阶的支配数四结论。

**用途**　检验 Han 既有图表，给定 778 图凭据及 487 个 12 阶样本已复验。

**边界**　10、11 阶逐层锁版覆盖和 12 阶完整性不同于样本通过。

题目　[6.4](https://www.goldbach.tech/api/v1/tasks/L-vizing-twelve-vertex-rank-four-all-partners) · [6.5](https://www.goldbach.tech/api/v1/tasks/L-vizing-twelve-vertex-enumeration-and-role-transfer) · [10.1](https://www.goldbach.tech/api/v1/tasks/L-vizing-prefix-extension-witnesses-for-critical-graphs) · [10.2](https://www.goldbach.tech/api/v1/tasks/L-vizing-finite-role-checks-for-four-labels)

推导　[finite.zh.md](notes/finite.zh.md)

### V08　布尔理想反射与低次平方插值

**可复用工具** · 本组·公开输入

两因子支配数均 1，d=n_G+n_H−1≥2，最优次数 ⌈d/2⌉，d=1 取 0。无边因子且 k_H=n_H−d≥1 时，每行得次数≤d 的单平方。

**用途**　处理指定代数证书，包括 d=5。

**边界**　有限布尔反射及插值有公开先例。限这两种参数族，尚无一般图证书。

推导　[independent-final.zh.md](notes/independent-final.zh.md)

### V09　重复独立块的矩形最优与稳定性

**可复用工具** · 本组·公开输入

点侧团、块侧独立，两侧复制数 L,M≥1，矩形最优值为两侧分派命中费用最小值 opt，整图在 opt 和 opt+|X||Y| 之间。

**用途**　解释四个因子参数固定而平方支配数可无界的构造。

**边界**　最优矩形排除块对块中心须 max(L,M)>1。

### V10　分数闭邻域点权收费

**可复用工具** · 本组·公开输入

任意 U、T，U 上非负权在每个闭邻域内总和≤1。覆盖 U×T 即有 |D|≥γ_H(T)Σ_Uw。

**用途**　把 V01 的目标形状条件换成权重可行性。

**边界**　分数权总量不必达到 γ_G(U)。

### V11　Roman 多单位需求的 Hall 匹配

**可复用工具** · 本组·公开输入

S 独立，非锚至多邻接 k 个锚，S×T 的零权点开邻域权≥k。权重拆分后至少 |S|γ_H(T)。

**用途**　无爪图 k≥2 的 Roman 下界。

**边界**　需求和成本不同，不能直接推出普通支配数。

### V12　任意阶 γ=4 与一般猜想

**研究目标** · 本组

分别要求任一 γ(G)=4 的 G 及所有有限 G，伙伴 H 任意。

**用途**　界定两项开放研究入口。

**边界**　前述特例无完整合并结论。

题目　[6.1](https://www.goldbach.tech/api/v1/tasks/L-vizing-domination-four-against-every-partner) · [6.2](https://www.goldbach.tech/api/v1/tasks/L-vizing-cartesian-product-domination-conjecture)

### V13　双支配集投影与平面关联图容量

**可复用工具** · 本组·公开输入

有限射影或仿射平面关联图与任意有限伙伴，非负列价给系数一，普通支配下界再加伙伴有边分量数。

**用途**　包含 Fano 关联图这一 14 点 γ=4 例。

**边界**　修订版已过纸审。带权正余量另限有边分量、每列正价、最高价低于最低价两倍和两项严格图条件。

推导　[planes-final-proofs.zh.md](notes/planes-final-proofs.zh.md)

## 推导与核算说明

- [7　同一套记号和要证明的 69 行](notes/basis.zh.md)
- [70.05% 这一步究竟算了什么](notes/finite.zh.md)
- [有限平面关联图的闭环](notes/planes-final-proofs.zh.md)
- [新增路线的数学核对](notes/expanded-proofs.zh.md)
- [八张扩展卡的定稿差异复核](notes/independent-final.zh.md)
- [局部覆盖、补标与极小反例](notes/plan.zh.md)

## 按题号查工具

|题号|主工具|题目摘录|
|---|---|---|
|[7.1](https://www.goldbach.tech/api/v1/tasks/L-vizing-trimming-into-limited-sets)|V06|用覆盖缺额保留二受限点。有限简单图 G 的顶点子集 U 需要最少 a 个中心支配，中心可在 U 外。u 为闭邻域两两不交的最…|
|[7.2](https://www.goldbach.tech/api/v1/tasks/L-vizing-redundant-center-row-replacement)|V06|全行替换。设 D 支配非空有限图的笛卡尔积 G□H，T 为固定行 g 中的列集，Q 是 H 的任意中心集。把余区 Z=V(H…|
|[7.12](https://www.goldbach.tech/api/v1/tasks/L-vizing-two-residual-rectangle-charges)|V06|余块矩形的两种覆盖费。设 D 支配非空有限 G□H，k,l 是支配数，p,q 是最大打包比。H、G 余区的最少覆盖数与打包大…|
|[7.13](https://www.goldbach.tech/api/v1/tasks/L-vizing-rational-box-relaxation-and-refinement)|V06|有理盒上的外放与更新。取 0≤p₀≤p≤p₁≤251/500，q 同理，固定 d=1401/2000，t=3d−2。L、U …|
|[7.14](https://www.goldbach.tech/api/v1/tasks/L-vizing-closed-box-affine-certificate-soundness)|V06|闭矩形切分与有理组合的可靠性。母盒在 [0,251/500]² 内，取盒内点 q≤p，满足 p−q≤3d−2、p+q−pq≤…|
|[7.B](https://www.goldbach.tech/api/v1/tasks/L-vizing-sharp-packing-product-correction)|V06|开放研究目标。打包乘积的极限系数。对所有非空有限简单无向图 G、H，令 k、l 分别为两图支配数，即覆盖全图的最少闭邻域数。…|
|[7.3](https://www.goldbach.tech/api/v1/tasks/L-vizing-arbitrary-center-partition-ledger)|V06|任意中心的分区恒等式。D 支配非空有限 G□H，M=\|D\|，k,l 为两图支配数，u 为 G 打包数。H 中任选 r 个中心…|
|[7.15](https://www.goldbach.tech/api/v1/tasks/L-vizing-two-orientation-real-system-exclusion)|V06|排除双方向实数系统。固定 d=1401/2000，t=3d−2，0≤q≤p≤251/500，p−q≤t，p+q−pq≤d。证…|
|[7.4](https://www.goldbach.tech/api/v1/tasks/L-vizing-reservation-and-exact-density-slice)|V06|预留点与精确比值。D 支配非空有限 G□H，k,l 为支配数，u,v 为闭邻域打包数，p=u/k，q=v/l，d=\|D\|/(…|
|[7.5](https://www.goldbach.tech/api/v1/tasks/L-vizing-clean-row-packing-selection)|V06|互不干扰的行。设 D 支配非空有限 G□H。令 k,u 是 G 的支配、打包数。H 中取打包 Q 和余区最小覆盖分块。对 h…|
|[7.7](https://www.goldbach.tech/api/v1/tasks/L-vizing-correlated-sampling-on-limited-sets)|V06|二受限集上的相关抽样界。D 支配非空有限图 G□H，k,l 是支配数，q 是 H 打包数除以 l，t=3\|D\|/(kl)−2…|
|[7.10](https://www.goldbach.tech/api/v1/tasks/L-vizing-empty-crossing-witness-count)|V06|空交叉口的单见证界。设 D 支配非空有限 G□H。两图最大打包大小为 u,v。Mₚₚ、Mₚᵦ、Mᵦₚ 计中心与开壳两类交叉点…|
|[7.6](https://www.goldbach.tech/api/v1/tasks/L-vizing-limited-set-local-cover-charges)|V06|逐级收费的四组局部界。D 支配非空有限 G□H，k,l 为支配数，p,q 为打包数除以支配数，d=\|D\|/(kl)。每个二受…|
|[7.9](https://www.goldbach.tech/api/v1/tasks/L-vizing-exclusive-cells-and-center-capacity)|V06|中心交叉的互斥与容量。D 支配非空有限 G□H。两侧各取最大打包，大小 u,v，中心、开壳、余区记为 P,B,W。Mᵢⱼ 是…|
|[7.8](https://www.goldbach.tech/api/v1/tasks/L-vizing-pointwise-limited-bound-and-trimming)|V06|受限上界的更新与余块修剪。D 支配非空有限 G□H，支配数 k,l，打包比 p,q<1，d=\|D\|/(kl)，t=3d−2。…|
|[7.11](https://www.goldbach.tech/api/v1/tasks/L-vizing-truncated-incidence-charge-inequalities)|V06|中心外的截断权。D 支配非空有限 G□H，支配数 k,l，打包比 p,q，n=kl，d=\|D\|/n，t=3d−2。两侧取最大…|
|[7.A](https://www.goldbach.tech/api/v1/tasks/L-vizing-strict-product-domination-bound)|V06|严格的七成以上支配数下界。对任意两个非空有限简单无向图 G、H，令 k、l 分别为它们的支配数，即覆盖全体顶点的最少闭邻域个…|
|[6.6](https://www.goldbach.tech/api/v1/tasks/L-vizing-one-edge-drop-and-packing-pair-completion)|V01|补一条边与打包中心的补全。设有限图的支配数为 g≥2，覆盖任一目标时允许在全图选中心。大小不超过 g 的点集 P 能扩为最小…|
|[6.3](https://www.goldbach.tech/api/v1/tasks/L-vizing-scaled-certificates-at-packing-deficit-two-or-three)|V04|开放研究目标，支配数四且打包数至多二的动态凭据。设有限图 G 的支配数为四，补任一缺边降至三，且最多选出两个闭邻域互不相交的…|
|[6.4](https://www.goldbach.tech/api/v1/tasks/L-vizing-twelve-vertex-rank-four-all-partners)|V07|开放研究目标，十二阶左因子与任意右因子。设 G 是恰有十二个顶点、支配数恰为四的有限简单图。对任意有限简单图 H 以及支配笛…|
|[6.5](https://www.goldbach.tech/api/v1/tasks/L-vizing-twelve-vertex-enumeration-and-role-transfer)|V07|十二阶图表和四标角色凭据的条件传递。从空图开始，假设逐层代表表对所有通过度数与支配下界筛选的单点扩展给出同构去向。终层保留加…|
|[1.1](https://www.goldbach.tech/api/v1/tasks/L-vizing-minimum-domination-block-replacement)|V01|设有限简单图的目标集为 T，Q 是覆盖 T 的一个最小点集。中心可以在目标集外，覆盖允许中心自身。证明 T 能分给 Q 中各…|
|[1.3](https://www.goldbach.tech/api/v1/tasks/L-vizing-split-graph-independent-target)|V01|设非空有限简单图的顶点能分成一个团和一个独立集，容许一侧为空。证明其中有独立目标集，其最小覆盖大小等于支配全图所需大小，中心…|
|[2.1](https://www.goldbach.tech/api/v1/tasks/L-vizing-packing-pairing-completion)|V02|任取有限简单图的目标集 S。令 g 是覆盖 S 的最少中心数，中心可在全图选。令 p 是 S 内最多能选多少点，使各点在全图…|
|[1.2](https://www.goldbach.tech/api/v1/tasks/L-vizing-cluster-rectangle-projection-bound)|V01|有限简单图 G 中的 U 是一族非空团的不交并，团间无边。H 中给目标 T 及它按最小覆盖中心分成的闭邻域块。设 D 支配积…|
|[2.2](https://www.goldbach.tech/api/v1/tasks/L-vizing-packing-column-neighborhood-counts)|V02|设 D 支配两个有限简单图 G、H 的整个笛卡尔积。取 G 的任意闭邻域打包 P。令 a 数 D 中第一坐标在 P 的点，b…|
|[2.3](https://www.goldbach.tech/api/v1/tasks/L-vizing-packing-remainder-block-counts)|V02|设 D 支配 G、H 的整个笛卡尔积。取 G 的打包 P，将其闭邻域外的余集按最小覆盖分成 s 块。b、w 数 D 在闭邻域…|
|[6.1](https://www.goldbach.tech/api/v1/tasks/L-vizing-domination-four-against-every-partner)|V12|开放研究目标。支配数为四的因子。给定两张非空有限简单无向图 G、H。一个点集支配全图，指每个顶点属于该集合或与其中某个点相邻…|
|[6.2](https://www.goldbach.tech/api/v1/tasks/L-vizing-cartesian-product-domination-conjecture)|V12|开放研究目标。Vizing 图支配数猜想。对任意有限简单无向图 G、H，设一个点集支配全图是指每个顶点属于该集合或与其中某点…|
|[4.1](https://www.goldbach.tech/api/v1/tasks/L-vizing-simultaneous-omissions-with-protected-heads)|V04|相邻层怎样同时决定省略的标签。有限图每个点有标签集 R、非空可省集 O⊆R 和外援集 A。每条边两端能各省不同的一标并由对方…|
|[8.1](https://www.goldbach.tech/api/v1/tasks/L-vizing-paired-test-demands-as-transversals)|V04|以最小命中集验证固定配对的容量。把有限个带非空测试集的标签分成 s 个单标和 t 对。收到指相交或整盖。单标按是否收到计费，…|
|[8.3](https://www.goldbach.tech/api/v1/tasks/L-vizing-edge-critical-blocks-from-minimal-covers)|V04|用指标边覆盖刻画支配数四的加边极大图。独立集 A 至少三点，团 B 按 A 的二元子集编号，团点只邻接编号外的 A 点。c,…|
|[10.1](https://www.goldbach.tech/api/v1/tasks/L-vizing-prefix-extension-witnesses-for-critical-graphs)|V07|用逐点扩展验证支配数四的加边极大图表。固定 n≥4，从空图开始，对代表的每个加一点扩展，只要通过最大度至多 n−4、支配数加…|
|[10.2](https://www.goldbach.tech/api/v1/tasks/L-vizing-finite-role-checks-for-four-labels)|V07|验证四标角色表的有限判据。输入是已解码的有序行，顶点和标签有类型界，行键保留顺序和重数。检查大小至多三的全部类型各恰一行，包…|
|[4.2](https://www.goldbach.tech/api/v1/tasks/L-vizing-uniform-label-tables-on-cartesian-products)|V04|把单图的统一规则变成全积的标签。给有限图 G、非空有限标签集 Λ、每标一个非空测试集和正整数 M。各行由 G 中子集 X 索…|
|[8.2](https://www.goldbach.tech/api/v1/tasks/L-vizing-relative-costs-for-a-clique-and-twins)|V04|双生点和团的六个精确代价。设 c,d 有相同非空开邻域 A，非空团 K 与 A、c、d 均不交。支配 S=A∪K∪{c,d}…|
|[4.3](https://www.goldbach.tech/api/v1/tasks/L-vizing-one-center-packing-deficit-table)|V04|打包少一个中心时构造容量一的规则。非空有限图 G 的支配数为 g，给定 g−1 个中心，其闭邻域两两不交。每个中心各作一个单…|
|[4.4](https://www.goldbach.tech/api/v1/tasks/L-vizing-ten-vertex-static-limit-and-dynamic-labels)|V04|在十点图上比较静态权重与动态补标。图用题内所列 14 条无向边，编号从零起。遍历全部非空测试集，给非负实权。每行 X 收到与…|
|[9.1](https://www.goldbach.tech/api/v1/tasks/L-vizing-simultaneous-labels-on-shared-edge-blocks)|V04|多个块共用边 pq。每块有指标独立集 A、按二元编号的团 B、开邻域为 A 的双生点。团点邻接编号外的指标，T 是极小覆盖。…|
|[9.2](https://www.goldbach.tech/api/v1/tasks/L-vizing-eight-rows-for-shared-edge-static-bounds)|V04|八个同步行给出多块图的静态权重上界。各块按二元指标构造，极小覆盖各有两片度一叶，且这两叶共享同一中心。块间仅在各块未入覆盖的…|
|[3.1](https://www.goldbach.tech/api/v1/tasks/L-vizing-fractional-clique-cover-capacity)|V03|给定支配数 g 的非空有限简单图 G 和按编号计的 n 个非空团，允许重复。每个顶点恰在 a 个团内，a 为正整数。记 w(…|
|[3.2](https://www.goldbach.tech/api/v1/tasks/L-vizing-even-complete-line-graph-product)|V03|取正整数 m。图 G 的顶点为一个 2m 元集合的所有二元子集，两个不同顶点相交时相邻。证明其支配数是 m，有按编号计的 2…|
