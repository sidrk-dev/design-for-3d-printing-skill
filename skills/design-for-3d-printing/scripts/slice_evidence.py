#!/usr/bin/env python3
"""Read slicer annotations only. Never extract, modify, send or execute a job."""
import argparse
import io
import json
import math
from pathlib import Path
import re
import sys
import zipfile

ROLE = re.compile(rb"^;\s*(?:TYPE|FEATURE)\s*:\s*(.+)", re.I)
HEIGHT = re.compile(rb"^;\s*(?:Z_HEIGHT|Z|LAYER_Z)\s*:\s*([-+]?\d*\.?\d+)", re.I)
ESTIMATE = re.compile(
    rb"^;\s*(?:model printing time|total estimated time|estimated printing time"
    rb"|total filament weight|filament used \[g\]|total filament used \[g\])", re.I
)


def category(role):
    name = role.lower()
    if "support" in name or "raft" in name:
        return "support_or_raft"
    if "bridge" in name or "bridging" in name:
        return "bridge"
    if "overhang" in name:
        return "overhang"
    if "brim" in name and "skirt" in name:
        return "skirt_or_brim"
    if "brim" in name:
        return "brim"
    if "skirt" in name:
        return "skirt"
    return None


def inspect(stream, source):
    z = None
    roles = set()
    features = {}
    estimates = []
    line_no = 0
    has_motion = False
    while True:
        line = stream.readline(1024 * 1024 + 1)
        if not line:
            break
        line_no += 1
        if len(line) > 1024 * 1024 or b"\0" in line or line.startswith(b"GCDE"):
            raise ValueError(f"{source} requires plain text G-code with ordinary line lengths")
        line = line.strip()
        if not line.startswith(b";"):
            if not has_motion and line.startswith((b"G0 ", b"G1 ", b"G2 ", b"G3 ")):
                has_motion = True
            continue
        match = HEIGHT.match(line)
        if match:
            v = float(match[1])
            z = v if math.isfinite(v) else None
            continue
        match = ROLE.match(line)
        if not match:
            if ESTIMATE.match(line) and len(estimates) < 8:
                estimates.append(line[1:301].decode("utf-8", "replace").strip())
            continue
        role = match[1][:120].decode("utf-8", "replace").strip()
        roles.add(role)
        kind = category(role)
        if not kind:
            continue
        record = features.setdefault(role, dict(category=kind, first_line=line_no,
                                                markers=0, min_z_mm=None, max_z_mm=None))
        record["markers"] += 1
        if z is not None:
            for k, fn in (("min_z_mm", min), ("max_z_mm", max)):
                record[k] = z if record[k] is None else fn(record[k], z)
    if not has_motion:
        raise ValueError(f"No recognizable G-code moves in {source}")
    if not roles:
        status = "unknown, no feature labels"
    elif any(v["category"] == "support_or_raft" for v in features.values()):
        status = "support or raft labels present"
    else:
        status = "no support or raft labels found, verify in slicer"
    return dict(source=source, support_screen=status, feature_labels=sorted(roles),
                areas_to_inspect=features, slicer_estimates=estimates)


def scan(path):
    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as archive:
            jobs = [entry for entry in archive.infolist()
                    if entry.filename.lower().endswith((".gcode", ".gco"))]
            if not jobs:
                raise ValueError(f"No embedded text G-code in {path.name}. Slice or export text first.")
            for job in jobs:
                with io.BufferedReader(archive.open(job), buffer_size=128 * 1024) as stream:
                    yield inspect(stream, f"{path.name}/{job.filename}")
    else:
        with path.open("rb") as stream:
            yield inspect(stream, path.name)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("jobs", type=Path, nargs="+", help="Text G-code or sliced 3MF")
    args = parser.parse_args()
    try:
        plates = [plate for path in args.jobs for plate in scan(path)]
    except (OSError, ValueError, RuntimeError, zipfile.BadZipFile) as e:
        print(f"Cannot inspect slice. {e}", file=sys.stderr)
        return 2
    print(json.dumps(dict(scope="Feature comments only. Verify actual paths, clearances and "
                                "individual brims in the slicer. No print approval implied.",
                          plates=plates), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
