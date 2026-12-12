# 三连光滑、Vizing 与孤独跑者的数学工具

**2026-12-12 · lXiaoSel1**　[三连光滑](smooth/README.md) · [Vizing 支配数](vizing/README.md) · [孤独跑者](runner/README.md) · [工具目录 JSON](catalogue.json)

这是一份数学研究快照。每组工具给出适用范围、可以推到的结论、还缺的条件和有关题号。可先跑一个例子，再沿对应页查看推导。三个母题在本包中均未解决。

|方向|可复用工具|条件归约|可以从这里开始|
|---|---:|---:|---|
|[三连光滑](smooth/README.md)|12|5|[模 12 五段证书](smooth/notes/bound.zh.md)用整数不等式把余类上的单点、二点输入转为三连上界。|
|[Vizing](vizing/README.md)|10|2|[分箱与行定义](vizing/notes/basis.zh.md)说明怎样用 69 个实际参与的约束行验证已有的 70.05% 界。|
|[孤独跑者](runner/README.md)|17|1|[条带转好时长](runner/notes/paper.zh.md)解释模 443 的共同余点怎样保证特定 21 人配置中的一名跑者有严格好时刻。|

### 在本机复算

使用 Python 3.12，在仓库根目录运行。默认程序只用标准库，离线执行。Windows 用户可以将 `python` 改成 `py -3`。

```sh
python run.py
```

按方向执行可用 `python run.py smooth`、`python run.py vizing` 或 `python run.py runner`。程序先检查 [SHA256SUMS](SHA256SUMS) 里的快照文件，再运行选中的检验。改动原件后哈希检查会失败。单独调用检验器时请保留 Python 的断言检查。

|运行项|本次观察|解释范围|
|---|---|---|
|[相位证书](smooth/phase/independent.py)|独立核算 13 份表，473,088 条边。主表含 122,880 条边。|给定 132 项余类极限后，上界小于 6.90171%。计算本身无法给出极限或精确密度。|
|[笛卡尔积](vizing/replay.py)|97 个有理数组合叶，25 个端点排除叶，最小正余量 24462807439/3276800000。|检查有限数值层。图论输入是另一层。7.B 的松弛测试不能充当图反例。|
|[禁区重叠](runner/overlap/replay.py)|三重交精确筛得 138 个三元组，继续扩张为 37 个四元组、5 个五元组，无六元组。|仅对所定义的例外集合分类，前提见 [5.1 推导](runner/notes/proof.zh.md)。|
|[条带与相位](runner/independent.py)|44,212 个方向多重集类，其中 326 类在忽略正负后仍无重复。|对任意初相、指定速度族及选定参照者。其他参照者要重查条件。|

[运行记录](checks.json)保存 16 个检验程序的版本指纹与退出码。部分程序只复核小图、数值例子和边界。全部通过仍不表示对所有参数做了穷举。Lean 文件在这里以题面声明的形式留存，没有重编证明或审计全部公理。

### 试一份新证书

可选的 [相位搜索器](smooth/phase/search.py) 需要 NumPy 和 highspy。以下命令从仓库根目录开始，使用一个新的空目录，保留冻结数据。已用 highspy 1.16.1 测试长度 6 的生成及精确重放。不同求解器版本可能选出不同证书。

```sh
python -m pip install numpy highspy
mkdir example
cd example
python ../smooth/phase/search.py 6 --seconds 8
python ../smooth/phase/replay.py L6-P6-D1_2_3-J1_2_3-phase.json
```

只有最优解有效时才输出候选。请先确认已生成文件。相同文件名不会覆盖。检验器用整数和有理数复算，浮点搜索值不能代替检验。

### 范围、归属与索引

- [目录](catalogue.json)含 39 组可复用工具、8 组条件归约、1 组模型检验、2 组开放目标和 1 组外部输入索引。按数学用途归组，包含社区证明、公开论文输入及本组推导，未主张 39 项均为原创。
- [三连及缩窗的 36 道题](smooth/tasks.json)、[Vizing 的 42 道题](vizing/tasks.json)、[孤独跑者的 63 道题](runner/tasks.json)合计 141 道，其中本轮上架 79 道，其余为此前关联题。每条记录保留原始命题、题面哈希、出处、依赖和解题提示。工具号是按主要用途做的检索标签，不能替代证明依赖。站点链接供查询最新状态。
- [Wu–Peng 公开材料](https://github.com/zxcipo753/vizing-domination-above-seven-tenths/tree/32524ac582efe7eb0e283eda6c6941b9abae6295)提供原有下界和分箱数据。[boxes.json](vizing/boxes.json)保留重放需要的切分与所用整数权，记录原始表和替换表的哈希。原作者的下界与本组的压缩、核验分开归属。
- [模 443 数据来源](runner/transfer443/sources.json)逐表给出六个社区行表的固定链接和 Git 对象 ID。仅提取数值输入。第三族第 (3,9) 格的一次改权由程序在内存执行，原始表留存。
- 38 份工作稿按工具选取，修正了本地链接、数学排版和 Vizing 1.3 的补集界。[工作稿指纹](notes-provenance.json)同时标识原始版本和本包版本。部分旧稿只保留推导节，未收录的内部依赖以文字说明。优先以精确命题、具体参数和固定来源核对引用，不依据文件名推断证据等级。
