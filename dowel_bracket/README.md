# Open-frame wall-mounted dowel bracket

Two identical PETG brackets for a 14.1 mm wooden dowel and a light indoor textile. Open-top seats let the dowel lift out without bending the brackets.

**Prototype, not load-rated.** Intended for a lightweight dowel and fabric indoors. Strength, fit and long-term creep need physical testing.

![Open-frame bracket in print orientation](dowel_bracket_open_frame_preview.png)

## Files

- [Open-frame 3MF](dowel_bracket_open_frame.3mf): Bambu Studio project for the X2D, with one bracket and print settings. Duplicate for a pair, then slice.
- [Open-frame STL](dowel_bracket_open_frame.stl): alternative print file, dimensions in millimetres.
- [Open-frame SolidCraft design](dowel_bracket_open_frame.sc): editable dimensions and feature history.
- Original filled-web version retained: [3MF](dowel_bracket.3mf), [STL](dowel_bracket.stl), [SolidCraft](dowel_bracket.sc).

## Dimensions

| Feature | Size |
| --- | --- |
| Dowel diameter | 14.1 mm |
| Seat diameter | 14.7 mm, initial fit allowance |
| Clear gap from wall to bare dowel | 20 mm |
| Dowel centre from wall | 27.05 mm |
| Overall projection × height × width | 39.4 × 77 × 20 mm |
| Mounting plate thickness | 6 mm |
| Front cradle wall | 5 mm before entrance rounding |
| Cradle lip above seat centre | 7 mm |
| Arm-root fillet | 3 mm |
| Top arm thickness | 6 mm |
| Diagonal brace minimum thickness | Approximately 6.45 mm before junction rounding |
| Frame opening depth | Full 20 mm width |
| Screw-hole circular diameter | 4.8 mm |
| Screw-hole vertical spacing | 22 mm |
| Screw centres above mounting-plate bottom | 12 and 34 mm |
| Screw centres across mounting-plate width | 10 mm |

The web is replaced by an open triangular frame. A top arm and diagonal brace connect the mounting plate to the cradle. Rounded opening corners reduce stress concentrations, and a 5 mm curved band supports the seat.

The opening stays completely empty. Infill applies only inside the remaining members. CAD volume is 17.8% lower than the original. Actual filament savings depend on slicing.

Rounded seat entrances reduce sharp contact with the textile. Screw holes have 45° teardrop roofs so they can print horizontally without supports.

## Bambu Studio project settings

- **Printer:** Bambu Lab X2D, main nozzle, assumed stock 0.4 mm nozzle.
- **Material:** dry PETG. Use the matching filament profile.
- **Orientation:** keep the supplied pose. Broad side on the bed, 20 mm tall. Do not stand the wall-mounting plate on the bed. This keeps the main bending load within the layers.
- **Layers:** 0.20 mm.
- **Walls:** 3.
- **Top/bottom:** 5 top layers, 3 bottom layers.
- **Infill:** 15% gyroid.
- **Supports:** off.
- **Brim:** normally unnecessary. Add an outer brim if corners lift.
- **First layer:** use calibrated elephant-foot compensation. Remove any lip that obstructs the seat.

Inspect the sliced preview, especially the screw-hole roofs. The main-nozzle build volume is 256 × 256 × 260 mm, so two brackets fit comfortably.

## Installation and testing

1. Print one bracket first. Check the actual dowel drops into the seat without forcing or spreading the lip. Sand the seat or increase its clearance if needed.
2. Use two approximately 4 mm pan-head screws per bracket, with roughly 9–10 mm outside-diameter washers. Heads remain exposed. Avoid countersunk heads, which can wedge the plastic apart.
3. Choose screws and anchors for the actual wall. Allow for the 6 mm plate and washer when choosing screw length. Tighten only until seated.
4. Mount both brackets level and near the dowel ends. Leave bare wood at the seats. Fabric wrapped around the dowel increases its effective diameter and needs a larger seat.
5. Load gradually, low over a protected surface. Inspect for bending, cracks, loose fixings and changes after several days. A successful short test does not establish a long-term load rating.
6. Shorten the span or add a middle bracket if the dowel sags visibly.

The open tops resist sideways movement, not upward removal. Do not use where children or pets could pull on the textile, or above people or fragile objects. Keep away from heat and strong sunlight.

## Checks

- **Verified in CAD:** one closed body, fully constrained sketches, dimensions and analytic volume of 18,541.15 mm³. The opening removes 4,015.84 mm³ from the original.
- **Verified positions:** seat radius 7.35 mm at 27.05 mm from the wall. Screw axes pass through the plate at the specified centres.
- **Verified parameter rebuild:** a 25 mm wall gap, 24 mm width and 0.8 mm diametral seat allowance rebuilt without errors. Original dimensions restored before export.
- **Verified STL and 3MF:** each has one connected mesh, consistent winding, no boundary edges, non-manifold edges or degenerate triangles. Mesh volumes differ from CAD by approximately 0.0122%. No export warnings.
- **Inferred:** the side-on pose and teardrop roofs should print without supports.
- **Unverified:** sliced toolpaths, real dowel fit, screw fit, strength and creep.

## References

- [FDM design checklist](https://raw.githubusercontent.com/randomonkey05/SolidCraft-Agent-Skills/refs/heads/main/skills/solidcraft-3d-print-dfm/SKILL.md). Its A1 mini bed limit is replaced by the X2D dimensions.
- [Bambu Lab X2D specifications](https://bambulab.com/en/x2d/specs).
