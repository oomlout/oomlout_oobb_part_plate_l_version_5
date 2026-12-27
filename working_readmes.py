"""Publish design selection, mounting notes and reproducible build commands."""
from collections import defaultdict
from pathlib import Path
import json

from working_populate import FAMILIES, TITLES, title


def mounting(part):
    family = part["fabrication"]["family"]
    if family in ("increment", "full_arc"):
        end = part["angle_max"] - 15
        feature = (f"Choose one of {end//15} locking holes from 15° to {end}° in 15° steps."
                   if family == "increment" else f"The slot runs continuously from 15° to {end}°.")
        return (f"{feature} The M6 pivot is at the centre of the sweep. The M3 locking position is "
                f"{part['arc_radius']:g} mm from the pivot. A mating arm and fasteners are separate.")
    angle = part.get("angle", 90)
    if family == "upright":
        return (f"The second flange rises out of the base plane at {angle}°. The arms are "
                f"{15*part['width']-1} and {15*part['height']-1} mm nominally. "
                "Use the supplied print orientation and check supports in the slicer.")
    if family == "flat":
        return f"Both arms lie in the same plane at {angle}°. Select this version for a flat joint."
    return (f"A flat right-angle plate on the 15 mm OOBB grid. Both legs have "
            f"{part['corner_radius']:g} mm corner radii. Thickness is {part['thickness']} mm.")


def piece_links(folder, part, page, relative):
    piece, = json.loads((folder/"pieces.json").read_bytes())
    leaf = folder / piece["folder"]
    config = folder.parents[1]/"config/part_details"/folder.name/"working.yaml"
    label = piece["links"]["a"]
    def link(path):
        return relative(path, page)
    return [f'[<img src="{link(leaf/"3dpr.png")}" alt="{title(part)}" width="180">]({link(leaf)}/)', "",
            f'[{title(part)}]({link(leaf)}/) · Plate 1 · Slot 1 · [Code {label.split("/")[-1]}]({label})', "",
            f'[Print STL]({link(leaf/"3dpr.stl")}) · [OpenSCAD]({link(leaf/"3dpr.scad")}) · '
            f'[Editable dimensions]({link(config)}) · [Build notes]({link(folder/"README_AI.md")}) · '
            f'[Label]({link(folder/"label_oomp.svg")})', ""]


def picker(entries, root):
    lines = ["### Choose a design", "",
             "Width and height count positions on the [15 mm OOBB grid](https://github.com/oomlout/oomlout_oobb_version_5). "
             "Choose a thickness in millimetres to open a design. Each folder contains one printable component.", ""]
    for family in FAMILIES:
        groups = defaultdict(list)
        for folder, part in entries:
            if part["fabrication"]["family"] != family:
                continue
            key = (part["width"], part["height"], part.get("angle_max", part.get("angle", 90)))
            groups[key].append((part["thickness"], folder))
        if not groups:
            continue
        count = sum(len(group) for group in groups.values())
        sample = next(iter(groups.values()))[0][1].relative_to(root).as_posix()
        adjustable = family in ("increment", "full_arc")
        middle = "Locking range" if adjustable else "Angle"
        lines += ["<details>", f"<summary>{TITLES[family]} ({count})</summary>", "",
                  f'[<img src="{sample}/part_1/3dpr.png" alt="{TITLES[family]}" width="150">]({sample}/)', "",
                  f"| Grid | {middle} | Thickness (mm) |", "| --- | --- | --- |"]
        for w, h, angle in sorted(groups):
            values = sorted(groups[w,h,angle])
            choices = " · ".join(f"[{d}]({f.relative_to(root).as_posix()}/)" for d, f in values)
            label = f"15°–{angle-15}°" if adjustable else f"{angle}°"
            lines.append(f"| {w} × {h} | {label} | {choices} |")
        lines.extend(["", "</details>", ""])
    return lines


def notes(entries, root):
    lines = ["# L plate catalogue regeneration", "",
             "Use one [source record](config/part_details/) per full taxonomy ID. Grid counts, thickness, angle and arc style select the geometry. "
             "See the [build setup](CATALOGUE_BUILD.md) for dependencies.", "",
             "Populate validates each record before writing parts_source. The working_oomp stage creates the full ID folder and label. "
             "OpenSCAD produces each single-piece STL. The shared studio sheet supplies the indexed thumbnail. "
             "The print project retains the established P1S placement checks and can rotate long parts on the bed.", "",
             "~~~powershell", "python action_make_all.py --slice", "python working_verify.py --require-slice --scad",
             "python -m unittest discover -s tests", "~~~", "",
             "Standard L plates retain the published 5 mm corner radius. Seven upright variants have a 0.001 mm hole shift "
             "to avoid coincident edges. Check the actual mesh before changing either setting. No stock cutting or assembly is required for these individual components.", ""]
    (root/"README_AI.md").write_text("\n".join(lines), encoding="utf-8")
    for folder, part in entries:
        lines = [f"# {title(part)}", "", mounting(part), "",
                 f"[Source record](../../config/part_details/{folder.name}/working.yaml) · [Build guide](../../README_AI.md) · [Indexed print](part_1/)", "",
                 "~~~powershell", f"python action_make_all.py --filter {folder.name} --slice", "~~~", "",
                 "Compare the [editable CAD](3dpr.scad), [print mesh](3dpr.stl) and [slicer report](plates.yaml). "
                 "Run the full build after changing geometry to update the combined projects.", "",
                 part["fabrication"]["open_checks"], ""]
        (folder/"README_AI.md").write_text("\n".join(lines), encoding="utf-8")


def main(**kwargs):
    from catalogue import navigation
    navigation(part_filter=kwargs.get("filter", ""))


if __name__ == "__main__":
    main()
