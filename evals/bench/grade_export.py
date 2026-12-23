#!/usr/bin/env python3
"""Grade exported meshes (STL or 3MF) against a case, for designs made outside
OpenSCAD, such as a Claude 3D Builds artifact.

Put one design's exports in a folder, one file per printable part. Each file is
compiled and measured through an OpenSCAD import(), so it gets the same geometry
checks as a harness run: gate, manifold, build volume, size, bodies, overhangs.
Left out, because they can't apply: checks on the .scad source or on the agent's
behaviour, and "on the plate" (a slicer drops an imported part onto the bed). So
compare scores check by check, not by the total. A plate of several parts in one
file fails the size and body checks: export the parts separately.

  python evals/bench/grade_export.py EXPORT_DIR --case evals/cases/caster-plug [--json out.json]
"""

import argparse
import os
import shutil
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import save_json  # noqa: E402
import grade as grader  # noqa: E402

NOT_FOR_EXPORTS = {"structure_min", "asserts_min", "tool_used", "skill_file_read", "reply_regex", "file_regex",
                   "on_plate"}


def wrapper(names):
    """An OpenSCAD file with one part per mesh, using the part selector scadcheck reads."""
    parts = ["p%d" % i for i in range(1, len(names) + 1)]
    lines = ['part = "%s"; // [%s]' % (parts[0], ", ".join(parts))]
    lines += ['if (part == "%s") import("%s");' % (p, n) for p, n in zip(parts, names)]
    return "\n".join(lines) + "\n", dict(zip(parts, names))


def grade_export(folder, case, timeout=900):
    meshes = sorted(f for f in os.listdir(folder) if f.lower().endswith(".stl"))
    meshes = meshes or sorted(f for f in os.listdir(folder) if f.lower().endswith(".3mf"))
    if not meshes:
        raise SystemExit("no .stl or .3mf in %s" % folder)
    case = dict(case, checks=[c for c in case.get("checks", []) if c["type"] not in NOT_FOR_EXPORTS])
    case.pop("scad_glob", None)
    tmp = tempfile.mkdtemp(prefix="skbench-export-")
    try:
        for f in os.listdir(folder):
            if f.lower().endswith((".stl", ".3mf")):
                shutil.copy(os.path.join(folder, f), tmp)
        text, names = wrapper(meshes)
        with open(os.path.join(tmp, "export.scad"), "w", encoding="utf-8") as fh:
            fh.write(text)
        return grader.grade(tmp, case, timeout=timeout), names
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder")
    ap.add_argument("--case", required=True)
    ap.add_argument("--json", help="also write the full grade here")
    args = ap.parse_args()
    g, names = grade_export(args.folder, grader.load_case(args.case))
    print("%s  %s  score=%.2f (geometry checks only)" % (g["case"], "PASS" if g["pass"] else "FAIL", g["score"]))
    for c in g["checks"]:
        print("  %-4s %-20s %s" % ("ok" if c["ok"] else ("FAIL" if c["must"] else "miss"), c["id"], c["detail"]))
    for p, v in next(iter(g["scads"].values()))["parts"].items():
        m = v["mesh"]
        if m:
            print("  %s: %s mm, %s bodies, overhang>45 %.0f mm2, flat ceiling %.0f mm2, %.0f mm3" % (
                names.get(p, p), "x".join("%.1f" % x for x in m["bbox_size"]), m["shells"],
                m["overhang_45_sloped_mm2"], m["flat_ceiling_mm2"], m["volume_mm3"]))
    if args.json:
        save_json(args.json, g)
    return 0 if g["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
