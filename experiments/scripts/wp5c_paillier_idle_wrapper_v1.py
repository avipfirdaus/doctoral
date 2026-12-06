#!/usr/bin/env python3
"""
wp5c_paillier_idle_wrapper_v1.py — WP5c (2026-12-07): run the ACCEPTED Paillier scripts unchanged, pointed at the BFV run of
the same idle session instead of the 2026-12-06 BFV v4 run (coordinator decision 2026-12-07: cross-check Paillier <-> the new
idle BFV run, record the choice).

Why a wrapper: wp4b_paillier_final.py hard-codes BFV_V4_JSON and wp4b_paillier_report_v2.py hard-codes BFV_TRANSCRIPT (path
constants only). Editing them would change the canonical scripts' sha256. This wrapper imports each script from its own file
(so __file__, REPO and script_sha256 stay those of the canonical script), replaces ONLY the named path constant(s), and calls
its main(). No other code is touched. For the report it can also replace the fixed sentence in machine_comparison["note"]
(written for two runs on different days) by a sentence that states the WP5c conditions; every number in that block is still
computed by the canonical code from the two JSONs.

A provenance sidecar <out>/wp5c_wrapper_<mode>.json records: wrapper sha256, target script + sha256, the constants before and
after, the note override, argv, start/end time.

Usage (repo root):
  OMP_NUM_THREADS=1 ~/.venvs/doctoral-paillier/bin/python -I experiments/scripts/wp5c_paillier_idle_wrapper_v1.py run \
      --bfv-json <idle BFV v4 JSON> --sidecar-dir <out dir> -- --data-label SYNTHETIC_spikein_REAL_bg --tiers JPT EAS ALL --out-dir <out dir>
  python3 -I experiments/scripts/wp5c_paillier_idle_wrapper_v1.py report \
      --bfv-transcript <idle BFV transcript .txt> --sidecar-dir <out dir> --note "<text>" -- --v1-json <out dir>/<stem>_v1_<date>.json
"""
import argparse
import hashlib
import importlib.util
import json
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
TARGETS = {"run": "experiments/scripts/wp4b_paillier_final.py", "report": "experiments/scripts/wp4b_paillier_report_v2.py"}


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load(rel):
    path = REPO / rel
    spec = importlib.util.spec_from_file_location(Path(rel).stem, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


def main():
    argv = sys.argv[1:]
    if "--" not in argv:
        raise SystemExit("usage: ... {run|report} [wrapper options] -- <target script arguments>")
    cut = argv.index("--")
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=sorted(TARGETS))
    ap.add_argument("--bfv-json", help="run: replaces BFV_V4_JSON (repo-relative)")
    ap.add_argument("--bfv-transcript", help="report: replaces BFV_TRANSCRIPT (repo-relative)")
    ap.add_argument("--note", help="report: replaces machine_comparison['note']")
    ap.add_argument("--sidecar-dir", required=True)
    w = ap.parse_args(argv[:cut])
    target_args = argv[cut + 1:]
    rel = TARGETS[w.mode]
    mod = load(rel)
    before, after = {}, {}
    if w.mode == "run":
        if not w.bfv_json or not (REPO / w.bfv_json).is_file():
            raise SystemExit("run needs an existing --bfv-json")
        before["BFV_V4_JSON"] = mod.BFV_V4_JSON
        mod.BFV_V4_JSON = w.bfv_json
        after["BFV_V4_JSON"] = mod.BFV_V4_JSON
    else:
        if not w.bfv_transcript or not (REPO / w.bfv_transcript).is_file():
            raise SystemExit("report needs an existing --bfv-transcript")
        before["BFV_TRANSCRIPT"] = mod.BFV_TRANSCRIPT
        mod.BFV_TRANSCRIPT = w.bfv_transcript
        after["BFV_TRANSCRIPT"] = mod.BFV_TRANSCRIPT
        if w.note:
            orig = mod.machine_compare

            def machine_compare(js, bfv):
                out = orig(js, bfv)
                out["note_template_2026_12_06"] = out["note"]
                out["note"] = w.note
                return out
            mod.machine_compare = machine_compare
    side = Path(w.sidecar_dir) if Path(w.sidecar_dir).is_absolute() else REPO / w.sidecar_dir
    side.mkdir(parents=True, exist_ok=True)
    prov = {"task": "WP5c", "wrapper": str(Path(__file__).resolve().relative_to(REPO)),
            "wrapper_sha256": sha256(Path(__file__).resolve()), "target": rel, "target_sha256": sha256(REPO / rel),
            "constants_before": before, "constants_after": after, "note_override": w.note,
            "target_argv": target_args, "started": time.strftime("%Y-%m-%dT%H:%M:%S%z")}
    sys.argv = [str(REPO / rel)] + target_args
    rc = mod.main()
    prov["ended"] = time.strftime("%Y-%m-%dT%H:%M:%S%z")
    prov["target_return"] = rc
    (side / f"wp5c_wrapper_{w.mode}.json").write_text(json.dumps(prov, indent=1, ensure_ascii=False) + "\n")
    return rc or 0


if __name__ == "__main__":
    sys.exit(main())
