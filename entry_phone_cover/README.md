# Entry phone cover

Two magnetic panels hide the exposed cable and cover the full width of the
trim. A short return hides the uneven edge on the door side. The box lid
stays accessible, and both panels pull straight off independently.

| Installed front | Rear magnet pockets |
| --- | --- |
| ![Front, with the junction-box opening on the left](preview.png) | ![Rear, with two magnet pockets per panel](rear.png) |

## Fit and mount

- The cover is **105.3 × 217 × 10.1 mm** assembled, before the wall plates.
  With **2.1 mm** plates, it sits about **12.2 mm** proud of the wall and leaves
  about **9.8 mm** behind the face.
- The right edge covers the **11 mm** gap from the box, the **40 mm** trim
  and **4 mm** beyond it. The right return extends **5.3 mm** behind the face
  into the recessed jamb.
- The box bottom is estimated to sit **15 mm** above the bottom of the cut.
  The cover overlaps the cut by **14 mm** above and **5 mm** below.
- Dry-fit both panels. Check that the right return passes beside the trim,
  the conduit and relaxed cable clear the back, the four pads land on flat
  wall, and the lid and door open freely.
- Fit two **6 × 2 mm disc magnets** per panel. The pockets are **Ø6.15 × 2.1 mm**.
  Check the fit after printing. If the discs sit loose, secure them with a small
  dab of epoxy inside the pockets.
- Use four flat, magnetic steel strike plates with countersunk screws. Test
  that a plate grips the panel and resists sliding before drilling. Use the
  panel to mark the plate positions, and keep screws clear of the cable route.
- Leave the box and its 3M tape in place. Keep the cable slack behind the panels.

## Print and edit

- [Print 3MF](entry_phone_cover_fit.3mf): both parts face-down on one 169 ×
  141 mm layout. [Upper STL](upper.stl) · [Lower STL](lower.stl).
- PLA, 0.4 mm nozzle, 0.20 mm layers, 3 walls, supports off.
  Sliced successfully on one A1 mini plate. Physical fit and magnetic hold are untested.
- [SolidCraft design](entry_phone_cover.sc): adjust the favourite parameters
  after measuring. [Build script](build.json) rebuilds the nominal design with
  `solidcraft-cli run build.json --save entry_phone_cover.sc`.
