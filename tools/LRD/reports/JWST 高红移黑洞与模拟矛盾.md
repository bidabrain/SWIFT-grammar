# JWST 早期黑洞：丰度张力稳健，质量张力存疑

文献里确有一批论文报告 JWST z>4 宽线 AGN / Little Red Dots (LRDs) 与宇宙学模拟或半解析模型之间的张力，但张力的“货币”必须分开看。最稳健的是**丰度**：LRD/宽线 AGN 的数密度约 **10^-5–10^-4 cMpc^-3**，比外推的 UV 类星体光度函数高 **~1–2 dex**，多个独立巡天在 2–3 倍以内一致；而 ASTRID 的 LRD 丰度低 **≳2 dex**，BRAHMA 只有在“气体包裹”占空比接近 1 时才追平，DELPHI 重新标定后仍需要比 pre-JWST 多吸积 **10–100 倍**的气体。**M_BH–M\* 过质量（+1 到 +3 dex）**的说法普遍存在，但它最容易被选择偏差（Lauer bias）、维里质量高估（0.5–2 dex）和宿主质量误差削弱；JADES/BlackTHUNDER 一致发现这些黑洞仍落在局域 **M_BH–σ 和 M_BH–M_dyn** 关系上。反过来，z~5 的**黑洞质量函数**被 FLARES、CAT、SC-SAM、EAGLE、DELPHI 等模型大致复现，所以“模拟普遍造不出 JWST 黑洞”这种笼统说法站不住。对你的项目，最可辩护的动机不是“过质量证明了需要新物理”，而是三件事：(i) 观测要求一个高 Eddington 比、被致密气体包裹、几乎没有快速外流的早期生长阶段；(ii) 在标准亚网格框架下，一旦反馈与吸积同步耦合，提高吸积率只会让反馈自我调节；(iii) 你的 ×30 boost 实验和 SEEDZ、Caleno+2026 的结果都直接展示了第 (ii) 点。

## 观测端：几乎每篇 JWST AGN 论文都报告 1–3 dex 的过质量

2023–2026 年的宽线 AGN、LRD 和 X 射线 AGN 论文几乎都声称 M_BH/M\* 高于局域关系。典型的暗弱宽线 AGN（M\*≈10^8–10^9）高 **1–2 dex**；最极端的几个源（UHZ1、GHZ9、UNCOVER_20466、休眠黑洞 GN-1001830、Abell2744-QSO1）的 M_BH/M\* 达到 **~0.3 到 >1**。这些论文的绝对质量大多是 10^6.2（GN-z11）到 ~10^8.2，z≈7–10 时已有多个 10^7–10^8 的源。下表列出主要观测论文（期刊信息若在笔记中标为“from memory, unverified”，这里保留该标记）。

| 论文 (arXiv) | 样本 / 对象 | 比较的量 | 声称的偏离 | 对照 / 注意 |
|---|---|---|---|---|
| Harikane+2023 ([2303.11946](https://arxiv.org/abs/2303.11946)) | 10 个 z=4.0–6.9 type-1 AGN | M_BH–M\*；数密度 | 宿主 M\* “系统性低于局域关系”；数密度高于类星体 LF 外推 | 作者认为与“理论模拟的预测一致” |
| Maiolino+2024 JADES ([2308.01230](https://arxiv.org/abs/2308.01230)) | 12 个 4<z<7 宽 Hα AGN + GN-z11 | M_BH–M\*，M_BH–σ，M_BH–M_dyn | 过质量，“接近 M_BH~M\*” | 与局域 M_BH–σ、M_BH–M_dyn 更一致 |
| Pacucci+2023 ([2308.12331](https://arxiv.org/abs/2308.12331)) | CEERS+JADES 文献汇编 z=4–7 | M_BH–M\* 拟合 | **10–100×**，>3σ；“不是选择效应” | 预测 M_BH≲10^6.5 的黑洞多 5–15 倍 |
| Jones, B. L.+2025 ([2510.07376](https://arxiv.org/abs/2510.07376)) | 70 个 3<z<7 宽线 AGN（43% LRD） | 含选择效应的贝叶斯前向模型 | 50/70 高 1–2 dex；>3σ；内禀弥散 0.9 dex；z 3.5→6.5 上升 2.3 dex | 无 journal-ref |
| Juodžbalis+2025 普查 ([2504.03551](https://arxiv.org/abs/2504.03551)) | 34 个 1.5<z<9 type-1 AGN | M_BH–M\*，M_BH–σ\* | M\* 上过质量 | 符合局域 M_BH–σ\*；否认质量被高估“数量级” |
| Durodola+2025 ([2406.10329](https://arxiv.org/abs/2406.10329)) | 19 个 JADES LRD，5<z<8 | Eddington 极限 M_BH vs M\* | ~1 dex，最高 ~4 dex | 质量依赖 L_bol |
| Kokorev+2023 ([2308.11610](https://arxiv.org/abs/2308.11610)；期刊 from memory, unverified) | UNCOVER z=8.50 | M_BH=10^8.17，M\*<10^8.7 | M_BH/M\* ≥30% | 后续 G. C. Jones+2026 ([2509.20455](https://arxiv.org/abs/2509.20455)) 确认过质量，但落在局域 M_BH–σ\*、M_BH–M_dyn 上 |
| Furtak+2024 QSO1 ([2308.05735](https://arxiv.org/abs/2308.05735)；期刊 from memory, unverified) | 透镜 LRD z=7.045 | M_BH=4×10^7 | ≥3%，可能 100% | Juodžbalis+2025 ([2508.21748](https://arxiv.org/abs/2508.21748)) 用开普勒转动曲线测得 ~5×10^7，与维里质量一致，M_BH/M\*>2 |
| Juodžbalis+2024 休眠 BH ([2403.03872](https://arxiv.org/abs/2403.03872)) | GN-1001830，z=6.68 | M_BH≈4×10^8，λ≈0.02 | 比局域高 ~1000× | M_dyn、σ 上接近局域；支持短暂超 Eddington 爆发加长期休眠 |
| Bogdán+2024 UHZ1 ([2305.15458](https://arxiv.org/abs/2305.15458)；期刊 from memory, unverified) / Goulding+2023 ([2308.02750](https://arxiv.org/abs/2308.02750)) | X 射线 AGN z≈10.1 | Eddington 质量 vs M\*=1.4×10^8 | 比局域高 2–3 个数量级 | 质量假设 Eddington 吸积 |
| Kovács+2024 GHZ9 ([2403.14745](https://arxiv.org/abs/2403.14745)；期刊 from memory, unverified) | X 射线 AGN z≈10 | M_BH≈8×10^7；z≈10 AGN LF | AGN LF 相对理论模型“过多” | 支持重种子 |
| Tripodi+2025 ([2412.04983](https://arxiv.org/abs/2412.04983)) / Taylor+2025 ([2505.04609](https://arxiv.org/abs/2505.04609)) | z=8.63 / z=9.29 LRD | M_BH ~10^8 / 10^7.6 | “强烈挑战现有标准理论模型和模拟” | 需要重种子或超 Eddington |
| Yue+2024 ([2309.04614](https://arxiv.org/abs/2309.04614)) / Marshall+2025 ([2410.11035](https://arxiv.org/abs/2410.11035)) | z≈6–7 亮类星体宿主 | M_BH/M\* | ~2 dex / ~3 dex | 选择效应“只解释一部分” |
| Ding+2023 ([2211.14329](https://arxiv.org/abs/2211.14329)) | 两个 z>6 HSC 低光度类星体 | M_BH/M\* | **无偏离**，与低红移分布一致 | 反例 |

在丰度上，各巡天给出的数值相当一致。Kocevski+2024（341 个 LRD，[2404.03576](https://arxiv.org/abs/2404.03576)）和 Kokorev+2024（260 个 LRD，[2401.09981](https://arxiv.org/abs/2401.09981)）在 z=4.5–6.5、M_UV=−17 到 −20 范围的 UV LF 为 **log Φ≈−4.5 到 −5.2 cMpc^-3 mag^-1**。Greene+2024 称其比最暗的 UV 选类星体“常见 100 倍”（[2309.05714](https://arxiv.org/abs/2309.05714)）。Akins+2024 的 COSMOS-Web 光度函数约为 Shen+2020 类星体 LF 的 **~100 倍**（[2406.10341](https://arxiv.org/abs/2406.10341)）。Matthee+2024 给出 ~10^-5 cMpc^-3，“比外推高一个数量级”（[2306.05448](https://arxiv.org/abs/2306.05448)）。不过超出的倍数取决于比较对象：相对 UV 类星体约 **2 dex**，相对 X 射线选 AGN 只有 **~4–10 倍**（Kocevski+2024）。

## 模拟端：标准模型差 0.5 到 >2 dex，但各自的“货币”不同

在模拟和半解析模型这边，“标准”的大体积模型（EAGLE/FLARES、TNG、ASTRID、FABLE fiducial、严格种子的 BRAHMA、Eddington 限制的 CAT、pre-JWST 标定的 DELPHI）在 z>5 时都低于 JWST 黑洞群体。差距用四种不同的量表述：M_BH/M\* 约差 1 dex，LRD 数密度差 ≳2 dex，z=7 亮端 LF 差 1–3.2 dex，FLARES 的光度函数在 z>5 处“下降得快得多”（只有定性描述）。

| 模拟 / 模型 (arXiv) | 设置要点 | 与 JWST 的比较 | 声称的差距 | 能否修复、修复条件 |
|---|---|---|---|---|
| FLARES，Wilkins+2024 ([2404.02815](https://arxiv.org/abs/2404.02815)) | EAGLE AGNdT9；种子 10^5/h；Eddington 上限；ε_r=0.1；m_gas 1.8e6 | 光度函数 | z>5 时预测 LF “下降得比观测快得多”；He+23 意味着比 z=5 预测多 ~0.5 dex 的 BH | 作者列出的可调项：种子质量、Eddington 限制器、ε_r |
| ASTRID，LaChance+2025 ([2505.20439](https://arxiv.org/abs/2505.20439)，[2512.13957](https://arxiv.org/abs/2512.13957)) | 大盒子，后处理加入气体包裹 SED | LRD 数密度 | 即使加入包裹，仍低 **≳2 dex**；缺乏过质量 BH | — |
| BRAHMA，同上 + Bhowmick+2024/2025 ([2406.14658](https://arxiv.org/abs/2406.14658)，[2510.01322](https://arxiv.org/abs/2510.01322)) | 1e4–1e5 重种子，TNG 反馈 | M_BH–M\*；LRD 丰度；z~9–10 质量 | 严格种子比 Pacucci+23 低 ~10×；TNG 反馈在 z≳9 压制吸积 | 宽松种子 + 并合延迟 ≤750 Myr；LRD 丰度 Φ~2×10^-4 Mpc^-3，但需要包裹占空比“接近 1，现有理论模型并未预测” |
| AMBRA，Zhou+2026 / LaChance+2026 ([2604.01123](https://arxiv.org/abs/2604.01123)，[2609.26999](https://arxiv.org/abs/2609.26999)) | ASTRID 体积 + BRAHMA 种子 | BH 密度；LRD n(z) | z>6 LRD 不足，下降太陡 | 大量早期种子 + 并合；加入未解析变光后大致一致；LRD 寿命 3–300 Myr |
| TNG+RT，Bulichi+2025 ([2507.11605](https://arxiv.org/abs/2507.11605)) | MillenniumTNG 原星团 zoom | M_BH–M\*；AGN 亮度 | BH 低于局域关系，AGN “明显比观测暗” | 降低 ε_r 仍不够 |
| FABLE，Bennett+2023 ([2305.11932](https://arxiv.org/abs/2305.11932))，Ortame+2026 ([2603.00241](https://arxiv.org/abs/2603.00241)) | fiducial Eddington 上限 | 最亮类星体；矮星系 BH | fiducial “无法”复现 | 更早播种 + 温和超 Eddington；sink 吸积 |
| DELPHI，Cáceres-Burgos+2025 ([2511.20414](https://arxiv.org/abs/2511.20414)) | SAM，重新标定 | 热光度函数 | 需多吸积 **10–100×**；z=7 亮端仍低 1–3.2 dex，z=5 高 0.22–1.6 dex | 重种子 + 大幅增强吸积 |
| DELPHI+PHANES，Dayal 2026 ([2604.20966](https://arxiv.org/abs/2604.20966)) | 轻 / 重 / PBH 种子 | M_BH/M\*=0.3–1 | 只有“轻种子 + Eddington 限制”被排除 | 重种子 + 超 Eddington 或 PBH |
| SEEDZ，Prole+2026 ([2602.09104](https://arxiv.org/abs/2602.09104)) | 超 Eddington 爆发 5–30 Myr | z>12.5 最大 BH 质量 | 若反馈不被约束，最大质量不显著超过 **~10^6** | 反馈“被约束在 MBH 附近”或很弱 |
| Caleno+2026 ([2606.04081](https://arxiv.org/abs/2606.04081)) | 10^9 Msun 并合晕 | 超 Eddington 能否维持 | 反馈开启时（动能主导）被压制 | 只有关闭反馈时并合后才出现超 Eddington |
| CAT，Schneider+2023 / Trinca+2024 ([2305.12504](https://arxiv.org/abs/2305.12504)，[2412.14248](https://arxiv.org/abs/2412.14248)) | SAM，Eddington 限制 vs 超 Eddington | 光度；M_BH/M\* | Eddington 限制版不能复现光度；据搜索摘要，仍低估 LRD 选 AGN ~1 dex（**unverified detail**，未在摘要中核实） | 并合触发的 0.5–3 Myr 短暂超 Eddington 爆发，占空比 1–4% |

能复现 JWST 的模型都有明确的使能假设：超 Eddington 吸积（SWIFT-EAGLE 原星团 zoom，[2410.09450](https://arxiv.org/abs/2410.09450)；COLIBRE 100 Edd 上限，[2601.15207](https://arxiv.org/abs/2601.15207)；AESOPICA，[2607.26177](https://arxiv.org/abs/2607.26177)；Chon+2026 RHD，[2601.04955](https://arxiv.org/abs/2601.04955)），宽松或大量的重种子加快速并合（BRAHMA 宽松种子，[2402.03626](https://arxiv.org/abs/2402.03626)；AMBRA），或者前向建模的选择效应（AESOPICA；Li+2024）。COLIBRE 与你的分辨率最接近：m7（m_gas~1.5×10^7）下，fiducial 的 100 Edd 上限让 z=7.5、M\*≳10^10 宿主中的 BH 比 Eddington 上限版重 **0.5–0.7 dex**；上限取 0.1 时 BH 几乎停在种子质量。COLIBRE 中约 **50%（z≳7 时 50–70%）**的高红移 BH 生长是超 Eddington 的，但只占几个百分比的时间（[Chaikin+2026](https://arxiv.org/abs/2601.15207)）。Huško+2024 的 SWIFT-EAGLE（SPIN_JET 类）原星团 zoom 中，无上限的超 Eddington 在 z~7.5 产生一次剧烈爆发，到 3×10^8；之后反馈同时停止 BH 和星系的生长，**喷流会降低 BH 质量**（[2410.09450](https://arxiv.org/abs/2410.09450)）。这些结果来自罕见的原星团环境，作者自己也指出 EAGLE 是在 z=0 标定的，并非为高红移 BH 设计。

## 黑洞质量函数基本吻合，真正的缺口在“LRD 可见性”

把各篇结论按货币归类后，可以看出“模拟低估 JWST AGN”并不是统一的结论。在**黑洞质量函数**上，Taylor+2024 在 3.5<z<6 的完备性改正 BHMF（log Φ≈−3.59 @ 10^6.25，−3.95 @ 10^7.25，−5.12 @ 10^8.25 cMpc^-3 dex^-1）“与多种理论模型一致”，包括 SC-SAM、CAT（Eddington 限制）和 FLARES，只有 Trinity 的 BLAGN 曲线偏离 1–2 dex（[2409.06772](https://arxiv.org/abs/2409.06772)）。Kokorev+2024 的 z~5 下限 BHMF 与 **EAGLE 和 DELPHI 一致**（[2401.09981](https://arxiv.org/abs/2401.09981)）。Matthee+2024 称其 BH 质量函数“与大型宇宙学模拟一致”（[2306.05448](https://arxiv.org/abs/2306.05448)）。Porras-Valverde+2025 发现大多数基于物理的 SAM 在 z=4–5 与 BLAGN BHMF 一致（[2504.11566](https://arxiv.org/abs/2504.11566)）。Habouzit+2025 比较了 9 个大模拟（含 EAGLE、TNG、Astrid、BlueTides），发现它们的热光度函数**包络住了** JWST 数据，在 L_bol~10^44 处彼此相差 >1 dex；但在 z=4 的 BHMF 上，Illustris、EAGLE、Astrid 低于观测，log M_BH≥8 时差距在 1 dex 以内，更低质量时超过 1 dex（[2405.05319](https://arxiv.org/abs/2405.05319)）。

张力在三种情况下最突出。第一是要求 **LRD 式可见性**（致密、红、AGN 主导）时：ASTRID 低 ≥2 dex，AMBRA 在 z>6 不足，BRAHMA 需要占空比 ~1。第二是 **z≳7 的亮端和高红移 BHMF 归一化**：Taylor+2026 发现 z~8 BHMF“需要 10^5 Msun 重种子，或轻 / 中等种子的超 Eddington 吸积”才能匹配归一化（[2610.37564](https://arxiv.org/abs/2610.37564)），DELPHI 在 z=7 低 1–3.2 dex。第三是**单个极端源**，比如 z~9–10 时 >10^7 的黑洞（GHZ9、UHZ1、CAPERS-LRD-z9）：BRAHMA 在 TNG 反馈下无法构建这些源（[2510.01322](https://arxiv.org/abs/2510.01322)）。一个经验模型也提示了张力的形态：Lumina RHD（500 cMpc 盒子）只有在假设 M_BH≤10 M_seed~10^7 的 BH 处于 LRD 阶段、占空比 30% 时，才能复现 LRD 的 LF 和成团性（[2605.24112](https://arxiv.org/abs/2605.24112)）。这说明缺的是一个**早期、可见的高吸积相**，而不只是更多的黑洞质量。

Soltan 型论证给出另一种约束。按标准 bolometric 改正，LRD 意味着 BHAD~10^-4 Msun/yr/cMpc^3，且从 z~2 到 9 不演化（Akins+2024）。要与 z≈4–5 的 BH 质量密度相符，辐射效率需要翻倍，对应 ~96% 的最大自旋（Inayoshi & Ichikawa 2024，[2402.14706](https://arxiv.org/abs/2402.14706)）。如果改用 BH envelope 模型重新分析，L_bol 下降 ≳1–2 个数量级，LF、BHAD 和 BHMF“与 z<5 AGN 一致”（Umeda+2025，[2512.04208](https://arxiv.org/abs/2512.04208)）。Jahnke 2024 则指出，z=6 时 UV 亮类星体的积分生长至少比推断的 ρ_BH 低 10 倍，即 >90% 的早期生长是被遮蔽的或低效率的（[2411.03184](https://arxiv.org/abs/2411.03184)）。

## 四类反驳：削弱了质量张力，却加强了“高 Eddington、包裹相”

**选择偏差（Lauer bias）。** Volonteri+2023 很早就指出，在 z>9 只有过质量、高 Eddington 比的 MBH 能被探测到（[2212.04710](https://arxiv.org/abs/2212.04710)）。Li+2024 认为选择偏差加上测量误差“可以在很大程度上解释”所报告的偏离（[2403.00074](https://arxiv.org/abs/2403.00074)）。Ziparo+2026 用截断似然的前向模型得到斜率和归一化**与局域一致**，只是内禀弥散达 **0.63 dex**，即“演化主要在弥散而非平均归一化”；但其样本只有约 20 个 JADES 源（[2603.04358](https://arxiv.org/abs/2603.04358)）。Ren+2025 在 M\*>10^9.5 的宿主中找到的 AGN 落在局域关系附近或下方（[2509.02027](https://arxiv.org/abs/2509.02027)）。Brooks+2025 用叠加方法得到中位 BH 为 10^5.2–10^6.1，宿主 10^7.8–10^8.6，至多过质量 10 倍（[2511.19609](https://arxiv.org/abs/2511.19609)）。SHELLQs-JWST 的结果与“不演化、弥散 ~0.80 dex”的内禀关系一致（[2507.23066](https://arxiv.org/pdf/2507.23066)，[V-snip]）。反方是 Jones+2025 和 Pacucci+2023，它们在考虑选择后仍得到 >3σ 的偏离。两派的实际分歧在于**内禀弥散**的假设。

**维里质量高估。** 各方声称的高估幅度从约 3 倍（Pacucci & Narayan 2024，[2407.15915](https://arxiv.org/abs/2407.15915)），到约 1 dex（Lupi+2024，[2406.17847](https://arxiv.org/abs/2406.17847)），再到约 2 dex（Rusakov+2025 认为电子散射展宽谱线，真实质量为 10^5–10^7，[2503.16595](https://arxiv.org/abs/2503.16595)；Naidu+2025 称“可能高估数量级”，[2503.16596](https://arxiv.org/abs/2503.16596)）。Greene+2025 得到 L_bol/L_5100≈5，使 L_bol 比已发表值低约 10 倍，对应 BH~10^5–10^7（[2509.05434](https://arxiv.org/abs/2509.05434)）。反证有三条。QSO1 的直接动力学质量与维里质量一致（[2508.21748](https://arxiv.org/abs/2508.21748)）。Brazzini+2025 在“Rosetta Stone” LRD 中发现，没有一个电子散射模型能同时拟合 Hα、Hβ、Paβ（[2507.08929](https://arxiv.org/abs/2507.08929)）。Juodžbalis+2025 认为散射情景“在多个方面站不住”（[2504.03551](https://arxiv.org/abs/2504.03551)）。据搜索摘要（**未从摘要核实**），Übler 2026 综述认为 LRD 单历元质量系统性偏高的证据有几条，但统计量有限（[2610.18263](https://arxiv.org/abs/2610.18263)）。合理的折中是 **0.5–1 dex 的系统高估**；2 dex 的说法仍有争议。

**LRD 作为“黑洞星” / 致密包层。** 2024–2026 年逐渐收敛出一个图像：吸积黑洞被埋在 n~10^9–10^11 cm^-3、几乎无尘、光学厚的气体包层中，包层产生 Balmer 跳变和吸收、V 形 SED、X 射线弱以及无热尘辐射（Inayoshi & Maiolino 2025，[2409.07805](https://arxiv.org/abs/2409.07805)；Ji+2025，[2501.13082](https://arxiv.org/abs/2501.13082)；de Graaff+2025，[2503.16600](https://arxiv.org/abs/2503.16600)；Naidu+2025）。这个图像有两个方向相反的推论。一方面它降低宿主 M\*：QSO1 中恒星只贡献 ≤10% 的光学光，M_dyn<4×10^8，这会让 M_BH/M\* **变大**。另一方面它也可能降低 L_bol 和 M_BH（Umeda+2025；Greene+2025）。另有一派认为 LRD 根本不是 AGN，而是超大质量恒星：Nandal & Loeb 2025（[2507.12618](https://arxiv.org/abs/2507.12618)，[V-snip]）、Zwick+2025（[2507.22014](https://arxiv.org/abs/2507.22014)，[V-snip]）、Chisholm+2026（[2602.15935](https://arxiv.org/pdf/2602.15935)，[V-snip]）；或者是致密星暴（Pérez-González+2024，[2401.08782](https://arxiv.org/abs/2401.08782)；Baggen+2024，[2408.07745](https://arxiv.org/abs/2408.07745)）。

**X 射线弱。** LRD 和 JWST 宽线 AGN 比标准 AGN SED 弱 **1–2 dex**（Maiolino+2024，71 个 AGN，[2405.00504](https://arxiv.org/abs/2405.00504)；Yue+2024 叠加，[2404.13290](https://arxiv.org/abs/2404.13290)）。Ananna+2024 由 X 射线上限推得 M_BH≲(1.5–16)×10^6（若吸积处于 Eddington 极限），比维里质量低 ≥1.5 dex（[2404.19010](https://arxiv.org/abs/2404.19010)）。解释分成两路。一路是 Compton 厚、贫尘的气体，即 Maiolino+2024 的 BLR 云或 Begelman & Dexter 2025 的包层。另一路是超 Eddington 下本征软 / 弱的 X 射线（Γ≈3–4）：Pacucci & Narayan 2024 的 GRRMHD 模拟中 1.4<f_Edd<4、自旋 0；Madau & Haardt 2024（[2410.00417](https://arxiv.org/abs/2410.00417)）；Lambrides+2024（[2409.13047](https://arxiv.org/abs/2409.13047)）；Trinca+2026 的联合拟合强烈偏好 10^6–10^7 BH 在 f_Edd≫1，质量“与局域关系一致或更低”（[2602.22305](https://arxiv.org/abs/2602.22305)）。

**明确主张“没有真实张力”的论文**包括：Li+2024、Ziparo+2026、Ren+2025、Brooks+2025（选择效应）；Lupi+2024、Trinca+2026、Umeda+2025、Greene+2025（质量 / 光度改正）；McClymont+2025 THESAN-ZOOM，它认为若 M_BH–M_dyn 是基本关系，富气体、暗物质主导的低质量宿主会自然给出 M_BH/M\*≈0.1（M\*=10^6）到 ≈0.01（M\*=10^10.5）（[2506.13852](https://arxiv.org/abs/2506.13852)）；AESOPICA，它认为宽线选择“自然恢复”表观过质量（[2607.26177](https://arxiv.org/abs/2607.26177)）；以及 COLIBRE 对 z≳10 星系的“良好吻合”（[2608.19007](https://arxiv.org/abs/2608.19007)）。Roberts+2026 指出，Soltan 论证偏好仅略高于局域的 M_BH–M\* 关系，并且丰度可以由“高关系 + 低占空比”或“中等关系 + 高占空比”两种方式复现（[2601.23250](https://arxiv.org/abs/2601.23250)）。这些反驳有一个共同点：**降低质量的论文几乎都保留了近 Eddington 或超 Eddington 吸积**。所以它们削弱的是“过质量”，加强的却是“存在高 f_Edd 阶段”。“无张力”立场需要同时接受约 0.5–1 dex 的质量下调和 Lauer 偏差改正，Jones+2025 和 Juodžbalis+2025 两个阵营都不接受只做其中一项。

## 对你的 SWIFT SPIN_JET 项目：如何措辞，引用谁

**先把你的模拟放到观测的数字里。** 你的盒子体积 V≈4.7×10^4 cMpc^3。按 Taylor+2024 的 BHMF（3.5<z<6），每 dex 预期约有 **12 个** 10^6.25 的 BH、**~5 个** 10^7.25 的 BH、**~1.7 个** 10^7.75 的 BH。按 Kokorev+2024 的 z~5 下限 BHMF，10^7 处约有 **1.2 个**。LRD 总数密度 0.7–3×10^-4 cMpc^-3 对应 **~3–14 个**（以上均为由笔记中表格值换算的我方推算）。你所有运行在 z=6 的最大 BH 只有 ~10^6，因此即使把观测质量整体下调 1 dex，盒子里也应当有几个 ~10^6–10^7 的 BH，而你基本没有。这个缺口与 M\* 争议无关，是一个**独立且稳健的检验**。不过有两点要说明。第一，Kokorev 和 Taylor 的 BHMF 被 EAGLE、FLARES 等模型大致复现，所以你的缺口不能直接归咎于“EAGLE 物理”。更可能的原因是分辨率和体积：种子 10^5 只有 m_gas（8.8×10^6）的 ~1%，FLARES 只把 >10^7 的 BH 视为已解析（[FLARES XV](https://arxiv.org/html/2404.02815)）；36 cMpc 盒子缺少 FLARES 和原星团 zoom 里承载 10^8–10^9 BH 的稀有高密度区。第二，盒子内的计数只有个位数，泊松噪声和宇宙方差都很大。你的 ×30 boost 运行在 z~6 有 ~2×10^-4 cMpc^-3 个超 Eddington BH，**数目上**与观测 LRD 总丰度和 BRAHMA 的 2×10^-4 Mpc^-3 相当。但观测 LRD 的 M_BH 大多在 10^6.5–10^8，λ_Edd~0.1–1，未必 >1，所以“数目相当”不等于“复现了 LRD”。

**你的 ×30 实验已有直接的文献对应。** SEEDZ 发现，只要反馈不被约束在 MBH 附近或者不足够弱，超 Eddington 爆发后 BH 自我反馈会清空宿主，最大质量停在 **~10^6**（[Prole+2026](https://arxiv.org/abs/2602.09104)），这几乎就是你看到的结果。Caleno+2026 发现反馈开启时 10^9 晕并合不会引发持续的超 Eddington（[2606.04081](https://arxiv.org/abs/2606.04081)）。BRAHMA 发现 TNG 反馈在 z≳9 压制吸积，并且极端 z~9–10 比值需要“减弱 AGN 热反馈”，而**减弱 SN 反馈并不能提高 M_BH/M\***（[2510.01322](https://arxiv.org/abs/2510.01322)）。Lupi+2024a 的 zoom 中超 Eddington 能维持数十 Myr、生长 3 个数量级，但增长取决于动能反馈强度，适中自旋会降低反馈效率（[2312.08422](https://arxiv.org/abs/2312.08422)）。Gordon+2024 的亚 pc 模拟只有在热反馈效率很弱时，超 Eddington 才维持约 100 kyr（[2412.06888](https://arxiv.org/abs/2412.06888)）。Huško+2024 表明 SPIN_JET 中喷流降低 BH 质量（[2410.09450](https://arxiv.org/abs/2410.09450)）。这一点值得注意：Inayoshi & Ichikawa 2024 用 Soltan 论证得出高自旋并预测喷流，Pacucci & Narayan 2024 却偏好自旋 0。在 SPIN_JET 中，超 Eddington 生长会把 BH 转快并打开喷流通道，所以 **LRD 阶段内需要同时压制喷流和热反馈**，否则“受限反馈”会从喷流支路漏掉。

**最直接支持“LRD 阶段反馈受限 / 弱”的论文。** 按支持力度排序：

1. Kido+2025（[2505.06965](https://arxiv.org/abs/2505.06965)）。它明确指出超 Eddington 盘的外流“除非被约束，否则会摧毁 LRD 本身”，而光学厚包层“在引力上约束外流”，“调节反馈”，并由 ~1 Msun/yr 的 ISM 内落供给。这是最贴合你设计的论文。
2. Maiolino+2024（[2405.00504](https://arxiv.org/abs/2405.00504)）。JWST AGN“缺乏显著快速外流”，标题直接称其为 “feedback-free”。
3. Begelman & Dexter 2025（[2507.09085](https://arxiv.org/abs/2507.09085)）。晚期 quasi-star，超 Eddington 从包层吸积，寿命数十 Myr；作者认为大多数或全部 SMBH 都经历这一阶段。
4. Rusakov+2025。致密电离茧，“非常温和的中性外流”。
5. King 2024b（[2410.16970](https://arxiv.org/abs/2410.16970)）。50–100× Eddington 供给，准直辐射，“没有易探测的外流迹象”。其 2024 MNRAS 531, 550 主论文的 arXiv ID **UNVERIFIED**。
6. Inayoshi 2025（[2503.05537](https://arxiv.org/abs/2503.05537)）。新种子的头一两次 AGN 活动表现为 LRD，致密气体中的超 Eddington 爆发使 BH 过质量。
7. 模拟侧：Chon+2026 在 RHD 中自然得到“短寿、被包裹”的超 Eddington 相，到 z~8 长到 ~3×10^7，并发表于 Nature（[2601.04955](https://arxiv.org/abs/2601.04955)）；Prole+2026 给出“反馈必须被约束在 MBH 附近”的反面证据。

需要如实写出的反证是：Inayoshi & Maiolino 2025 的蓝移 Balmer 吸收表明存在致密的核区外流，Wang+2024 测得电离外流功率最高约 1% L_AGN（[2403.02304](https://arxiv.org/abs/2403.02304)）。也就是说，外流存在，只是能量低，并局限在核区尺度。另外，笔记中**没有找到任何一个大体积宇宙学模拟把“黑洞星 / 包层”做成亚网格成分**。LaChance+2025/2026 的气体包裹 SED 只是后处理。这既是你的工作的新颖点，也意味着没有现成的参数可以直接引用。

**推荐的动机措辞（中文草稿，可直接改写进论文 / 组会）：**

> JWST 在 z≈4–8 发现了数密度约 10^-5–10^-4 cMpc^-3 的宽线 AGN/LRD 群体，比外推的 UV 类星体光度函数高 1–2 dex（Kocevski+2024; Kokorev+2024; Akins+2024; Greene+2024）。它们普遍 X 射线弱、缺乏快速外流，并显示致密（n~10^9–11 cm^-3）气体吸收的特征（Maiolino+2024; Inayoshi & Maiolino 2025; Ji+2025）。这些特征指向一个早期、高 Eddington 比、被致密气体包裹、反馈难以向外耦合的生长阶段（Kido+2025; Begelman & Dexter 2025; Inayoshi 2025）。在大体积模拟中，若 AGN 反馈与吸积同时耦合，提高吸积率只会触发自我调节，BH 生长停滞在 ~10^6 Msun（Prole+2026; Caleno+2026；我们的 ×30 boost 实验），而标准模型低估 LRD 式 AGN 的丰度（ASTRID ≳2 dex；BRAHMA 需要接近 1 的包裹占空比，LaChance+2025）。我们因此引入一个唯象的“LRD 阶段”：超 Eddington 吸积期间反馈暂不耦合，并设定退出条件，以检验这样一个阶段能否同时产生观测到的 BH 质量函数、LRD 丰度及其红移演化，并保持在 M_BH–σ/M_dyn 关系附近。

这段措辞**刻意回避**了三种说法：“JWST 黑洞过质量 1–3 dex，证明模拟失败”（受选择偏差和质量高估影响，有争议）；“模拟普遍低估 BHMF”（被 Taylor+2024、Kokorev+2024、Matthee+2024 反驳）；“LRD 一定是 AGN”（有超大质量恒星和星暴两派）。可以稳健陈述的是四点：丰度相对 UV 类星体的超出；QSO1 证实至少有些 LRD 黑洞确实过质量（动力学质量，[2508.21748](https://arxiv.org/abs/2508.21748)）；X 射线弱和缺乏快速外流；大模拟在 LRD 式丰度上的不足。

**退出机制可借鉴的数值**（组合方式是我的推断，不来自单篇论文）。时间上限方面，Begelman & Dexter 给出数十 Myr，AMBRA 的 LRD 寿命为 3–300 Myr（低质量 ~30 Myr，高质量 ~100 Myr），Arita+2024 的成团分析给出寿命 ~4 Myr、占空比 0.37%（[2410.08707](https://arxiv.org/abs/2410.08707)）。质量阈值方面，Lumina 用 M_BH≤10 M_seed~10^7。供给阈值方面，Kido+2025 的包层依赖 ~1 Msun/yr 的内落，Zana+2025 的超 Eddington 在 <1 Myr 内因气体耗尽而停止（[2508.21114](https://arxiv.org/abs/2508.21114)）。事件次数方面，Inayoshi 2025 用“每个种子 1–2 次”。

**验证时优先比较的诊断量：**
- Taylor+2024/2026 的 BHMF；
- LRD 数密度随 z 的演化（观测在 z~4.5–8 近似平台于 ~10^-4.5，z<4 是否下降存在争议：Ma+2026 [2611.26685](https://arxiv.org/abs/2611.26685) 与 Loiacono+2026 [2606.30253](https://arxiv.org/abs/2606.30253) 结论冲突）；
- **M_BH–σ 或 M_BH–M_dyn** 以及 M_BH–M\* 的**弥散**（Ziparo 0.63 dex，Jones 0.9 dex），而不是 M_BH–M\* 的平均值；
- 宿主晕质量 ~10^11–10^11.5（Arita+2024；Zhuang+2025，[2505.20393](https://arxiv.org/abs/2505.20393)）；
- 积分 ρ_BH(z) 与 BHAD（Akins ~10^-4，Taylor+2026 z~8 为 4.8×10^-7 Msun/yr/cMpc^3）。

另外，EAGLE 参考模型（种子 10^5/h，Schaye+2015，[1407.7040](https://arxiv.org/abs/1407.7040)，[M] 未在本次重新核实）中，SN 反馈在 ~10^12 Msun 以下的晕中调节 BH 生长（Bower+2017，[1607.07445](https://arxiv.org/abs/1607.07445)，[M] 未在本次重新核实）。这意味着即使 AGN 反馈被约束，你的低质量宿主中 SN 加热的气体仍可能限制 Bondi 供给。BRAHMA 的结果（减弱 SN 反馈并不提高 M_BH/M\*）表明这一点未必是主导因素，但值得做一组对照。

## 结论

这批文献改变的是问题的重心：JWST 的挑战越来越像“**生长模式**”问题，而不是“黑洞太重”的问题。降低质量的模型（电子散射、包层、超 Eddington X 射线弱）和保持质量的测量（QSO1 动力学质量）分歧很大，但它们都要求一个**高 f_Edd、致密气体包裹、对外反馈效率低**的阶段。在标准亚网格中，反馈随吸积同步耦合，这样的阶段无法出现。你的 ×30 boost 结果是这一结论在 SWIFT SPIN_JET 中的直接复现，可以作为“为什么需要受限反馈”的内部证据，与 Prole+2026、Caleno+2026 并列，而不必依赖有争议的 M_BH/M\* 偏离幅度。

由此也引出一个可检验的预测，比“匹配一个数值”更有说服力。如果 LRD 阶段确实是早期生长的主通道，那么开启它之后应当出现三个结果：z~5–8 的 BHMF 在 10^6–10^7.5 处被抬升到 Taylor+2024 的水平；M_BH–M\* 的弥散增大，但 M_BH–M_dyn 仍接近局域关系；退出后的反馈释放在宿主上留下可见痕迹，比如 Huško+2024 中宿主质量减半、尺寸变大约 10 倍。反过来，如果 BHMF 被抬升了，但 LRD 丰度需要占空比接近 1 才能匹配（像 BRAHMA 那样），那就说明问题出在可见性建模上，而不在生长物理上。在 36 cMpc 盒子里，这些检验都受个位数计数的限制。要得出可发表的结论，最终需要更大的体积，或者对高密度区做 zoom。
