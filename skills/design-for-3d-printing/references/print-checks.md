# Print checks

Choose the checks needed for the requested deliverable. If only CAD was requested, give a feasible print orientation and identify what still depends on slicing. If a sliced plate was requested, inspect the exported job itself.

## Design in print coordinates

1. Compare orientations for layer separation, shear, direct bed contact, part height, support stability, accuracy of fits and finishing access. A large raft of support under a tall rail is a poor substitute for the rail's own contact area. Prefer an existing broad face. Consider a different split or printer if supports become tall, fragile towers.
2. Preserve the entire round or hex clearance envelope when shaping openings. Put the roof above the required gauge. A pitched roof with flanks near 45° to the bed is a starting option for horizontal passages. Orient flats or use short tested bridges, chamfers, open channels or a removable cover as appropriate. Keep bearing and locating surfaces true where the fit requires it. Check the roof in actual build coordinates after rotation.
3. Check the first layer, narrow webs, corner radii, sloped ceilings, counterbores, nut entries, bore exits, changes in layer height and top skins. Check for floating islands, coincident faces, zero-thickness contact and thin ligaments that vanish in the toolpath. Inspect intended solids after STEP reimport and the actual mesh for units, size, connected components, manifold edges and normals. Investigate automatic mesh repairs.
4. Leave screw holes, rod bores, nut and standoff entries, small cord paths and blind cavities free of support. For parts intended to print without support, fix the geometry or orientation if turning support off leaves unviable spans. With exterior overhangs, prefer local painted or blocked regions. A bed-only setting can still grow through a hole or cage a support.
5. Demonstrate the exit for each support body and interface after breakaway. Check grip, tool approach and extraction past lips and undercuts. Check the volume it sweeps, including any required sideways move. If there is no realistic exit, change the part or orientation. Do not plan to drill out trapped support through a nut or bearing seat.

### What to verify in a slice

- Preserve the project's tuned per-object settings, support masks and critical layer heights. Compare model-space and bed-space positions after transforms and slicer offsets.
- Inspect slicer preview by feature and layer. In a scripted check, expand deposited paths by bead radius and half layer height, including arcs, bridges, support interfaces and first-layer expansion. Test against the clearance gauge along the entire insertion direction and the hardware's final position. Include side-loading slots. Exclude intentional threads and fits from generic clearance tests.
- A thick bridge may sag into a nut entry even with zero support. Check the roof's first strands, their anchors and the next layer. Preserve actual flat seats. Recheck the screw path after changing its mating pocket.
- For an optional offline screen, run `python3 scripts/slice_evidence.py "/path/to/job.gcode.3mf"` from the skill folder. It reads plain text G-code or embedded G-code from a sliced 3MF. It reports slicer feature labels, first occurrences and annotated layer ranges for supports, bridges and adhesion features. Use those locations to inspect the toolpaths. A combined skirt/brim tag is ambiguous. Missing labels, binary G-code or an editable-only 3MF cannot demonstrate absence of support. This screen cannot prove clearance, per-part brims, print success or strength.

## Prepare a useful bed

- Check the latest requested parts, actual quantities, hand, revision, material and color against the running tally. Replacements count once. Identify a complete buildable subassembly and any missing nonprinted hardware. Keep parts with unsettled interfaces off long production jobs. A later request for a single part supersedes a previously packed plate.
- Use the correct printer, nozzle, plate, filament and machine profile. Verify usable XY and Z, exclusion and purge zones, clips, wipes, travel and print order. Include brim, skirt and support footprints. Put an outer brim on each part by default. Check actual contact around tiny spacers, separation from bores, and whether shared brims can be removed cleanly. Inspect the final first layer against the startup purge path.
- Keep structural wall counts, skins, infill, filament and critical layer settings when changing layouts. Use local overhang and bridge cooling appropriate to the material. Avoid blanket fan, temperature or flow changes to compensate for a mechanical feed problem or poor contact. Check specialty nozzle and material requirements before slicing.
- Compare actual slicer runtime and grams including waste with available net filament and margin. Match the latest time and color constraints. Split by reliability or balance work across printers when useful. Avoid padding a job with duplicates. Preview the final slice when showing a bed. Distinguish a CAD render from deposited paths.
- For repeated failures, isolate the cause before another long job. If a spacer binds, print representative fit rings before a batch. If small parts detach, inspect first-layer contact, bed condition and brim, or move them to a proven printer. If a line snaps, inspect feed path and filament condition before tuning melt flow. If supports topple, change the layout or print face.

## Deliver and track

When the project already has a print log, keep its format. Otherwise, for a multi-job build track part or instance, revision, quantity, printer, actual material and color, job, state and replacement. Preserve the intended material separately. Track cuts and bought hardware separately from prints. A prepared file, SD copy, started job, failed part and confirmed usable print are different states. Reconcile partial failures by part.

For release, return the applicable editable source, print mesh, oriented project or printer-specific slice. Reopen the artifact and verify part list, settings, dimensions, slicer warnings and any changes to the print profile. Give the exact active file, estimated time and grams, special removal or assembly steps, and which older jobs to skip. Record supersession reversibly. Update dependent outputs after a rollback as well as after a new design.

Only transfer or start a job within the current authorization. For a requested SD copy, identify the correct volume, verify the copied bytes and flush before safe removal. For a requested remote start, establish current printer and bed readiness and verify the resulting job state. Past clearance or filament confirmation is specific to that setup.
