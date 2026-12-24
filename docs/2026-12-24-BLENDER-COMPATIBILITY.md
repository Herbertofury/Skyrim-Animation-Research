# Blender / MMD Tools / PyNifly compatibility — 2026-12-24

Source documentation corrects the August compatibility caution; no tools installed, model/motion imported, HKX exported or game launched.

| Component | Exact primary sources | Scope |
|---|---|---|
| MMD Tools | [v4.5.14 release, 2026-09-02](https://github.com/MMD-Blender/blender_mmd_tools/releases/tag/v4.5.14), [README at f1d8a98](https://github.com/MMD-Blender/blender_mmd_tools/blob/f1d8a98db5e185cfa73c9b8a8a67fa42d9eb4b14/README.md), [manifest](https://github.com/MMD-Blender/blender_mmd_tools/blob/f1d8a98db5e185cfa73c9b8a8a67fa42d9eb4b14/mmd_tools/blender_manifest.toml) | v4.x compatibility table now lists Blender 4.2–5.2; manifest minimum 4.2.0 does not guarantee later releases; GPL-3.0-or-later manifest. Release also reports PMX parser length/count validation. |
| PyNifly | [V30.4.0 release, 2026-11-27](https://github.com/BadDogSkyrim/PyNifly/releases/tag/V30.4.0), [README at 17b9b88](https://github.com/BadDogSkyrim/PyNifly/blob/17b9b88ae788944b032c497a8113b7666865f79f/README.md), [animation guide](https://github.com/BadDogSkyrim/PyNifly/blob/17b9b88ae788944b032c497a8113b7666865f79f/ANIMATIONS.md), [license](https://github.com/BadDogSkyrim/PyNifly/blob/17b9b88ae788944b032c497a8113b7666865f79f/LICENSE) | General Blender minimum 4.0; animation import/export requires 4.4+. The matching game HKX skeleton remains required. GPL v3 license text; distribution/dependencies not cleared here. |

## Qualification

The documented ranges overlap at Blender 5.2 LTS. It is no longer necessary to split versions solely because the old MMD Tools compatibility table ended at 5.1. Blender 4.2/4.3 meet MMD Tools' minimum but not PyNifly's animation minimum. Blender newer than 5.2 is outside the reviewed MMD Tools table. Retain the working environment, including the split-version fallback, until this candidate passes:

1. Record exact Blender patch, installed add-on package identities and hashes, edition, target skeleton hash, and rig; do not assume a distribution channel contains the reviewed tag.
2. On an author-owned or permitted VMD/PMX fixture, compare MMD evaluation (IK, physics, Center/Groove/Waist/Mother) at reference frames before retargeting.
3. Bake the selected target at intended sample rate; compare frame count, duration, extrema, contacts and visual root/COM path; import the actual target `skeleton.hkx`. For a NIF-derived armature, the documented Reference Skeleton option still requires the matching HKX.
4. Export correct LE/SE format, then re-import in a fresh scene with the same skeleton; compare bone ordering, timing/transforms, event annotations and root path. Verify actual actor displacement separately on the exact runtime.
5. If a gate fails, retain observations and use the previously proven stack. Do not promote based on version labels.

**Status:** source-documented overlap only. Combined installation, round-trip, native game and performance acceptance remain open in [issue #1](https://github.com/Herbertofury/Skyrim-Animation-Research/issues/1); historical catalog counts and canonical Sheet unchanged.
