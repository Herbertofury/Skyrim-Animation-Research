# Runtime-tool release source check — 2026-12-24

This narrow update advances [issue #1](https://github.com/Herbertofury/Skyrim-Animation-Research/issues/1)'s release-ledger gate. It supplements the [historical August catalog](TOOLS.md) and [Blender compatibility review](2026-12-24-BLENDER-COMPATIBILITY.md), not the canonical Google Sheet. Observations below are publisher GitHub release metadata and pinned source documentation, not installed binary, measured speed, exact Skyrim compatibility, or runtime acceptance. No archive or DLL was downloaded or executed.

| Tool | Current primary-source observation | Exact reference and interpretation |
|---|---|---|
| Pandora Behaviour Engine Plus | GitHub latest is **v5.0.0-beta**, published 2026-10-01; release ID 401136197; `prerelease=false` in GitHub metadata, but the publisher still names it beta. The prior August catalog recorded v4.4.0-beta. | [Release](https://github.com/Monitor221hz/Pandora-Behaviour-Engine-Plus/releases/tag/v5.0.0-beta), [tag commit 1f26bbc](https://github.com/Monitor221hz/Pandora-Behaviour-Engine-Plus/commit/1f26bbc2eb3ab5222916495af164b756bb0e5775), [pinned README](https://github.com/Monitor221hz/Pandora-Behaviour-Engine-Plus/blob/1f26bbc2eb3ab5222916495af164b756bb0e5775/README.md). Publisher reports changes to XML patching, FNIS operation hashing, format conversion, and AnimSetData generation. Treat those as candidate changes, not measured improvements or a stable designation. The source describes cross-platform execution but says Windows receives extensive testing. |
| CrashLoggerSSE | GitHub latest **v1.29.3**, published 2026-12-14; release ID 481155837, `prerelease=false`. The release notes describe extending crash logs to failures omitted by the stack unwinder. | [Release](https://github.com/alandtse/CrashLoggerSSE/releases/tag/v1.29.3), [tag commit 8b15044](https://github.com/alandtse/CrashLoggerSSE/commit/8b15044b36200570fd5948ec70fd05ac2b839b23), [fix commit](https://github.com/alandtse/CrashLoggerSSE/commit/a3711e0c1af784a1c3e560d9e4a72f7562719a58), [pinned README](https://github.com/alandtse/CrashLoggerSSE/blob/8b15044b36200570fd5948ec70fd05ac2b839b23/README.md). Source documents separate AE and VR distribution references and corresponding Address Library prerequisites. It does not establish the correct binary for a particular executable version. |
| Open Animation Replacer | Official GitHub release list was empty at review; no current distribution version established from that source. | [Pinned README f4e7688](https://github.com/ersh1/OpenAnimationReplacer/blob/f4e7688b065175aff70aa523073857911e15aca3/README.md), [official source repository](https://github.com/ersh1/OpenAnimationReplacer). Source documents conditional replacement and SE/AE/VR support with edition-specific Address Library requirements. The historical version remains historical; verify the actual selected Nexus distribution and target runtime separately. |

## Publisher-declared artifact identities (not independently hashed)

| Candidate | Filename | Bytes | Publisher SHA-256 |
|---|---|---:|---|
| Pandora Windows x64 net-labelled asset | `Pandora_Behaviour_Engine_v5.0.0-beta_win-x64_net.zip` | 83,108,908 | `89c57c0d2f27afd038a68105acff9577ce49a34969ec2b0db75d5354cfe17688` |
| CrashLogger release asset | `CrashLogger_1.29.3.7z` | 5,689,981 | `5c5659d3032cae9d40825c499c37a9a7369dc134af9c4b1475535fc99add0461` |

Only metadata was inspected. The filename alone is not a verified dependency, runtime or platform contract. For eventual permitted installation, verify the intended asset's bytes/digest, selected distribution requirements and exact local game/SKSE/Address Library identity before execution. Keep existing working plugins, profiles and output intact.

## Acceptance before changing a working animation stack

1. Inventory the actual storefront, Skyrim executable build, SKSE variant, Address Library variant, installed OAR/CrashLogger binary identity and Pandora build. Keep unknown entries unknown.
2. Run Pandora against the same **permitted** representative animation/behavior fixture and input profile for the old and candidate versions. Compare output graph semantics, generated animation identifiers, FNIS/Nemesis compatibility, diagnostics, deterministic repeat behavior where required, and elapsed generation time. Use separate output mods; preserve the prior working output. A release-note speed claim is not measured proof.
3. Verify OAR-only replacement remains functional on the same runtime and condition configuration; do not regenerate behavior files for a case that only needs conditional HKX selection. Validate any behavior/annotation/root-motion scenario separately.
4. Compare CrashLogger output and existing failure diagnostics in a disposable permitted test environment; new logging evidence is not automatic diagnosis and doesn't qualify every runtime. Redact private paths or profile data before sharing logs.
5. Keep the [round-trip workflow](WORKFLOW.md) and native acceptance gates open. This release ledger has not validated the actual Windows game or the full VMD→HKX round trip.

No canonical Sheet synchronization, Wiki replacement, executable download, installed-tool compatibility, benchmark or native acceptance is claimed.
