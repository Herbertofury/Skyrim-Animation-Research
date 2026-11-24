# Repository instructions

Read `.agents/foundry/AGENTS-adapter.md` for the pinned shared engineering core.
Keep this file and nested instructions project-owned: setup, commands, constraints and acceptance belong here.

## Repository-local research contract

- This repository is source-led Skyrim animation research, not an installed toolchain or a tested game implementation. Read README.md, docs/WORKFLOW.md and docs/SOURCES.md before changing recommendations.
- Preserve dated evidence and compatibility distinctions. Verify current upstream claims before promoting candidates; do not silently rewrite historical snapshots or imply Blender/HKX/Skyrim runtime acceptance from documentation.
- The linked Google Sheet is the canonical sortable dataset; Markdown is curated research. Keep provenance and avoid creating a competing stale dataset.
- Keep MMD evaluation, retargeting, HKX conversion, behavior generation and runtime deployment independently documented. Optional tools are not universal prerequisites.
- Verify changed local links and references; no executable test suite is present. The wiki workflow only runs on main changes to wiki files or its workflow. Do not claim a live wiki update from a repository-only edit.

## Project skill

Use `.agents/skills/animation-research-validation/SKILL.md` for source-led tool comparisons, conversion troubleshooting and evidence updates. Its validation stages are not claims that this documentation repository contains an executable conversion pipeline.

## Mandatory pre-release optimization gate

Before finalizing every release, follow the owner-mandated [Athena zero-loss pre-release optimization standard](https://github.com/Herbertofury/Athena/blob/main/guidance/PRE_RELEASE_OPTIMIZATION.md). Evaluate shrink-anything, fast-anything and rust-anything using reviewed pinned tools in isolated worktrees; run applicable passes, compare equivalent complete workloads, keep only independently verified improvements, restore rejected changes, and record per-tool evidence or explicit inapplicability/blockers. Never weaken tests, delete required content, force a Rust rewrite or regress functionality, quality, portability, compatibility, security or protected performance metrics. Data/documentation-only releases and existing native Rust paths require honest applicability decisions, not artificial ports. Existing local and pinned governance requirements remain intact.
