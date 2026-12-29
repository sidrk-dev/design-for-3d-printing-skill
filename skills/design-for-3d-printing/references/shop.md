# Shop defaults and calibration examples

Use these only for matching equipment or as examples of how to record a fit. Check what is installed now. Do not carry forward a past spool, time budget, color assignment, part status or payload target.

## User preferences

- Work with inexpensive off-the-shelf hardware, existing tools and a small number of standard lengths. Basic cutting and drilling have been available. Do not assume custom machining, a rotary tool, miniature fasteners or exotic metals. Prefer mechanical clamps on stock tubes and preserve their length when practical. Count the real steel hardware in mass estimates.
- Keep black and white assignments deliberate and consistent with the requested appearance. Confirm the current mapping from the job. Preserve the intended material even if a previous part was prototyped in another filament.
- For similar functional prints, begin with the proven profile, robust walls and skins, and at least 30% infill unless the current design or user specifies otherwise. Cubic and gyroid have both been used. Compare slicer results before removing material. More perimeters can defeat lightening cutouts. For this user's beds, default to an outer brim on every part. Check that the slicer actually produced it.
- Reserve limited specialty filament for the parts that benefit most. Consider temperature, creep under preload, layer direction, fit after conditioning and the consequence of failure. Keep a prototype material substitution visible. Never infer a load rating from a successful print.

## Previous setups

| Machine | Last known nozzle | Scheduling preference |
|---|---|---|
| Bambu Lab P1S | 0.4 mm | Favor for small parts, spacers and suitable larger PLA+ jobs that fit with brims and machine exclusions. Check the selected plate and startup line. |
| Elegoo Neptune 4 Max | 0.4 mm | Large parts only by default. Small spacers have detached. Check direct bed contact and the usable heated area even for large parts. |
| Sovol SV06 | 0.6 mm | Previously used for PET-CF and PLA+. Verify the actual nozzle, abrasion compatibility and filament profile. Tune overhang cooling locally. |

Previous jobs used a 5 mm outer brim, a 7 mm spacer brim or nine walls on a deck. Choose each setting for the current geometry. Respect the chosen slicer. Supply an editable layout where the user wants to slice it, and machine-specific output where they request a finished job.

## Lessons from the fit bench

- A 9.0 mm across-flats pocket held one locknut on a coupon. Later deep production pockets were too tight. Actual measured flats on the later nut and standoff were 8.59 mm and 6.30 mm respectively. Those are hardware dimensions. Repeat the real depth and roof before choosing clearance.
- A 608 bearing seated snugly by hand without wobble in a 22.30 mm CAD test bore. Treat that as one result for a seating fit. It says nothing about retention under load.
- Three P1S spacer samples with 8.60 mm CAD bores slid over the user's 8 mm steel rod. That clearance was for loose spacers. Keep precision pivot, pin, bearing, threaded and insert fits independent.
- A seated adjuster could take up tension in CAD but lost the stroke needed to tie a knot outside its pocket. Test the full hand operation with the real cord before freezing a family of similar parts.

When recording a new result, save the part revision, mating hardware measurements, CAD dimension and fit type, printer, material, nozzle, orientation, relevant settings, post-process, cooled fit and whether the assembly was actually loaded. Prefer later evidence from the same feature and setup.
