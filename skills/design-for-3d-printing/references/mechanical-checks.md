# Mechanical checks

Use the sections that match the hardware. For each interface, name what locates it, what retains it, what carries load, what must move freely and how it comes apart.

## Fasteners and fit

- Start from affordable standard hardware the user can obtain and tools they have. Prefer common diameters and a short list of stock lengths. Reuse a bolt pattern or an existing bearing size when the load, grip, fit and assembly order allow it. Do not assume precision turning, custom shafts, specialty fasteners, bonding or a lightweight alloy.
- Model actual head, socket, nut type, washer, thread and usable length. A square placeholder cannot check a hex locknut. Button and socket cap heads have different envelopes. Similar metric and inch shanks do not imply matching threads. Keep a smooth bearing surface where rotation or location requires one.
- Compute grip through every member including any washers, standoffs, gaps, sleeves and counterbore floors. Check threaded length, lock feature engagement, remaining blind depth, tip projection, and the next moving surface. Update the hardware and cut list after changing any layer. Include cut kerf and finished lengths when allocating stock.
- Rehearse the difficult sequence. Can the long rod enter from outside? Can the second nut be started after the plates close? Can two actual wrenches engage and turn together? Include swing or re-indexing, handle clearance, socket depth over a projecting stud and withdrawal. With threaded rods, move obstructions or extend the ends to accessible flats. A captured rod nut fails this user's requirement even if the CAD stack fits.
- For driven screws, use a captive nut only where the entry, flats, back clearance and full thread path survive printing. Provide a stop against push-through and room to start the screw. Check the tip space behind the nut. A side-loading slot needs clearance for the whole nut to travel. Check anti-rotation throughout tightening. For inserts, use the actual insert profile, pilot, depth, surrounding wall and straight installation-tool approach. Leave space for displaced material.
- In a rotor's swept path, sink only the interfering heads into the stationary part. Include head height variation, screw tips, washers, board components, runout, play and flex. Check the remaining floor and tool access. Solve the same interface on all motors that use it.

### Calibrate by function

| Interface | Dimension to control | Accept after printing and cooling |
|---|---|---|
| Clearance fastener or long rod | Actual largest shank or thread diameter, full path and stack misalignment | Passes through by hand without turning, drilling or forcing the stack |
| Hex pocket or standoff | Across flats, corners, height, entry and screw exit | Seats fully by hand and cannot spin when held as intended |
| Free spacer on a shaft | Minimum bore, face flatness and finished length | Slides on the actual shaft without binding and leaves the intended race or pulley free |
| Bearing seat or precision pin | Specific fit, roundness, shoulder depth, coaxiality and retention | Seats as intended, stays located and allows the required motion without play or drag |
| Printed pilot, thread or heat-set insert | Specified pilot and depth, local wall and finish process | Installs without breakthrough or splitting and resists the required pull and torque |

Keep physical hardware size, nominal CAD opening, slicer compensation and measured print separate. For a round clearance bore, diametral allowance is bore diameter minus hardware diameter. A centered radial gap is half that. Compare hex flats with flats. Check the corner envelope separately. Avoid applying a slicer offset twice.

For a bad fit, identify where binding begins. A first-layer lip, sagged roof, rough seam, pinched exit and a misaligned second plate need different fixes. Print a small labeled coupon using the production orientation, wall count, hole depth, bridge, first layer, nozzle, material and relevant post-processing. Include the actual stack or a representative section when depth matters. Record the successful size and test the tightest full part. Change only the affected fit family.

## Load, mass and stiffness

- Sketch a free-body diagram through each support. Include the hardware, cabling, other actuators, end tooling, payload and their actual centers of mass. Keep empty-arm demand, tool allowance and usable payload separate. Check the worst lever arm, external pulls, acceleration, braking or impact when applicable. Distinguish continuous from transient torque and account for transmission losses.
- Track both strength and displacement. A part can survive and still miss its accuracy target. Include backlash, bearing play, clamp slip, cable compliance, creep and thermal changes. Account for competing directions and asymmetric loads. Check both ends of a linkage before assigning different materials.
- Where a plate joins a tube clamp, extend the saddle up alongside the plate. Carry the load into stock tubes or sections with broad overlap, adequate edge distance, clamp travel and crush protection. Prefer separable clamp halves over flexing a stiff printed shell. Include the compressed thickness of liners. Avoid assuming a friction value, adhesive bond or drilled composite tube will solve slip.
- Spread ties across the height of opposed plates. A high and low connection can resist racking that multiple ties clustered at one edge leave free. Consider a connected spacer block, a printable web, or a cross brace. Extend pivot support along the link until its swept clearance becomes limiting. Tie the frame to the structure actually resisting lift or twist.
- Retain loaded bearings against separation. Support the intended race with a shoulder, cap, spacer or keeper. Avoid rubbing seals or clamping both races together. Check pin bending and load transfer if narrowing a bearing span. Do not assume a snug fit alone resists plate flex or pullout.
- Use reinforcement only where it crosses the likely failure plane or provides a real alternate load path. Consider through-bolts, load-spreading washers and compression sleeves where sustained preload could crush plastic. Check stack tolerances, net section loss, weight and assembly access. Compare with the unperforated version. Remove reinforcement that adds holes with little benefit.
- Compare sliced part mass separately from brim, purge and support waste. For moving mass, rank savings by moment arm. In a static gravity comparison, saved torque magnitude for one removed mass is approximately mass removed × gravity × horizontal lever arm about the relevant axis. Recompute the actual axis moment when geometry or mass distribution changes. Include added steel.
- Compare candidates against the same loads, boundary conditions, print directions and deflection budget. Record what the model omits. Prioritize limited higher-performance filament by failure consequence and evidence for that material, print direction and temperature. Specifying a filled filament or adding bolts does not qualify a design for load.

## Motion, adjustment and routing

- Model endpoints, intermediate poses, sign reversals and worst combinations of travel. Include nearby parts, work surface, guards, connectors, adjustment hardware and their insertion paths. Refine the sweep near the smallest gaps. Report the sampled range and exclusions. A handful of poses cannot establish continuous clearance.
- For cord drives, trace the actual centerline through tangent spans, changing wrap arcs, guides and terminations. Compare payout and take-up at both extremes and through reversal. Track individual strand lengths and their sum. Account for changing winding radius, layer buildup, minimum wraps, crossover, bend radius, wear, creep and pretension. Separate geometric length change from material stretch. Verify traction or use a positive termination for slick cord.
- Rehearse tensioning with the block **installed**. Allow for the actual cord tip and fraying. Round the entry and open the tightest bend without losing stopper retention. Feed the real end, pull slack through, hold tension, secure the tail and remove the tool. Leave access for fingers or a removable fork, including the withdrawal path. Measure usable take-up after knot seating, installation slack, stops and minimum thread engagement. Reserve adjustment for stretch. A pre-tied knot that consumes the available stroke defeats the adjuster.
- Route power and sensitive signals separately where practical. Include the thickest bundle, terminations, plug insertion and removal, boots, bend radius, strain relief, service loop and moving slack. Check both travel limits for pinch, twist, rubbing or pulling on a board. Verify wires can actually exit the stator before placing spokes, ribs or collars. Leave access to unplug them without pulling the wires.
- Keep continuous protection where side contact with a rotor is possible. Open the stationary structure for airflow across motor and controller where guarding allows. Check heat exposure of nearby polymer under the intended duty cycle. Standoffs can replace an enclosing wall when stiffness and contact protection remain adequate.

## Sensors and precision fixtures

Provide positive retention and anti-rotation. A recess locates a PCB but may let it fall out. Use a removable keeper or bars with controlled stops. Contact only supported mounting lands around the intended holes. Leave the back components, ports and solder joints clear. Verify installation without board bending or forced fits and check for rocking and vibration after assembly.

For a magnetic sensor, identify the actual target, sensing face, gap datum and allowed eccentricity. Check the complete clearance stack before moving the reader closer. Where a factory magnet is already the target, do not add a competing magnet. For compliant transmissions, measure at the output if the goal is to detect slip or stretch. Keep accuracy, repeatability and resolution distinct.

For calibrated accessories, reference the correct fixed or rotating body, lock the pose independently of a loose hinge and add a witness mark. Before designing the bracket, compare feasible positions against the actual task. For cameras, check the real field of view, resolution at the target, focus, occlusion, glare, shadows, cable pull and table clearance across poses. Retest from the final optical center after changing tilt. State the coordinate frame and test for drift after movement.


## Transfer these checks to other builds

- **Electronics enclosure.** If a screw can reach a captive nut but the lid blocks the nut's insertion slot, show the assembly order with the nut installed first. Check it stays seated while the lid goes on. Try plugging in the largest molded connector before and after closing the lid. A wire-sized hole may force a split cover or an open edge slot.
- **Adjustable shelf bracket.** If the arm meets its wall plate at a thin neck, draw a section through the first mounting hole. Extend the web into the span between mounting points, then check tool swing, print orientation and deflection. If a through-rod holds a pair of brackets, allow room for both wrenches even against the wall.
