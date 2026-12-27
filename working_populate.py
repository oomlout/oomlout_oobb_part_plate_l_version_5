"""Validate L plate taxonomy, roles and fabrication facts before population."""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent
FAMILIES = ("standard", "flat", "upright", "increment", "full_arc")
TITLES = dict(standard="Right-angle L plate", flat="Flat angled plate", upright="Upright bracket",
              increment="Indexed angle base", full_arc="Slotted angle base")


def title(part):
    family = part["fabrication"]["family"]
    size = f"{part['width']} x {part['height']}"
    if "angle_max" in part:
        size = f"{part['width']} positions"
        angle = f", {part['angle_max']} degree sweep"
    else:
        angle = f", {part.get('angle', 90)} degrees"
    return f"{TITLES[family]} {size}{angle}, {part['thickness']} mm"


def definition(path):
    from working_oomp_populate import apply_plate_details
    data = yaml.safe_load(path.read_bytes())
    w, h, t = (data[k] for k in ("width", "height", "thickness"))
    if not all(type(n) is int and n > 0 for n in (w, h, t)) or w < 3 or t not in (3, 15):
        raise ValueError(f"Check OOBB lengths and thickness in {path}")
    family = data["fabrication"]["family"]
    if family not in FAMILIES or data["fabrication"]["cut_stock"] or data["fabrication"]["assembly"]:
        raise ValueError(f"Expected a standalone L plate in {path}")
    if data["units"] != dict(width="OOBB", height="OOBB", thickness="mm", angle="degrees", radius="mm"):
        raise ValueError(f"Unexpected units in {path}")
    if data.get("part_name") != ("plate_bracket_l" if family == "upright" else "plate_l"):
        raise ValueError(f"Wrong CAD recipe for {path}")
    optional = set(data) & {"angle_max", "arc_style", "arc_radius", "angle", "bracket_style", "corner_radius"}
    if family in ("increment", "full_arc"):
        valid = (optional == {"angle_max", "arc_style", "arc_radius"} and h == 1
                 and data["arc_style"] == family and data["angle_max"] in (90, 180)
                 and data["arc_radius"] == (22.5 if w == 3 else 37.5))
    elif family == "standard":
        valid = optional == {"corner_radius"} and h >= 3 and 0 < data["corner_radius"] <= 7
    else:
        valid = (optional in ({"bracket_style"}, {"bracket_style", "angle"}) and h >= 3
                 and data["bracket_style"] == family and t == (15 if family == "upright" else 3)
                 and data.get("angle", 90) in (30, 45, 60, 90, 120, 135, 150)
                 and (family == "upright" or "angle" in data))
    if not valid or "oobb_details" in data:
        raise ValueError(f"Check variant parameters in {path}")
    pieces = data.pop("printed_pieces")
    if len(pieces) != 1 or pieces[0] != dict(index=1, role="plate", slot=1, plate=1, quantity=1, source="3dpr"):
        raise ValueError(f"Expected one indexed print in {path}")
    taxonomy = {key: data.pop(key) for key in list(data) if key.startswith("taxonomy_")}
    apply_plate_details(data)
    derived = {key: val for key, val in data.items() if key.startswith("taxonomy_")}
    if taxonomy != derived or "_".join(derived.values()) != path.parent.name:
        raise ValueError(f"Taxonomy mismatch in {path}")
    pieces[0]["name"] = title(data)
    data["oobb_details"]["printed_pieces"] = pieces
    if family == "standard":
        data["oobb_details"]["corner_radius"] = data["corner_radius"]
    return data


def definitions(**kwargs):
    root = Path(kwargs.get("root", ROOT))
    selected = kwargs.get("filter", "")
    parts = []
    for path in sorted((root/"config/part_details").glob("*/working.yaml")):
        if selected in path.parent.name:
            parts.append(definition(path))
    if not parts:
        raise ValueError(f"No plate record matches {selected!r}")
    return parts


if __name__ == "__main__":
    from working_oomp_populate import main
    main()
