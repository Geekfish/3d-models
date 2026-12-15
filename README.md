# 3D Model Repo

A collection of my CAD models and scripts for 3D printing — mostly parametric
[OpenSCAD](https://openscad.org/) designs.

## Models

- [**Patio Door Handle**](patio_door_handle/) — a low-profile replacement handle
  for a sliding patio door.

- [**Elevator Door Slider / Hinge**](elevator_door_slider/) — replacement part.

- [**Spherical Bonbon Ornament**](bonbon_ornament/) — vase-mode ornament with a separate faceted hanger cap.

- [**Dowel Brackets**](dowel_bracket/): open-frame wall brackets for a 14.1 mm
  dowel and lightweight fabric.

- [**Microfiber Cloth Station**](microfiber_cloth_station/): a fresh-cloth
  dispenser with a stackable used-cloth bin and rounded, fluted walls.

- [**Entry Phone Cover**](entry_phone_cover/): removable panels that hide
  exposed cable and damaged door trim around a junction box.

## Recommended tools

- [**Image Dimension Annotator**](https://imgda.org/): mark two points on a
  reference photo and label the line with a dimension you already know.

## SolidCraft skills

Run `npx skills install -a opencode` from the repo root to restore the locked
editing and checking skills. The 3D-printing skill is included in
[`.opencode/skills/`](.opencode/skills/) with a fix for its upstream YAML.

Run `npx skills check` regularly from the repo root, for example when starting
a new model. If updates are available, run
`npx skills update -p solidcraft-editing solidcraft-checking`, then review and
commit the changes to [`skills-lock.json`](skills-lock.json).
See [TODO.md](TODO.md) for switching the patched 3D-printing skill to the lock file.

## License

The models and scripts are licensed under **CC BY-SA 4.0**
(Attribution–ShareAlike). See [`LICENSE`](LICENSE) for details.
The included SolidCraft skill has
[separate licence terms](.opencode/skills/solidcraft-3d-print-dfm/NOTICE).
