# Spherical-middle bonbon ornament

- Body: 68 mm high, 46.0 mm maximum diameter.
- Neck outside diameter: 18 mm.
- Cap: 19.2 mm maximum diameter × 10.5 mm high.
- Glue base: 0.7 mm thick, with 0.2–0.6 mm radial overhang beyond the rim.
- Crown: 2.2 mm high with 32 facets aligned to the body pleats.
- Hanging eye: 8 mm wide × 2.4 mm thick.

Print the body and cap as separate jobs.

## Vase body

- X2D with 0.4 mm nozzle.
- Spiral Vase enabled.
- 0.16 mm layer height.
- 0.52 mm outer-wall line width.
- 5 bottom layers.
- 0 top layers.
- 0% infill.
- Supports off.
- Outer-wall speed: 30–40 mm/s.
- Overhang speed: 15–25 mm/s.
- Fan: 100% for PLA.
- Use the exported orientation.

The CAD body is intentionally solid. Spiral Vase mode and zero top layers create the opening beneath the cap. Confirm the opening in Bambu Studio's sliced layer preview.

## Hanger cap

- Spiral Vase disabled.
- 0.16–0.20 mm layers.
- 3 walls.
- 100% infill. The cap is tiny and intended to be solid.
- Supports off.
- Print with the flat cap underside on the build plate.

The editable design exposes `crown_base_h`, `crown_h`, and `thin_eye_t`.

Apply a small amount of super glue to the body rim, then centre the cap and align its facets with the body pleats. The cap has no plug or press fit, so it does not stress segment 14. The diamond cord opening, sloped eye, and shallow crown print without supports.

## Verification

- **Verified:** Two closed bodies, expected bounds and volume, fully constrained sketches.
- **Verified:** The central profile follows sampled sphere radii.
- **Verified:** Segments 0–14 are unchanged and no neck was added.
- **Verified:** The scalloped glue base extends 0.2–0.6 mm beyond the nominal 18 mm rim.
- **Verified:** The cap is flat-bottomed, follows the body’s 32 radial facets, and has a support-free diamond opening.
- **Inferred:** Body transitions remain suitable for support-free vase printing.
- **Unverified:** Glue strength and final print quality require a test print.
