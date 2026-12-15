"""Check fit edits in one SolidCraft session. Run with python3 test_design.py."""

import json
import shutil
import subprocess
import tempfile
import unittest
from math import pi
from pathlib import Path


DESIGN = Path(__file__).with_name("entry_phone_cover.sc")
CLI = shutil.which("solidcraft-cli") or "/Applications/SolidCraft.app/Contents/MacOS/solidcraft-cli"
RANGES = {
    "gap_height": (185, 198, 210),
    "trim_to_box": (7, 11, 16),
    "trim_width": (35, 40, 45),
    "jamb_overlap": (3, 4, 6),
    "jamb_back_gap": (1.6, 2.4, 4),
    "box_bottom_inset": (10, 15, 25),
    "box_width": (48, 52.26, 56),
    "box_height": (72, 76.54, 82),
    "cover_depth": (10, 10.1, 20),
    "box_clearance": (1.5, 2, 3),
    "trim_overlap": (3, 14, 18),
    "bottom_overlap": (4, 5, 9),
    "face_thickness": (2, 2.4, 3.2),
    "left_inset": (1, 2, 4),
    "seam": (0.3, 0.4, 0.8),
    "pad_width": (10, 12, 12),
    "pad_length": (20, 24, 24),
    "magnet_bore": (5.9, 6.15, 6.5),
    "magnet_seat_depth": (1.9, 2.1, 2.5),
}


def expected_bodies(p):
    left = p["left_inset"]
    right = p["box_width"] + p["trim_to_box"] + p["trim_width"] + p["jamb_overlap"]
    top = -p["trim_overlap"]
    bottom = p["gap_height"] + p["bottom_overlap"]
    box_bottom = p["gap_height"] - p["box_bottom_inset"]
    split = box_bottom - p["box_height"] - p["box_clearance"]
    lower_top = split + p["seam"]
    notch_bottom = box_bottom + p["box_clearance"]
    notch_right = p["box_width"] + p["box_clearance"]
    depth = p["cover_depth"]
    thickness = p["face_thickness"]
    width = right - left
    upper_height = split - top
    lower_height = bottom - lower_top

    pocket_area = pi * (p["magnet_bore"] / 2) ** 2
    pad_volume = 2 * (
        p["pad_width"] * p["pad_length"] * (depth - thickness)
        - pocket_area * p["magnet_seat_depth"]
    )
    return_volume = 1.6 * (upper_height - 4) * (depth - thickness)
    jamb_return_area = 1.6 * (depth - thickness - p["jamb_back_gap"])
    upper_face_volume = width * upper_height * thickness
    notch_area = (notch_right - left) * (notch_bottom - lower_top)
    lower_face_volume = (width * lower_height - notch_area) * thickness

    def bevel_volume(edge_length):
        bevel = 0.4
        # The removed wedges overlap at the two mitred corners.
        return edge_length * bevel**2 / 2 - 2 * bevel**3 / 3

    return {
        "Upper cover": (
            (left, top, 0), (right, split, depth),
            upper_face_volume + pad_volume + return_volume + jamb_return_area * upper_height
            - bevel_volume(width + 2 * upper_height),
        ),
        "Lower cover": (
            (left, lower_top, 0), (right, bottom, depth),
            lower_face_volume + pad_volume + jamb_return_area * lower_height
            - bevel_volume(width + lower_height + bottom - notch_bottom),
        ),
    }


class CoverTest(unittest.TestCase):
    def test_parameter_walk(self):
        commands, checkpoints = [], []
        current = {name: default for name, (_, default, _) in RANGES.items()}

        def inspect(label):
            checkpoints.append((label, len(commands), current.copy()))
            commands.append({"command": "document.inspect", "params": {"measure": True}})

        inspect("saved defaults")
        for name, values in RANGES.items():
            low, default, high = values
            for value in dict.fromkeys((low, high, default)):
                if value != current[name]:
                    commands.append({
                        "command": "parameters.change",
                        "params": {"name": name, "expression": f"{value} mm"},
                    })
                    current[name] = value
                    inspect(f"{name} = {value}")

        with tempfile.TemporaryDirectory() as folder:
            script = Path(folder) / "walk.json"
            script.write_text(json.dumps({"commands": commands}))
            run = subprocess.run(
                [CLI, "run", str(script), "--in", str(DESIGN), "--results"],
                capture_output=True, text=True, check=True,
            )
        results = json.loads(run.stdout)

        for label, index, params in checkpoints:
            with self.subTest(case=label):
                inspection = results[index]
                self.assertEqual(inspection["sketches"], [])
                for feature in inspection["timeline"]:
                    self.assertFalse(feature.get("error"), feature)
                    self.assertFalse(feature.get("warning"), feature)
                bodies = {body["name"]: body for body in inspection["bodies"]}
                expected = expected_bodies(params)
                self.assertEqual(bodies.keys(), expected.keys())
                for name, (minimum, maximum, volume) in expected.items():
                    body = bodies[name]
                    self.assertTrue(body["closed"], name)
                    self.assertAlmostEqual(body["volume_mm3"], volume, delta=0.05)
                    for bound, point in (("min", minimum), ("max", maximum)):
                        for actual, wanted in zip(body["bbox"][bound], point):
                            self.assertAlmostEqual(actual, wanted, delta=0.01)


if __name__ == "__main__":
    unittest.main()
