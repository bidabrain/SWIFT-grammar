# LRD 项目时间线与现状

最后更新：2026-12-25
代码：`~/opt/SWIFT-LRD-dev`，branch `lrd_dev`（remote `origin/lrd_dev`），模型 `SPIN_JET_EAGLE-XL`。从 2026-12-04 起，LRD 开发都在这里进行；`~/opt/SWIFT-LRD`（branch `LRD`）保持不动，留给标定等其他项目使用
测试目录：`grammar:/gpfs/dbi224/LRD/`

本文件是总索引：每个阶段做了什么、结论是什么、细节在哪个文件。新进展请按时间追加到第 2 节，并更新第 5 节的待办。

> **接着做从这里开始（2026-12-25）**
> 等 `LRD_X10_fin12_z0_slimfix`（job 1826634，R4 + slim 公式修复，ICs→z=0，预计 12-26 开始、~21 h）。目的：低 z 是否仍有 BH 卡在 phase 中（不管 quenching）。讨论结论：(1) f_out=0.5 是 12-04 定的迟滞（f_raw 由 SPH kernel 估计、逐步噪声大，单阈值会来回翻转），没测过 f_out=f_in；f_out 只能在 0.5–1.2 之间。(2) 靠 BH 吃空气体退出不可能（kernel 气体质量由分辨率定 ~30–50×1.8e7 ≈ 5–9e8 M☉；吸积率 ≤ X·3·Ṁ_Edd(M_entry)，1e5/1e6 进入者耗尽时间 ≳7/0.7 Gyr），与 bug 无关；具体卡住多少要看新 run。(3) 旧 R4 z0（有 bug）：647 个 episode 中 62 个 >200 Myr（最长 6.5 Gyr，有的 z=4.2 进入、~1 Gyr）；快照中 f_raw 最小值低于 0.8/1.0/1.2 的只有 4/6/17 个 → 调 f_out 放不出大多数；它们真实 f_Edd 最低 0.1–0.56。(4) 若新 run 仍卡住且 f_raw 一直 > f_in → 加时间退出：现成参数 `lrd_max_episode_duration_Myr`，但必须配**重新进入条件**（否则到时退出后 f_raw 仍 25–110，下一步立刻再进入）：推荐"退出后 f_raw 须先降到 f_out 以下才可再进入"（新状态标记，只在 LRD 开时），备选冷却时间或 `lrd_max_number_of_episodes`。t_max 下限约 200–300 Myr（LRD 质量的 BH phase 累计 80–100 Myr，单段可 >100 Myr），按新 run 中 z≥4 亮 BH 的 episode 时长定。备选规则：截断后真实 f_Edd < f_out 退出（同样需重新进入条件）。**跑完后的步骤**：`scripts/20_long_episodes.py`（待写）逐 episode 统计时长、f_raw 最小/中位、真实 f_Edd 最小、退出原因；比较 f_out 0.8/1.0/1.2、真实 f_Edd<0.5、t_max 200/300 Myr 各能放出多少长 episode、截掉多少 z≥4 亮 LRD；选定后改代码，先跑到 z=4 检查，再到 z=0。

> **接着做从这里开始（2026-12-24，深夜）**
> 上游 SWIFT master 在 2026-12-18 已修 slim-disc 公式（88bd3f8e19 "Fix equations in spin-jet model"，robjmcgibbon；bug 由 03b564b0e 2024-04 引入；同 commit 还修了并合 spin 向量、warp 半径/角动量、thick 判据 edd_crit_thick，并改了 thick/slim 的热反馈只用 wind——这些尚未移植，待用户定）。Husko+2022（stac2278）没有 slim disc；Husko+2025（2410.09450）和 2509.05179 附录 D 的公式分母是 1.6/f_Edd、A 指数 −0.5639，与 Madau+14 一致，错误只在代码里。本地已全局修（commit 89de9021a：1/mdot + A 指数 −0.5639），binary md5 15326909（build job 1826227）。A 指数的上游 issue 用户决定不提交（草稿留在 `upstream_issue_slim_disc_A_exponent.md`）；gh 2.108.0 装在 ~/.local/bin，已登录 bidabrain。对旧测试的影响（R4 z≥4 事后估计）：phase 中 f_Edd 中位 1.55，ε_rad 中位 0.060→0.062，生长率中位不变（p90 ×1.27），亮的 BH 光度中位 ×0.66、L>1e44 计数 120→~153；不开 LRD 的 run（T1 f_raw<1）不受影响。修好后卡住的 BH 会继续长，但不会退出：kernel 内 ~5e8 M☉ 冷气体（SFR=0），BH 只吃 0.03–0.05 M☉/yr（X 限制），耗尽时间 >1e10 yr，f_raw ∝ M 更高 → 只能 ~3 Gyr 后撞 1e8。用户决定：先用新 binary 重跑 R4 到 z=0，只看低 z 是否还有 phase 中的 BH（不管 quenching）。R5 已取消（scancel 1820968）。已提交 `/gpfs/dbi224/LRD/LRD_X10_fin12_z0_slimfix`（= R4 z0 + 新 binary，job 1826634）；`scripts/19_z0.py` 已改为比较 R4 z0 与 slimfix。

> **更正（2026-12-24 晚）**：停滞的真正原因是上游 `eps_slim_disc`（`black_holes_spin.h`，Husko 原版 f956bfa6d 就有）写错：Madau+14 Eq. 3 为 L/L_E = A[0.985/(ṁ⁻¹+B) + 0.015/(ṁ⁻¹+C)]（ṁ = Ṁ/(16L_E/c²)，拟合范围 0.001<ṁ<500），代码里分母用的是 ṁ 而不是 ṁ⁻¹；A 的指数论文 −0.5639，代码 −0.5693。按论文，a=0.96 时 f_Edd=0.1/0.56/1/3/10 的 ε = 0.26/0.21/0.18/0.11/0.05（低 ṁ 趋于 NT，平滑下降）；代码给 7.0/0.92/0.46/0.11/0.02（低 ṁ ∝1/ṁ 发散，高 ṁ 过小）。所以"用 slim 模式"本身没错，ṁ<1 也在拟合范围内；用正确公式不会停滞。代码只在 f≈2–3 附近碰巧对。影响：phase 中 slim 的 BH（f 1–3）ε 偏差 ±2×，快照 L 估计相应偏差；不开 LRD 的 run 中 slim 很少（f_raw 很少 >1），但这是上游 bug，修它会改变所有 slim 情况，需用户决定是否只在 LRD 开时修，及是否告知 Husko。修好后这些 BH 会继续长，但 f_raw 仍高（无反馈 → 核区气体冷而密：卡住的 BH n_H 0.2–0.5、c_s 7 km/s，其他 BH n_H~3e-4、c_s 31 km/s），仍不退出 → 退出条件问题依旧。

> **接着做从这里开始（2026-12-24）**
> R4 z=0 在 z<2 仍有 3–9 个 BH 在 phase 中的原因已查明：是同一批 BH 卡在 phase 里几 Gyr（episode 3–6 Gyr），质量不长（例 ID 20543871 从 z=1.24 到 0.5 一直约 6.0e6），记录的 Ṁ = X·Ṁ_entry，f_Edd 固定在 0.556，|spin| 0.96，f_raw 5–190 所以永不退出。**代码问题**：`black_holes.h` ~1145–1149，phase 内选吸积模式用的是 boost 后未截断的 f_raw（>1 → slim disc），但 phase 的 cap/X 把实际 f_Edd 压到 <1；slim disc 的 Madau+14 效率 `eps_slim_disc` 在 ṁ<1 时 ∝1/ṁ 发散（a=0.96：f=0.56 时 ε_rad=0.92，加上 jet 0.048 → Σε≈1，delta_m_real≈0；f 更低时 Σε>1，质量下降），所以 BH 停在 Σε=1 的不动点上，不再长；gas 致密、无反馈 → f_raw 一直高 → 不退出。佐证：TotalRadiatedEnergies/c² 的增量 ≈ Ṁ·Δt（ε_rad≈1），TotalAccretedMasses 不变。快照里的模式/效率是步末按实际 f 重新选的（thin，ε 0.20），所以看不出来。只在 LRD 开时发生（phase 外全局 cap 100，raw 与实际只在 f>100 时不同）。z≥4 影响小：in-phase 450 个中 41 个（9%）处于"slim 且 f<1"，没有一个停滞，亮的 128 个都不受影响；z≤2 在 phase 中的几乎全是停滞的。修法（待用户定）：phase 内（含退出步）选模式前令 eddington_fraction = 截断后的 accr_rate/Ṁ_Edd；但修好后这些 BH 会按 X·Ṁ_entry 慢慢长、f_raw 仍高，可能一直待到 1e8 安全上限，所以可能还需要一个退出条件（如截断后 f_Edd < f_out 退出）。R5 用的是同一个 binary，也有此问题（但它的主要问题 α=20 的 quench 不受影响）。用户之前记得"z<4 LRD 很少"：之前没有开 LRD 的 run 跑过 z=4，那是 T4 中 f_raw>1 在 z<4 很少（0.12%）；R4 z<4 的新进入也确实少，尾巴来自不退出。

> **接着做从这里开始（2026-12-23）**
> R4 到 z=0（`LRD_X10_fin12_z0`，job 1797587，21.3 h）跑完（计划书 `#z0`，图 17 `figures/19_z0.png`，`scripts/19_z0.py`）。z≥4 重现 R4（N(LRD 质量) 2/6/12，亮 3.2/7.6/8.9，进入 659）。**z=0 不行：和 T4 一样过度 quench**：M*/T1 z=2/1/0 = 0.43/0.28/0.21（T4 0.46/0.30/0.23）；>1e10 星系 23（T1 129）；1e10–1e11 quenched 0.59（T1 0.12）；SFRD 与 T4 重合 → 原因是全局 α=30，phase 本身几乎不加 quench。ρ_BH 1.8× T1；584 个 BH 有过 phase（中位 2.9e6，26% 质量在 phase 中长）；M_BH–M* 在 RV15 早型关系上（T4 也是，主要是 boost）。phase 在 z≈3 后变少但不结束：z=4/3.2/2.6/2 有 29/20/15/4 个，z<2 仍 3–9 个（全部 L>1e44，M~5–8e6），z<1 时盒子里所有 L>1e44 的 BH 都在 phase 中（无反馈）——低 z 尾巴太多。按用户事先决定已提交备选 R5 `LRD_a20_X10_z0`（= R4 + α 20 + f_in 1.0，ICs→z=0，job 1820968）；α=20 仍是全局 boost，可能只减轻。待 R5 跑完后一起报告；可能的根本办法（待用户定）：boost 只用在 LRD 判据和 phase 内（phase 外 α=1），或只在高 z 起作用。

> **接着做从这里开始（2026-12-21）**
> 讨论：R4 的退出几乎全是 f_raw<0.5（R1/R4b/R4 到 z=4 各只有 1 个 BH 撞 1e8 安全上限；退出后下一快照 f_raw 中位 1.6e-4，95% <0.05，即核区气体被吃掉或扰动走，突然下降）；phase 总时长每个 BH 中位 23 Myr（p90 81），长到 >10^6.75 的累计 83 Myr、平均 2.9 段。phase 内 cap 3 的来历：12-08 测试 3/10/30，观测 Eddington 比 0.1–20 都允许，按大 BH 出现时间选 3（cap10/30 在 z≈11–12 就有 1e8）；有 X 后 cap 3 管长到 ~6–8×M_entry 之前，之后 X 管，cap 值未在有 X 时重新检验。**Future work（用户决定 2026-12-21）**：phase 内吸积换成 Hopkins & Quataert 2011 torque 吸积（Ṁ ∝ M^{1/6}，f_Edd ∝ M^{-5/6}，取代 X 的唯象上限；进入/退出仍用 Bondi f_raw；难点：R0 内 f_d/f_gas 在本分辨率下算不准，phase 中 58% 无星粒子；先可事后检验 Ṁ_torque 与 X·Ṁ_entry 是否相近）。现在：R4 跑到 z=0。SWIFT 的 restart 不能延长 a_end（time_base 由 a_begin/a_end 定，存在 restart 的 cosmology 结构里），所以从 IC 重跑：`/gpfs/dbi224/LRD/LRD_X10_fin12_z0`（= R4，a_end 1.0，4 节点 48 h，job 1797587；`mpirun_restart.sbatch` 备续跑；275 个快照，z=0 是 snap_0274）。分析脚本 `scripts/19_z0.py`（每个 FOF 一个中心星系，最低势能星粒子为中心，30 pkpc 孔径；SFRD 对 MD14、GSMF 对 Baldry+12、M_BH–M* 对 RV15、quenched 比例；`measure` 在计算节点）。T1/T4 已测：M*(z=0)/T1 T4 0.23；>1e10 的星系 129 vs 27；1e10–1e11 quenched 比例 0.12 vs 0.88；T4 的 M_BH–M* 在 RV15 早型关系上（T1 在 AGN 关系上）。R4 若和 T4 一样过度 quench → 用户已定的备选 α=20 + f_in 1.0 + X=10（注意 α 也是全局，可能同样问题）。

> **接着做从这里开始（2026-12-20）**
> R4 `LRD_X10_fin12`（X=10）和 R4b `LRD_X5_fin12`（X=5）跑到 z=4（计划书 `#xscan`，图 14–16，`scripts/17_X_scan.py`、`scripts/18_hosts.py`）。phase 中 L>1e44 的 BH 每快照（z 6–8 / 5–6 / 4–5）：R4 3.2/5.8/9.0，R4b 2.7/5.4/8.8，R1 2.0/2.6/6.0，R0 3.2/5.8/8.9（观测 3.3–14）；10^6.75–7.75 的 BH z=5.9/4.9/4.0：R4 2/5/12，R4b 0/3/5（R0 159）；进入 ~640，M*(z=4) 0.85 T1，都和 X 无关。亮的 BH 进入时只有 ~1.3e5（≥98% <3e5），进入时 Ṁ≈1.7–2.4 Ṁ_Edd，在 phase 中长 ×7.6/×9.8/×15.5（X=3/5/10）后才变亮，亮时中位质量 1.1/1.2/2.0e6。**更正**：之前说"只有进入时 ≳1e6 的才能亮"是错的。phase 内起作用的限制：约一半 BH 按 boost 后 Bondi 吸积（暗的那些），亮的 87–92% 由 X 限制。phase 时长不变（中位 22–23 Myr）。仍有问题：z 6–8 的亮 BH 在观测带下边缘、往 z=4 一直增加；z=4.9 没有 >10^6.75 的活跃 BH（Taylor 在 10^7.25 预期 ~5）；α=30 到 z=0 可能过度 quench。宿主（FOFGroupIDs + 10 pkpc 孔径）：phase 中 58% 没有星粒子、只有 3–4% ≥10 个，TNG50 的尺寸判据做不了；M_BH/M* 中位 ≳1.7e-2，亮的 ≳0.1（下限），对照 6.5e-4；同气体质量下 1 pkpc 内气体占 32–41%（对照 3%），气体 r_1/2 1.4–2.2 vs 4.4–5.2 pkpc（部分是进入条件本身造成的）。PGalF 对 ≤32 星粒子的 FoF 整体当一个星系，暂不需要。**建议 R4 作为工作 fiducial**；待用户决定：R4 从 z=4 restart 跑到 z=0（看 GSMF 和过度 quench）；若不行，α=20 + f_in 1.0 + X=10。

> **接着做从这里开始（2026-12-17，深夜）**
> 路线讨论定论：(a) 种子 1e6 **放弃**（与"light seed + LRD 代替 heavy seed"的项目动机冲突，至多以后作对照）；(b) 最低进入质量 1e6 **否决**（不开 LRD 时 z≥5.9 没有 >1e6 的 BH，T4 到 z=5.5 才有 1 个，LRD 会出现太晚）。进入的 BH 轻（中位 ~2.4e5，α=10/20/30 都一样）是 light seed 方案的前提，不是问题；α 和 f_in 只决定进入多少、不决定进入的是谁（X3 进入 1088、L>1e44 每快照 3.0；R1 进入 645、3.8），所以不再调 α 来解决亮度。问题在 phase 内的增长规则：只有 cap3 时按 3 Eddington 指数增长、冲到上限；X3 时线性增长、亮度封顶 3 L_entry（2e5 进入者 ≲7e43），中位 phase 时长 16–26 Myr 内长不大。Bondi ∝ M² 是 phase 外轻种子长不大、进入偏向重 BH 的原因，但 phase 内速率由 Eddington cap 和 X 决定。局部气体判据（gas available 用软化半径时尺度太大；nH 在 256³ 下实际是质量的函数）不能代替 f_raw，进入/退出保留 f_raw。已提交 **R4** `LRD_X10_fin12`（job 1768834，= R1 + X=10）和 **R4b** `LRD_X5_fin12`（job 1768835，= R1 + X=5），binary 2f60c43e。粗估（ε_r≈0.1）2e5 进入、待 100 Myr：X=10 → ~4e6、L ≲2.5e44；X=5 → ~2e6、L ≲1.2e44。跑完先诊断：phase 内是哪项限制在起作用、退出原因、时长分布、再进入比例。若仍太暗 → `lrd_min_episode_duration` 30–50 Myr 或降低 f_out；若太重太多 → `lrd_max_episode_duration` ~100 Myr 或 `lrd_max_number_of_episodes`；都不行 → 改按光度比数密度（观测质量可能高估），再考虑提高分辨率。

> **接着做从这里开始（2026-12-17，晚）**
> 亮度分析（计划书 `#lum`）：phase 中 BH 质量中位数 2–3e5、L_bol ~3e43；L>1e44 时平均每个快照 R0 6.3、X3 3.0、R1 3.8、R2b 1.4、R3 0.26（观测 3.3–14）。原因：X 限制把亮度封顶在进入时的 ~X 倍；只有进入时 ≳1e6 的 BH 才能亮过 1e44。更正：Taylor+2024 是宽线（活跃）AGN 的 BHMF，之前拿全部 BH 比、说"低质量段过多"不是同类比较。路线（待定）：(a) 种子 1e6（全局，α 需降到 ~3，要重新标定）；(b) LRD 最低进入质量 1e6（只影响 LRD）；(c) X=10。先做分析（亮度 cut 脚本、亮 BH 的进入质量、活跃 BH 的 BHMF），再并行测 (a)(b)。所有 run 的缩写和设置见计划书附录 `#simindex`。Dominik 邀请 2027-01-25/26 Sapienza LRD workshop 线上报告（≤15 min，work in progress），笔记和回信稿：`/gpfs/dbi224/group_meeting/LRD/2027-01-25_sapienza_workshop/workshop_plan.md`。

> **接着做从这里开始（2026-12-17）**
> R3 `LRD_A300_a10_X3`（job 1744919，R2b 但 α=10）跑完（计划书 `#alpha10`，图 13 粉线）。进入 247（α=30 的 23%）；phase 中数密度中位 0.4× 观测带上限（在带内），z<4.8 后下降；LRD 质量段 0/2/4（预期 3–14，下边缘，Poisson 内），4 个全在质量上限 3.5–4e7；10^5.75–6.75 在 z=4.9 为 20（预期 ~12，R2b 60）；M* 0.92 T1（所有 LRD run 中最高）。**新问题**：phase 里的 BH 几乎都 <1e6（R3 任何时刻最多 1 个 >1e6），观测 LRD 的 M_BH ~1e6.5–1e8、L_bol 1e44–46，而 1e5 BH 只有 ~1e43；比数密度前要加 L_bol/质量 cut，加了以后 R3 几乎没有可观测的 LRD。其他待办：box 太小（LRD 质量段只预期 ~5 个）；选定配置跑到 z=0 看 GSMF；α 是全局参数，要纳入 z=0 标定。

> **接着做从这里开始（2026-12-14）**
> 四组（均不释放、新 binary）都跑到 z=4（计划书 `#alphaX`，图 13 `figures/16_alpha_X.png`，脚本 `scripts/16_alpha_X.py`）。10^6.75–7.75 的 BH 数 z=5.9/4.9/4.0：R0（A300，α=30）32/77/159，撞上限 99；R2（α=20）8/27/63，撞上限 38；**R2b（α=20 + X=3）1/4/5，撞上限 4**；R1（X3 + f_in 1.2）1/3/6。进入数：R0 1084，R2 682，R2b 685，R1 645。phase 中数密度：R2/R2b 1.5×、R1 1.6× 观测带上限。M*(z=4)：R0 0.82，R2/R2b 0.89，R1 0.85。长到 LRD 质量的 BH phase 中位 89–97 Myr（符合 Dominik 的 ~100 Myr）。**更正**：之前用 T4 快照估计 α≤15 几乎没有 BH 进入、α=20 只剩 ~4%，实际 α=20 保留 63%（快照漏掉了 f_raw 的短暂峰值，且 α 低时进入前反馈也弱、气体更密），所以 α=10 可能仍可行。结论：X 在所有组合里都管住增长；α=20 单独不够；降 α 还提高 M*。最好的是 R2b。仍有的问题：phase 中数密度 1.5× 且 z<5 不下降；10^5.75–6.75 的 BH 过多（60–106 vs ~12）。建议下一步：α=10 + X=3（按 Dominik 建议），然后最好的配置跑到 z=0 看 GSMF。已提交 `LRD_A300_a10_X3`（job 1744919，= R2b 但 α=10）。

> **接着做从这里开始（2026-12-11，晚）**
> Dominik 回信（12-11）：cap3 + 质量上限可能是对的（phase ~100 Myr 与 LRD 寿命一致），建议 boost α 从 30 降到 5–10 以减少进入；confinement 对 gas-rich cocoon 图像合理（文章要写清假设、只讨论 cocoon 图像）；存能量只在 phase ~1 Myr 时可能，10–100 Myr 应已辐射掉。核对：T4 中 α=30 时 f_raw 最大 1.89，进入条件 α·Ṁ_B/Ṁ_Edd > f_in，所以 α≤15 几乎没有 BH 进入，改测 α=20（≈ f_in 1.5）。phase 时长：全部进入的中位 19–26 Myr（>100 Myr 只占 2–8%），长到 10^6.75 以上的中位 85–100 Myr，全部 >10 Myr → **fiducial 改为 f_rel=0（不释放）**。已提交（新 binary 2f60c43e，均不释放）：`LRD_X3_fin12`（job 1697718，X3 + f_in 1.2，主候选）、`LRD_A300_a20`（1697719，A300 rel0 + α=20，Dominik 方案）、`LRD_A300_rel0_fix`（1697720，A300 rel0 用修复后 binary，作 a20 对照）、`LRD_A300_a20_X3`（1697723，= a20 + X=3，与 a20 只差 X）。跑完用 `scripts/15_X3_fin12.py` 的方式比较，并加 phase 时长一列。

> **接着做从这里开始（2026-12-11）**
> X3 和 fin12 都跑到 z=4（计划书 `#xfin`，图 12 `figures/15_X3_fin12.png`，脚本 `scripts/15_X3_fin12.py`，已加进 run_all.sh）。**X3（Dominik 方案 2）管住了增长**：10^6.75–7.75 的 BH 在 z=5.9/4.9/4.0 为 1/3/6（cap3 是 20/45/86，观测预期 3–14），≥10^7.75 为 0/0/3，撞 1e8 上限的只有 2 个（cap3 64 个）；但进入数不变（1088），phase 中数密度仍是观测带上限的 3.3 倍；M*(z=4) 0.86 T1。**fin12 管住了进入**：进入 568（A300 rel1 940），phase 中数密度中位数 3.4e-4（≈ 观测带上限的 1.1 倍）；但增长没管住，LRD 质量段 20/37/66 个，37 个撞 3e7 上限；最大质量 3.5e7（A300 rel1 的 9.7e7 来自退出步 bug，修复生效）；M* 0.64 T1（release 的代价）。结论：X 控增长，f_in 控进入，两者互补。下一步建议：X3 + f_in 1.2（或 1.3），先不释放，再看 release。注意 1e6 附近的 BH 数（X3 在 z=4.9 有 142 个 10^5.75–6.75）比 Taylor 多约 10 倍，所有 LRD run 都有这个问题。

> **接着做从这里开始（2026-12-10，晚）**
> Dominik 回信（12-10）建议：(1) 真正移走吸积掉的气体；(2) phase 内吸积率 ≤ X × 进入时的吸积率。(1) 已有 nibbling（M_sub > M_dyn 后才扣气，种子 M_dyn≈1.4e7；每个邻居最多扣到 8.8e6），kernel ≈ 整个中心星系 3e8，加上 E1 已失败，判断无效。(2) 已实现：新参数 `lrd_max_accretion_rate_over_entry`（commit `84874b983`，默认 0 关；记录进入那一步经 phase cap 后的吸积率，新输出 `LRDEntryAccretionRates`；只在 LRD 开时起作用），编译 job 1691451，binary md5 2f60c43e…。已提交（均用新 binary，含退出步修复）：`/gpfs/dbi224/LRD/LRD_X3`（job 1691454，= LRD_cap3 + X=3，对照 cap3）和 `LRD_fin12`（job 1691455，= LRD_A300_rel1 + f_in=1.2，对照 A300 rel1；注意差异中也有 bug 修复的成分）。给 Dominik 的说明 PDF 与邮件稿：`/gpfs/dbi224/group_meeting/LRD/2026-12-10_dominik/`（图脚本 `2026-12-04_science_plan/scripts/14_dominik_figs.py`）。下一步：跑完后按 Fig. 10/11 的方式比较（10^6.75–7.75 的 BH 数对 3–14、撞上限个数、phase 中数密度、M*）。

> **接着做从这里开始（2026-12-10）**
> 方案 A 三组跑完（计划书 `#optionA`，图 11，`scripts/13_optionA.py`）。发现退出步的数值 bug：phase 里按"每步长 ≤10%"选的 dt 沿用到退出那一步，但那一步已经没有 phase cap、按全局 cap 100 吸积，撞质量上限的 BH 在一步里长 ×1.3（cap30）到 ×2.4（cap3），并一次性注入大量反馈。已修（commit `1c05c55ee`：退出那一步仍用 phase 的 cap），编译 job 1688695。cap 测试和 A 组里 10^7.5 以上的质量和撞上限 BH 退出后的行为都受影响。能读出的结论：撞上限的 BH 太多（进入的 5–10%，A300 有 72–102 个），修好后 LRD 质量段约 100 个（预期 3–14）；释放让进入少 14%、大 BH 少约 1/3、M*(z=4) 从 0.83 降到 0.63 T1；A300 和 A600 在质量段几乎一样。**待用户决定**：用新 binary 重跑 A300 release，另外减少失控 BH（phase cap 2，或 f_in 1.2–1.3），并查 release 的 GSMF 代价。

> **接着做从这里开始（2026-12-09，晚）**
> 决定采用方案 A（计划书 `#captests` 的 "Discussion and decision"）：cap 3 + 质量上限 M_LRD,max（不可再进入），关掉时间上限，α=30、f_in=1 不变。已提交：`/gpfs/dbi224/LRD/LRD_A300_rel1`（job 1686372，3e7，释放 f_rel=1）、`LRD_A300_rel0`（1686373，3e7，不释放）、`LRD_A600_rel1`（1686374，6e7，释放）。跑完后用 `scripts/12_obs_all_tests.py` 同样的方式和观测比（10^6.75–7.75 的 BH 数对 3–14，BHMF 对 Taylor+2024，phase 中数密度对观测带），释放组再看 M*/SFRD。讨论要点：进入数量基本对，问题是增长；α 对进入是陡开关（T4 中 f_raw ≤ 1.9），不适合调；E0 缩短时间方向相反；cap 按观测 1–20 都可以，按出现时间选 3。

> **接着做从这里开始（2026-12-09）**
> cap 测试结果（计划书 `#captests`，图 8、9，`scripts/10_cap_tests.py`）：phase 内 cap 只减慢增长、不能带来退出。cap3/10/30 到 z=4 分别有 64/216/172 个 BH 撞上 1e8 安全上限（cap30 第一个在 z=12.4）；其余 77–94% 的 BH 靠 f_raw<f_out 自然退出，中位时长 14–19 Myr。退出后 1e8 的 BH 反馈清空 kernel、几乎不再长，所以最终质量由退出点决定。cap3 在 10^6.75–7.75 有 86 个 BH（预期 3–14），phase 中数密度 ~1e-3（高于观测带 3–10×）。cap10 在 z=8.4 段错误一次（`runner_do_stars_sort`，和 LRD_base_free 以前的崩溃同一处，与 LRD 无关），从 restart 续跑（job 1680475）到 z=4，没有再出错。**待用户决定 E2 最终形式**：A（推荐）cap3 + M_LRD,max（按观测 LRD 质量标定，3e7 或 6e7）+ f_rel=1；B 按 e-folding 数限制时长；C 为 A 加更严格的 f_in。

> **接着做从这里开始（2026-12-08，晚）**
> 退出机制讨论的结论（计划书 `#exitdesign`）：phase 里不能有反馈；E2 的 ε_b·M c² 是翻倍上限，不采用；温度、f_res 储气库、绝对 Ṁ_crit、部分耦合 f_c 都已否决。现在测试 phase 内 Eddington cap（新参数 `lrd_max_eddington_fraction`，commit `1a4a2900a`）：`/gpfs/dbi224/LRD/LRD_cap{3,10,30}`，jobs 1678854/1678855/1678856，T3 设置，f_in 1，f_out 0.5，只留安全质量上限 1e8。看：自然退出 vs 撞上限的比例、episode 时长、退出质量、10^6.75–7.75 的 BH 数、phase 中数密度。结果出来后再定 E2 的最终形式（f_rel 0/1 加在选定出口上）。

> **接着做从这里开始（2026-12-08）**
> 检查 run 结果（计划书新增 "Check results" 一节，图 `figures/08_exit_checks.png`、`09_e1_runaway.png`，脚本 `scripts/08_exit_checks.py`）：E0（1666938）和 E2（1666940）都跑到 z=4，无 NaN，进入/退出正常；E0 最重 BH 9.0e6、>1e6 的 125 个（T4 只有 20 个），episode 卡在 10 Myr；E2 最重 4.7e6、>1e6 的 22 个，几乎等于 T4（ε_b=0.15 只是"每段翻倍"上限）。E1（1666939）在 z=10.17 崩溃：kernel（0.51 pkpc，3.2e8 M☉，约占所在 FOF 晕气体的 10%，即整个中心星系的气体），gas limit ≫ Eddington，BH 长到 4–8e8 才退出；崩溃点 `black_holes.h:1387` 动力学质量变负（推测：高 spin 时 ε 之和 ≈2，再乘上 4e8 BH 的超 Eddington Ṁ，未验证）。决定：放弃 E1 单独使用；接下来讨论模型修改（E_bind 物理化、c_s³/G 供气上限等）。Dominik 推荐的文献是 Latif, Schleicher et al. 2013（MNRAS 436, 2989，直接坍缩种子；sink + 不含反馈，无终止机制），不能直接用在本分辨率。

> **接着做从这里开始（2026-12-04，晚）**
> 0. 退出机制已实现（commit `54b2ff968`，只在 `use_lrd_confinement: 1` 时起作用；设计见 `LRD_confined_feedback.md` §8）。检查 run `/gpfs/dbi224/LRD/LRD_E1_check`（T3 设置 + E1，f_out=0.5，跑到 z=4，4 节点）已提交为 job 1612966（2026-12-04 启动即失败：run 目录缺 yieldtables/、photometry/ 和冷却表；补齐后 2026-12-07 重新提交为 E0 1666938、E1 1666939、E2 1666940）；对照 `/gpfs/dbi224/LRD/LRD_E0_check`（T3 + E0：质量上限 10×M_seed、每段最长 10 Myr，E1 关，其余相同）为 job 1612973。两个都要检查：先看 BH 是否进入并退出 LRD、有无 NaN、时间步是否被卡住、退出时的 M_BH（预期 1e7–1e8）。新 bpart 结构读不了旧 restart。E2 已实现（commit `7f715602c`：被困能量记成一笔总预算，退出时按退出时刻模型自身的效率分给 thermal / jet；E_bind 暂用 ε_b·M_sub c²），检查 run `/gpfs/dbi224/LRD/LRD_E2_check`（ε_b=0.15，f_rel=1）为 job 1613160；计划书已更新（Implementation status 一节）；B1 暂不做（会影响不开 LRD 的 run）。
>
> **接着做从这里开始（2026-12-04，早）**
> 1. 对照组 `LRD_boost_noLRD`（T4，job 1333446）已于 2026-11-26 正常跑到 z=0。**结论：失控只来自 gate 关掉反馈；只开 boost 时吸积自我调节，但会过度 quench。** 详见 §3 第 6–8 条，以及组会报告 `/gpfs/dbi224/group_meeting/LRD/2026-12-04/report.html`。
> 2. 下一步：实现退出机制（§5 第 1 条），然后用 4 个节点重跑 `LRD_base_boost`。
> 3. 同时要处理过度 quench（§5 第 3 条）：boost 只在高红移或只在 LRD 阶段起作用，或者降低 α，然后和 base 比较 z=0 的 GSMF。
> 4. 科学计划和路线图：`/gpfs/dbi224/group_meeting/LRD/2026-12-04_science_plan/report.html`；文献调研：`tools/LRD/reports/`。
> 5. 带数据重新画所有图：`/gpfs/dbi224/group_meeting/LRD/2026-12-04/scripts/run_all.sh`。

---

## 1. 目标（一句话）

在 SPIN_JET 黑洞模型里加入 LRD（Little Red Dot）阶段：吸积率超过临界值时，AGN 反馈被气体包层困住（不耦合到星系尺度气体），检验它能否让 BH 在高红移快速成长，并改变 AGN 能量何时进入 CGM。物理背景和合作者讨论见 `LRD_confined_feedback.md` §1、§7。

---

## 2. 时间线

| 日期 | 事件 | 结论 / 产出 | 细节 |
|---|---|---|---|
| 2026-08-27 | Dominik Schleicher 第一封回信 | 思路可行；boost 是最不确定、最 ad hoc 的部分；建议用**单一临界吸积率**（例如 100× Eddington）作为 LRD 判据，柱密度判据可在后处理里检验 | 邮件 |
| 2026-08-28 | Dominik 第二封回信 | 建议先跑标准 EAGLE 测试做标定；类比 2013 年超大质量恒星冷包层的模拟（ADS: 2013MNRAS.436.2989L）；**强吸积阶段的时长应由气体耗尽（BH 吸积 + 恒星形成）决定** | 邮件 |
| 2026-09-07 | 实现 LRD gate（commit `69c7d370e`） | 判据：未截断的 f_Edd,raw > `lrd_confinement_eddington_fraction`，每步重新判定；LRD 期间不往 energy/jet reservoir 里存能量；新增输出 `UnsuppressedEddingtonFractions`、`LRDConfinedFlags`、`LRDConfinedMasses` | `LRD_confined_feedback.md` |
| 2026-09-07 起 | 启动 `LRD_base`、`LRD_base_free`（都不开 boost、不开 gate） | 两组都跑到 z=0 | `/gpfs/dbi224/LRD/LRD_runs_settings.txt` |
| 2026-09-08 – 09-11 | 修复多处数据竞争（hydro.sort、stars.sort、limiter） | patch 文件放在 `tools/LRD/` | commits `3bb0aad82`、`2bc32d468`、`5091f387b` |
| 2026-09-14 | 分析 baseline | **没有 boost 时，f_Edd,raw 在任何红移都 < 1**（峰值 0.86，z=6.8）：gate 永远不会触发，Eddington 上限也从不起作用 | `baseline_accretion_findings.md` |
| 2026-09-15 | `LRD_base_boost` 第一次运行（job 637054，当时参数 α=1、β=2、上限 1） | sacct 显示 COMPLETED；输出后来被 11 月的运行覆盖 | 旧 `run_param_diff.txt`（已过时） |
| 2026-09-16 | 比较 EAGLE-XL 和 FLAMINGO 编译目标 | 选 `SPIN_JET_EAGLE-XL` | `eagle_vs_flamingo.md` |
| 2026-09-29 – 10-21 | （支线）thermal+kinetic 双通道 SN 反馈、COLIBRE ΔT 选项 | 与 LRD 无直接关系 | commits `71a7b554f` … `78462b39f` |
| Dominik 第三封回信（日期未记录） | EAGLE 是按亚 Eddington、反馈调节标定的；可以加大 boost，**最好依赖密度**；要能真正到 ~10× Eddington；高柱密度和吸积率相关性很好，可以简化成一个参数；**主要任务是重新标定吸积率** | 邮件 |
| 2026-11-10 | 修正后处理脚本的单位 bug（commit `747c20259`），新增 `predict_boosted_eddington.py`、`ignition_fraction.py` | `figs_design/`：依赖密度的 boost（β=2–3.5，n_H*=0.1）几乎不改变分布。`figs_boost_forecast/` 是单位修正**之前**生成的，**不可信** | `figs_design/`、脚本 |
| 2026-11-10 | 决定点火器：均匀 boost α=30（β=0）、gate 阈值 1.0、上限 100 | 依据：均匀 ×30 让约 0.2–2% 的 BH 在某一时刻越过阈值 1，和 LRD 的 duty cycle 同一量级 | 本文件 §3 |
| 2026-11-12 – 11-19 | `LRD_base_boost` 用新参数从 IC 重跑（jobs 1284492、1295163、1302584、1318937、1323607、1325598） | 前三个启动失败或被取消（prterun 找不到可执行文件）；后三个**都在 a≈0.0719（z≈12.9）、约 8.8 h 时崩溃**："tried to evolve spin with zero subgrid mass"，每次都是同一个 BH（id 31264365） | `crash_nan_subgrid_mass.md` §1–4 |
| 2026-11-20 | 加入 NaN/inf 诊断（commit `ddfb3a48f`），从 restart 续跑（job 1328342） | **根因：LRD gate 只进不出。** 关掉反馈后 BH 以 100× Eddington 指数增长，18 Myr 长到 1.8e29 Msun，`M_sub²` 在 float32 下溢出成 inf，再变成 NaN | `crash_nan_subgrid_mass.md` §7 |
| 2026-11-20 | 新脚本 `plot_accretion_history.py`，生成三组对比图；写设置记录 | `accretion_vs_z.png/.txt`、`LRD_runs_settings.txt` | commit `a75af51fc` |
| 2026-11-20 | 新脚本 `plot_boost_beta_ineffective.py` | `boost_beta_ineffective.png`（caption 在图里，另存为 `_caption.txt`）：**依赖密度的 boost 在这个分辨率下不起作用**，可以拿给 Dominik 解释为什么改用均匀 α | 本文件 §3 |
| 2026-11-23 | 建对照组 `LRD_boost_noLRD`，提交 job 1333446 | 和 `LRD_base_boost` 只差 `use_lrd_confinement: 0`；目的：区分"boost 本身会失控"和"只有关掉反馈的 LRD 会失控"。能量估算预期能自我调节（反馈约每 0.2 Myr 触发一次，能量比邻居束缚能高约 4 个数量级），待验证 | `LRD_runs_settings.txt` |
| 2026-11-26 | `LRD_boost_noLRD`（T4）正常跑到 z=0（183052 步，1 节点 40.1 h，无 NaN） | **自我调节得到验证**：f_Edd,raw 最大约 1–2，从未接近上限 100；最重的 BH 并没有变重；**过度 quench**：z=0 的 M\* 是 base 的 0.23 倍，jet 能量是 base 的 3.3 倍 | §3 第 6–8 条 |
| 2026-12-04 | 组会报告：思路、计划、T1–T4 结果，6 张图 | 报告和可复现的脚本 | `/gpfs/dbi224/group_meeting/LRD/2026-12-04/` |
| 2026-12-04 | 实现退出机制（commit `54b2ff968`） | hysteresis、E0（时长/质量/段数上限）、E1（吸积受 M_avail/t_ff 约束）、LRD 期间按质量增长限制时间步、8 个新输出；全部只在开 LRD 时生效。提交 `LRD_E1_check`（job 1612966） | `LRD_confined_feedback.md` §8 |
| 2026-12-04 | 实现 E2（commit `7f715602c`），提交 E0、E2 检查 run（jobs 1612973、1613160） | E2：被困能量作为总预算，退出时按模型自身效率分配到 thermal / jet；计划书加 Implementation status | `LRD_confined_feedback.md` §8，计划书 |
| 2026-12-08 | E0/E1/E2 检查 run 结果（重提交 1666938/39/40） | E0、E2 稳定到 z=4；E1 失控后崩溃，放弃单独使用；计划书加 Check results 一节和图 6、7 | 计划书 `#checks` |
| 2026-12-08 | 退出机制讨论；加 phase 内 Eddington cap（commit `1a4a2900a`），提交 cap=3/10/30 测试（jobs 1678854–56） | 否决温度、f_res、绝对 Ṁ_crit、部分耦合；文献：Latif+2013、Schleicher+2013（0.14 M☉/yr 是形成 quasi-star 的条件）；LRD Eddington 比文献表 | 计划书 `#exitdesign`，`LRD_confined_feedback.md` §8.1 |
| 2026-12-09 | cap 测试结果（三档都到 z=4；cap10 在 z=8.4 段错误一次，restart job 1680475 跑完） | 单靠 cap 不能退出：64 / 216 / 172 个 BH 撞上 1e8 上限；自然退出中位 14–19 Myr；BH 过多。提出 E2 方案 A/B/C 待定 | 计划书 `#captests`，`scripts/10_cap_tests.py` |
| 2026-12-09 | 所有测试和观测对比（计划书图 10，`scripts/12_obs_all_tests.py`）；决定方案 A，提交 A300_rel1 / A300_rel0 / A600_rel1（jobs 1686372–74） | 进入数量基本对（1.3–3.2×），LRD 质量段：T1/T4/E0/E2 太少，cap 测试太多；α、E0 时间上限不适合调 | 计划书 `#captests` |
| 2026-12-10 | 方案 A 结果；修复退出步 bug（commit `1c05c55ee`） | 质量上限被退出步的 ×2.4 跳变破坏；撞上限 BH 太多；释放使 M* 降到 0.63 T1 | 计划书 `#optionA`，`scripts/13_optionA.py` |

---

## 3. 目前确定的结论

1. **没有 boost 就没有超 Eddington。** baseline 中 f_Edd,raw 的峰值是 0.86（base）和 0.98（free），从未超过 1。到 z=0，97% 的 BH 一生中从没超过 0.1 Eddington，一直停在 1e5 Msun 的种子质量。原因是分辨率：气体粒子约 8.8e6 Msun，比种子大近两个数量级，Krumholz 吸积率 ∝ M² 又让小种子几乎吃不到东西。
2. **依赖密度的 boost 无效。** BH 处的 n_H（47 个邻居的核平均，kpc 尺度）只有 1e-4 到 1e-2 cm⁻³。在 4≤z≤10，只有 0.31% 的 BH 超过 n_H*=0.1，所以 β 取 1 到 3 时，越过 gate 的比例只有 0.01–0.04%。均匀 ×30 给出 0.61%。β 的效果要到 z<3 气体变密之后才出现，已经错过了 LRD 的时代（图：`boost_beta_ineffective.png`）。
3. **均匀 ×30 的点火量级合理。** 某一时刻越过阈值 1 的比例：z~5–10 时 0.2–1.7%，z<5 时约 0.2%。
4. **gate 没有退出机制，这是当前设计的根本缺陷。** f_Edd,raw ∝ M_BH，而唯一能让它下降的反馈被 gate 关掉了，所以一旦进入 LRD 就永远不会退出。这和点火器怎么选无关：只要没有退出机制，任何阈值都会失控。
5. **subgrid 质量不受气体守恒约束。** 崩溃时 BH 的 47 个邻居全部已被 nibble 到下限（8.8e6 Msun），M_dyn 停在 5e8 Msun，但 M_sub 照样增长，因为吸积率用的是 subgrid 密度，和粒子被吃掉多少无关。所以 Dominik 说的"气体耗尽 → 强吸积结束"在代码里不会发生。
6. **只开 boost、不开 gate 时会自我调节（T4 已验证，2026-12-04）。** `LRD_boost_noLRD` 稳定跑到 z=0。f_Edd,raw 的最大值在 z≥2 时一直约为 1–2，post-cap f_Edd 全程最大 1.89（z=7.9），从未接近上限 100。在 4≤z<10，有 82/6386（1.3%）的 BH 至少在一个 snapshot 中超过 1；z<4 时只有 0.12%。瞬时比例在 6≲z≲9 和静态预测相差不到 2 倍；z<5 时实测更低，因为反馈变强、BH 周围的气体被吹稀。**所以 LRD_base_boost 的失控完全来自 gate 关掉反馈。**
7. **均匀 ×30 不会让 BH 在早期长得更快。** 最重的 BH 并没有变重（z=6：7.0e5 对 9.6e5 Msun；z=0：6.8e8 对 1.4e9 Msun）。BH 吸积率密度在 z>6 是 base 的约 15 倍，3<z<6 约 7 倍，z<2 和 base 相同。但 ρ_BH 主要由种子贡献，只增加了约 1.5 倍（z≈2）。变化主要是更多 BH 离开种子质量（M>1e6 的数量，z=2：208 对 99；z=0：517 对 270）。要在早期快速长大，必须有一个反馈不耦合的阶段，也就是 LRD 阶段，而且这个阶段必须有出口。
8. **全局 boost 会过度 quench。** M\*（z=0）是 base 的 0.23 倍（−0.64 dex），z=2 时是 0.46 倍；SFRD 在 1<z<3 是 base 的 0.29 倍，z<1 是 0.14 倍。jet 能量在 z=0 是 base 的 3.3 倍，z≳3 时 thermal 和 jet 都超过 3 倍。所以 boost 如果作用于所有 BH，就要针对 GSMF 重新标定反馈，或者把 boost 限制在高红移或 LRD 阶段。此外，反馈打开时 f_Edd,raw 很少超过 2，Dominik 建议的约 100 的阈值永远达不到。
9. （未解释）T4 在 z=0 的 BH 数比 base 多（23810 对 18518）。可能是并合更少，也可能是达到 seeding 阈值的 halo 更多，待查。

---

## 4. 测试一览

| 测试 | boost | 上限 | gate | 状态 |
|---|---|---|---|---|
| `LRD_base` | 关 | 1 | 关 | 跑完到 z=0 |
| `LRD_base_free` | 关 | 9999 | 关 | 跑完到 z=0 |
| `LRD_base_boost` | 均匀 α=30 | 100 | 开，阈值 1.0 | z≈12.9–13.2 崩溃（失控增长） |
| `LRD_boost_noLRD` | 均匀 α=30 | 100 | 关 | 跑完到 z=0（job 1333446）：自我调节，但过度 quench |

完整参数、代码版本和作业配置见 `/gpfs/dbi224/LRD/LRD_runs_settings.txt`。

---

## 5. 待办（按优先级）

- [x] **加退出机制（必须）**：E0、E1、E2 都已实现（2026-12-04）；2026-12-08 验证：E0、E2 通过，E1 失控（见计划书 Check results）。 首选：subgrid 吸积受可用气体约束。邻居都被 nibble 到下限、M_sub ≥ M_dyn 时，吸积率随之降低，f_Edd,raw 掉回阈值以下，BH 自动退出 LRD 并恢复反馈。这对应 Dominik 说的"气体耗尽"。备选或补充：LRD 期间把能量存进单独的 reservoir，超过包层束缚能时一次性释放并退出（"能量延迟释放"，同时回答了 `LRD_confined_feedback.md` §6 里"confinement = lost vs delayed?"的问题）。
- [x] **跑对照组：均匀 ×30、上限 100、gate 关**（`LRD_boost_noLRD`，job 1333446）。2026-11-26 跑完到 z=0，结论见 §3 第 6–8 条。
- [x] R4 到 z=0（job 1797587）：过度 quench（M* 0.21 T1），见 2026-12-23。
- [ ] **R4 slimfix `LRD_X10_fin12_z0_slimfix`**（job 1826634）：低 z 是否还有 phase 中的 BH；R5 已取消。
- [ ] 上游 88bd3f8e19 其他修复是否移植（并合 spin、warp、edd_crit_thick；thick/slim 热反馈改动属模型改动）。
- [ ] 退出条件（若 slimfix 仍卡住）：按 2026-12-25 的比较方案选（时长上限 200–300 Myr + 重新进入须 f_raw 先 < f_out；或截断后 f_Edd < f_out）。
- [ ] Future work：phase 内换 Hopkins & Quataert 2011 torque 吸积取代 X（见 2026-12-21）。
- [ ] **处理过度 quench**：boost 只在 z>z_c、只对 M_BH≪m_gas 或只在 LRD 阶段起作用，或者降低 α（如 10）；和 base 比较 z=0 的 GSMF。
- [ ] 查清 T4 在 z=0 的 BH 数为什么比 base 多（23810 对 18518）。
- [ ] 加上退出机制后，用均匀 ×30、阈值 1 重跑 `LRD_base_boost`。重点看：gate 能不能触发、能不能退出、duty cycle、BH 质量函数（BHMF）、LRD 期间累计长出的质量（`LRDConfinedMasses`）、相邻 snapshot 之间 `LRDConfinedFlags` 是否频繁来回翻转。
- [ ] 后处理加上**按单个 BH 历史的统计**：曾经越过阈值的 BH 比例，按质量分组（用 `LastHighEddingtonFractionScaleFactors` 或 `LRDConfinedMasses > 0`），替代只看 snapshot 的中位数和最大值。
- [ ] 和 Dominik 沟通：阈值 1 和他建议的 ~100 的差别（反馈打开时 f_Edd,raw 只到约 2）；均匀 α 和他倾向的依赖密度形式的差别（附 `boost_beta_ineffective.png`）；T4 的自我调节和过度 quench（报告图 3、6）。
- [ ] （性能）LRD 期间没有反馈，`black_holes_compute_timestep` 却仍按 dt_heat/dt_jet 限制时间步，导致 BH 被卡在最小时间步。
- [ ] （健壮性）`black_holes.h` 中 `subgrid_mass < 0` 的保护拦不住 NaN；`black_hole_angular_momentum_magnitude()` 用 float 计算 M²，容易溢出。
- [ ] 标注或删除过时的 `/gpfs/dbi224/LRD/run_param_diff.txt` 和 `figs_boost_forecast/`。

---

## 6. 文件索引

**代码仓库** `tools/LRD/`

| 文件 | 内容 |
|---|---|
| `LRD_timeline.md` | 本文件 |
| `LRD_confined_feedback.md` | LRD gate 的实现说明、参数、TODO（2026-09-07） |
| `baseline_accretion_findings.md` | baseline 中没有超 Eddington 的分析（2026-09-14） |
| `eagle_vs_flamingo.md` | 编译目标的比较（2026-09-16） |
| `crash_nan_subgrid_mass.md` | `LRD_base_boost` 崩溃的排查与根因（2026-11-20） |
| `measure_bh_distributions.py` | Eddington 比、n_H、N_H 的分布（step C） |
| `predict_boosted_eddington.py` | 依赖密度的 boost 后处理预测 |
| `ignition_fraction.py` | 均匀 boost 的点火比例预测 |
| `plot_accretion_history.py` | 多组测试的 Ṁ、f_Edd、f_Edd,raw、M_sub 对红移作图，并输出表格 |
| `plot_boost_beta_ineffective.py` | "β 不起作用"的图和 caption |

**测试目录** `/gpfs/dbi224/LRD/`

| 文件 | 内容 |
|---|---|
| `LRD_runs_settings.txt` | 三组测试的设置差异（取代 `run_param_diff.txt`） |
| `accretion_vs_z.png`、`accretion_vs_z.txt` | 吸积和红移的关系 |
| `boost_beta_ineffective.png`、`boost_beta_ineffective_caption.txt` | β 不起作用的证据 |
| `figs_design/` | 依赖密度的 boost 预测（单位修正之后，可信） |
| `figs_boost_forecast/` | 同上，但在单位修正之前生成，**不可信** |
| `figs_base/`、`figs_base_free/`、`figs_measure/` | baseline 分布图 |
