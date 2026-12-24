# Source Ledger

**Historical August 21 catalog:** version rows remain the original reviewed snapshot. For newer compatibility evidence, see [December 24 compatibility review](https://github.com/Herbertofury/Skyrim-Animation-Research/blob/main/docs/2026-12-24-BLENDER-COMPATIBILITY.md); the canonical Sheet has not been refreshed.

**Verified research snapshot:** August 21, 2026  
**Canonical exhaustive ledger:** 69 entries in the live sortable Sheet  
https://docs.google.com/spreadsheets/d/1MUrse5aUj5M0rMvXXrrnfWCtp66WWrjiwWxo1fFaHHY/edit

This page contains the load-bearing primary links behind the wiki's recommendations.

---

# Core authoring / MMD

| Project | Current observation | Primary source |
|---|---|---|
| Blender | 5.2 LTS, released 2026-07-14 | https://www.blender.org/download/releases/5-2/ |
| MMD Tools | 4.5.13, 2026-06-28; README documents Blender 4.2–5.1 | https://github.com/MMD-Blender/blender_mmd_tools |
| MMD Tools Extension | official Blender distribution | https://extensions.blender.org/add-ons/mmd-tools/ |
| MMD Tools Append | active modern Rigify/MMD companion | https://github.com/MMD-Blender/blender_mmd_tools_append |
| MikuMikuRig rewrite | active 2026 modern-Blender branches | https://github.com/XiaoFFGe/MikuMikuRig |
| MMDBridge maintained fork | MMD-native evaluation fallback | https://github.com/rintrint/mmdbridge |
| Blender VMD Retargeting | 1.25.1 research line; layered Center/Groove/Waist methodology | https://github.com/butaixianran/Blender-Vmd-Retargeting |
| Finekit tools | VMD Checker/Retarget/VMDTMS/Bake and PMX helpers, multiple 2026 updates | https://www.finekit.co.jp/base/index2e.html |
| VMD Sizing | proportion-aware VMD processing | https://github.com/miu200521358/vmd_sizing |
| MMD MotionSupporter | Mother/All-Parent and FK→IK specialist repair | https://bowlroll.net/file/233713 |
| MikuMikuMoving | legacy but useful Integrate Layer workflow | https://sites.google.com/site/mikumikumovingeng/ |
| PV2FC | 1.2 PMX/VMD→FBX automation bridge | https://github.com/hatoghx/PV2FC |

---

# Skyrim Blender / HKX authoring

| Project | Current observation | Primary source |
|---|---|---|
| PyNifly | 28.0.0, 2026-07-17; Blender 5.2 support | https://github.com/BadDogSkyrim/PyNifly |
| PyNifly Animation Guide | `skeleton.hkx`-based workflow and annotations | https://github.com/BadDogSkyrim/PyNifly/blob/main/ANIMATIONS.md |
| blender-hkx Coach/Beefclot fork | current fork used by modern rigs | https://github.com/beefclot/blender-hkx |
| blender-hkx upstream | reference implementation | https://github.com/jgernandt/blender-hkx |
| Coach rigs | 4.1, 2026-01-19 | https://www.nexusmods.com/skyrimspecialedition/mods/148736 |
| NickNak rigs | v5, 2026-06-05 Blender 5 branch | https://www.nexusmods.com/skyrimspecialedition/mods/118525 |
| RigifyRig by Bogdan | 5.1, 2026-06-02 | https://www.nexusmods.com/skyrimspecialedition/mods/180970 |
| Retarget KBSBAUDRICE | 5.1.5, 2026-07-31; MMD preset/root tools | https://github.com/KBSBAUDRICE/Retarget |
| Blender Dragon Rig | 2026 creature-specific Rigify resource | https://www.nexusmods.com/skyrimspecialedition/mods/175903 |
| Cascadeur | active 2026 animation/polish tool | https://cascadeur.com/download |
| Cascadeur Skyrim rigs | Skyrim authoring bridge | https://www.nexusmods.com/skyrimspecialedition/mods/121536 |

---

# HKX conversion / validation / annotations

| Project | Current observation | Primary source |
|---|---|---|
| Smooth HKX_Edit / HKX_View | July 2026 viewer/editor/root-motion tooling | https://www.patreon.com/SmoothAanimation/posts/animation-tool-162933184 |
| serde-hkx / hkxc | 2.0.0, 2026-07-26 | https://github.com/SARDONYX-sard/serde-hkx |
| HKXC Anno GUI | 2.0 standalone annotation workflow | https://www.nexusmods.com/skyrimspecialedition/mods/166435 |
| Skyrim Annotation Blender Add-on | Blender-side marker/annotation authoring | https://github.com/skypia0147-dev/blender-skyrim-annotation |
| Composite HKX Conversion GUI | 3.0 compatibility converter | https://www.nexusmods.com/skyrimspecialedition/mods/154237 |
| Reskeletor | 2026 custom-skeleton HKX normalization | https://www.nexusmods.com/skyrimspecialedition/mods/182890 |
| ck-cmd | asset/bone-count inspection | https://github.com/aerisarn/ck-cmd |
| NifSkope | NIF inspection | https://github.com/niftools/nifskope |
| NifBlend | experimental modern Blender 5 NIF/KF project | https://github.com/Tzeentchnet/NifBlend |
| convertSAM | 1.0, 2026-04-12 YAML→HKX static pose | https://www.nexusmods.com/skyrimspecialedition/mods/177216 |

---

# Runtime / behavior / motion

| Project | Current observation | Primary source |
|---|---|---|
| Open Animation Replacer | 3.2.0, 2026-07-26 | https://www.nexusmods.com/skyrimspecialedition/mods/92109 |
| OAR source | maintained source | https://github.com/ersh1/OpenAnimationReplacer |
| OAR External Tool | offline OAR config editor | https://github.com/skypia0147-dev/OAR-External-Tool |
| Pandora | 4.4.0-beta August 2026 stable-labelled line | https://www.nexusmods.com/skyrimspecialedition/mods/133232 |
| AMR | annotation-driven actor displacement | https://www.nexusmods.com/skyrimspecialedition/mods/50258 |
| Animation Motion Fix | 1.1.9, 2026-08-01 | https://www.nexusmods.com/skyrimspecialedition/mods/145100 |
| Dynamic Animation Framework | 0.2.2, 2026-07-28 | https://www.nexusmods.com/skyrimspecialedition/mods/158262 |
| Effect Animation Framework | 1.0.2, 2026-02-07 | https://www.nexusmods.com/skyrimspecialedition/mods/171917 |
| Universal Behavior Runtime / A-Pose Fix | 1.1.0-a, 2026-03-17 | https://www.nexusmods.com/skyrimspecialedition/mods/168903 |
| Universal Kinematics | v2, 2026-07-23 | https://www.nexusmods.com/skyrimspecialedition/mods/185777 |
| Paired Animation Improvements | paired annotation/event runtime support | https://www.nexusmods.com/skyrimspecialedition/mods/99621 |
| Animation Queue Fix | large-library queue fix | https://www.nexusmods.com/skyrimspecialedition/mods/82395 |
| Payload Interpreter | PIE payload execution | https://www.nexusmods.com/skyrimspecialedition/mods/65089 |
| Payload Interpreter source | source repo | https://github.com/D7ry/PayloadInterpreter |
| Apply Impulse | 1.1.0, 2026-07-03 | https://www.nexusmods.com/skyrimspecialedition/mods/181584 |
| Trigger Combat Behaviour | 1.1.1a, 2026-06-05 | https://www.nexusmods.com/skyrimspecialedition/mods/167256 |
| Precision | melee collision | https://www.nexusmods.com/skyrimspecialedition/mods/72347 |
| BFCO | 3.100.5, 2026-07-19 | https://www.nexusmods.com/skyrimspecialedition/mods/117052 |

---

# Cinematic / facial

| Project | Current observation | Primary source |
|---|---|---|
| Performance Capture | 2026 webcam/MediaPipe facial capture | https://www.nexusmods.com/skyrimspecialedition/mods/174030 |
| FreeCamera Framework | 1.0.0, 2026-03-06 | https://www.nexusmods.com/skyrimspecialedition/mods/174046 |
| FreeCamera source | source repo | https://github.com/staalo18/FreeCameraFramework |

---

# Legacy references retained for diagnosis

- ConvertUI: https://www.nexusmods.com/skyrim/mods/17109
- hkxcmd: https://github.com/figment/hkxcmd
- FNIS SE: https://www.nexusmods.com/skyrimspecialedition/mods/3038
- Nemesis: https://www.nexusmods.com/skyrimspecialedition/mods/60033
- Dynamic Animation Replacer: https://www.nexusmods.com/skyrimspecialedition/mods/33746
- Blender 2.49b: https://www.blender.org/download/releases/2-49/

See **[Latest Rescan 2026-08-21](https://github.com/Herbertofury/Skyrim-Animation-Research/wiki/Latest-Rescan-2026-08-21)** for the final convergence pass.