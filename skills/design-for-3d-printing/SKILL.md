---
name: design-for-3d-printing
description: Design, revise or review functional 3D CAD parts and assemblies for FDM/FFF printing. Use for printable geometry, mechanical fit, fastener and tool access, load paths, wire or rope routing, print failures, orientation, supports, slicing and build plates. Applies across projects, including designs for hardware already built. Skip unrelated 3D art, rendering and CNC-only work.
---

# Design for 3D printing

Design the part together with its print orientation, mating hardware and assembly sequence. Apply the user's standing preferences below where relevant. Current project requirements and later corrections take priority. Keep the work proportional to the request. A design review can end with findings. A requested change needs the revised artifact and checks.

## Start with the real build

- Identify the current source, revision, units, datums, mates, real hardware, tools and what is already made or in progress. Treat printed interfaces, cut stock and purchased parts as fixed unless the user changes them or a concrete problem requires a change. Prefer a local adapter or service tool over scrapping good prints.
- Read annotations, reference CAD, sketches, photos and reported failures together. Map a sketch through its face origin and basis into the part frame. Constrain rough marks to the intended axes and symmetry. Preserve deliberate offsets. Resolve ambiguous speech against the hardware, especially thread, diameter, head style and moving side.
- Track each requested correction and how to check it. Keep suggestions distinct from approved changes and reported failures. Trace shared features across mirrored parts, other instances, companion pieces and saved plates. Check variants individually before copying a change. A left and right pair can differ at an insert, wire exit or bearing shoulder.

## Shape the load path

- Start with the weakest section between the applied load and its support. Look in section and at an angle. Carry material continuously across that section. Widen the root, extend overlap, or support both sides before adding a rib that ends at the same narrow neck.
- Prefer simple, deliberate outlines, aligned footprints, consistent plate thickness and matching corner radii. Join circles and blocks with tangent lines or broad tapered transitions. Round exposed corners. Keep mating faces seated flat. Avoid paired fillets that leave a seam, curves ending in sharp valleys, decorative holes, slivers, abrupt bulges and tabs with no function. Look at the full assembly from the front, side and an oblique view for abrupt width changes.
- Combine parts when the result is stronger, easier to align and printable on a stable face. Split for a real reason such as clamping, independent service, assembly order, better layer direction or support removal. Keep removable clamps and adjustment travel functional.
- Mark the layer planes on the loaded section. Check tension pulling layers apart, shear between layers, bending, twist, side loads and sustained compression. Reorient, extend the joint or bridge it with effective through-fastening. A thicker plate, stronger filament or higher infill alone cannot establish strength.
- To slim or lighten, compare actual slices at equivalent settings and reassess the whole assembly. Extra perimeters around cutouts can erase the savings. Compare against a saved baseline and keep the slimmest or lightest version that preserves the required stiffness, strength, access and motion. Stop when the next change costs a required function or yields negligible benefit.

## Check what the builder can actually do

1. Trace every fastener from head through each layer of the stack to a real threaded mate. Rehearse insertion, tightening, counterholding and removal in assembly order. **Every threaded rod gets exposed nuts and simultaneous wrench access at both ends. No recessed nuts or nut traps on threaded rods.** An ordinary driven screw may use a properly retained, support-free nut pocket. Recess heads selectively for clearance.
2. Use measured fit by function, with separate allowances for holes, seats, inserts and sliding stacks. Require full-depth hand passage for clearance screws. Gauge the entry, tightest internal section and exit. Account for the real washer, nut, driver, thread engagement and protruding tip.
3. Sweep moving parts with the actual hardware, cables and adjustment extremes present. Check that a person can thread, connect, tension, inspect and service the assembly after installation.
4. **Keep supports out of screw and rod holes, nut pockets, standoff sockets, rope passages and inaccessible cavities.** Design small rope-routing parts to print support-free. For unavoidable exterior supports, identify a grip point and an unobstructed removal path for each piece. Inspect the sliced paths for bridges and internal obstructions.
5. Give each part a stable contact face and an outer brim by default on this user's FDM plates. Preserve functional walls, material, color and fit when packing. Never trade a working part for a fuller plate.

## Use the relevant detail only

- For hardware, fits, stiffness, moving assemblies, cables, sensors or cooling, read [Mechanical checks](references/mechanical-checks.md).
- For orientation, support removal, print failures, slicing, batching or release, read [Print checks](references/print-checks.md). It includes an optional read-only G-code inspection tool.
- For machine selection, functional print defaults or previous fit tests, read [Shop defaults and calibration examples](references/shop.md). Treat those measurements as local evidence.

## Close the loop

Rebuild from source when editing CAD. Check the exported solid and print mesh, the actual mates, and the affected range of motion. Reopen the delivered files. Keep source, viewer, dimensions, cut list, bill of materials and plates consistent wherever affected. For hardware lists, give quantity, size, length, head style and what remains to buy. Retire superseded versions from the active queue without silently overwriting a release.

Answer with what changed, what was checked, the limiting result and anything the builder must still measure. Show the critical section or the sliced bed when it explains more than prose. Distinguish a CAD check, a slicer check, a physical fit and a validated operating load. If the goal is a usable final part, prioritize stable designs and clearly flag unresolved risks before recommending a long print.
