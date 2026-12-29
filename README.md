# Design for 3D printing

A Codex skill for designing functional FDM parts that fit their hardware, carry load and can be assembled with the tools on hand.

## Install

With GitHub CLI signed in, run these commands in a new directory. The copy step stops if a skill with the same name is already installed.

```sh
gh repo clone sidrk-dev/design-for-3d-printing-skill
skills_dir="${CODEX_HOME:-$HOME/.codex}/skills"
mkdir -p "$skills_dir"
dest="$skills_dir/design-for-3d-printing"
mkdir "$dest" && cp -R design-for-3d-printing-skill/skills/design-for-3d-printing/. "$dest/"
```

Codex can discover the skill on relevant CAD and printability tasks. To call it directly, try this prompt.

> Use $design-for-3d-printing to review this bracket before I print it. Show where the layers could separate, whether I can reach both nuts with wrenches and how to orient it so the holes stay clear.

## What it checks

- [Mechanical fit and assembly](skills/design-for-3d-printing/references/mechanical-checks.md) covers fastener stacks, tool access, stiffness, moving clearances, wiring and sensor retention.
- [Print preparation](skills/design-for-3d-printing/references/print-checks.md) covers orientation, support removal, brims, bed layout and tracking revisions.
- [Shop notes](skills/design-for-3d-printing/references/shop.md) record past printer setups and fit tests. Adapt these examples to your hardware, material and slicer profile.

## Inspect a slice

From the repository root, run the optional read-only helper with Python 3.

```sh
python3 skills/design-for-3d-printing/scripts/slice_evidence.py path/to/plate.gcode.3mf
```

It reads slicer comments in text G-code or a sliced 3MF and reports where to look for supports, bridges, overhangs and brims. Confirm the actual toolpaths in the slicer. The helper cannot establish physical fit or load capacity.

[Read the full skill](skills/design-for-3d-printing/SKILL.md)
