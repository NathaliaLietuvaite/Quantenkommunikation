#!/usr/bin/env python3
"""
pqms_worm_v3/run_stage_c_formal.py

Stage C Formal Verification Runner for PQMS-ODOS-MTSC-WORM-V3:
- Stage C1: SymbiYosys (`sby` + `bitwuzla`) on frozen FALCON V7.0.2 Verilog RTL
  1. FTB_NonInterference
  2. TMR_2of3_FaultMasking
  3. UpperGuard_Q230_Bounds
  4. Canary_FailClosed_Clamp
- Stage C2: Compositional Lean 4 (`lake build` + `#print axioms`)
  1. Q2_30_NoOverflow
  2. GramSchmidt_Orthogonality_Bound
  3. HybridVigor_AntiCollapse
  4. FTB_4D_Sync_Bound
  5. ProofCarrying_Assembly

OP02-AST-clean: 0 semicolons, 0 tabs, flat readable functions.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import time
from pathlib import Path
from typing import Dict, List


def repo_root() -> Path:
    """Return PQMS-SOVEREIGN-CORE-ANDROID-APP repository root."""
    return Path(__file__).resolve().parents[1]


def build_formal_env() -> Dict[str, str]:
    """Assemble Node Alpha EDA + Lean 4 environment without GPU imports."""
    home = Path.home()
    env = os.environ.copy()
    bins = [
        home / ".local" / "oss-cad-suite" / "bin",
        home / ".elan" / "bin",
        home / "pqms_env" / "bin",
        home / "vmax_310" / "bin",
    ]
    prefix = ":".join(str(b) for b in bins if b.is_dir())
    env["PATH"] = f"{prefix}:{env.get('PATH', '')}"
    return env


def strip_lean_comments(text: str) -> str:
    """Strip block comments `/- ... -/` and line comments `-- ...` from Lean code."""
    no_block = re.sub(r"/-.*?-/", "", text, flags=re.DOTALL)
    lines = [ln.split("--")[0] for ln in no_block.splitlines()]
    return "\n".join(lines)


def audit_lean_tokens(lean_dir: Path) -> Dict[str, int]:
    """Count forbidden `sorry` and `native_decide` tokens outside comments."""
    sorry_count = 0
    native_decide_count = 0
    for path in sorted((lean_dir / "WORMV3").glob("*.lean")):
        clean = strip_lean_comments(path.read_text(encoding="utf-8"))
        sorry_count += len(re.findall(r"\bsorry\b", clean))
        native_decide_count += len(re.findall(r"\bnative_decide\b", clean))
    return {
        "sorry_count": sorry_count,
        "native_decide_count": native_decide_count,
    }


def run_lean4_verification(root: Path, log_dir: Path, env: Dict[str, str]) -> Dict[str, object]:
    """Build Lean 4 package and capture exact `#print axioms` output."""
    lean_dir = root / "pqms_worm_v3" / "lean4"
    t0 = time.time()
    build_proc = subprocess.run(
        ["taskset", "-c", "0-29", "lake", "build"],
        cwd=str(lean_dir),
        env=env,
        capture_output=True,
        text=True,
    )
    (log_dir / "stage_c2_lean4_build.log").write_text(
        build_proc.stdout + build_proc.stderr,
        encoding="utf-8",
    )
    ax_proc = subprocess.run(
        ["taskset", "-c", "0-29", "lake", "env", "lean", "AuditAxioms.lean"],
        cwd=str(lean_dir),
        env=env,
        capture_output=True,
        text=True,
    )
    ax_raw = (ax_proc.stdout + ax_proc.stderr).strip()
    (log_dir / "stage_c2_lean4_axioms.log").write_text(ax_raw + "\n", encoding="utf-8")
    tokens = audit_lean_tokens(lean_dir)
    hashes = {
        p.name: hashlib.sha256(p.read_bytes()).hexdigest()
        for p in sorted((lean_dir / "WORMV3").glob("*.lean"))
    }
    passed = (
        build_proc.returncode == 0
        and ax_proc.returncode == 0
        and tokens["sorry_count"] == 0
        and tokens["native_decide_count"] == 0
    )
    return {
        "passed": passed,
        "build_rc": build_proc.returncode,
        "axiom_audit_rc": ax_proc.returncode,
        "elapsed_s": round(time.time() - t0, 3),
        "sorry_count": tokens["sorry_count"],
        "native_decide_count": tokens["native_decide_count"],
        "axiom_declarations": ax_raw.splitlines(),
        "module_sha256": hashes,
    }


def _load_cached_sby(out_receipt: Path) -> Dict[str, Dict[str, object]]:
    """Load previously verified SBY property entries indexed by `sby_sha256`."""
    if not out_receipt.exists():
        return {}
    prev = json.loads(out_receipt.read_text(encoding="utf-8"))
    cache: Dict[str, Dict[str, object]] = {}
    for item in prev.get("sby_results", []):
        if isinstance(item, dict) and bool(item.get("passed")) and item.get("sby_sha256"):
            cache[str(item["sby_sha256"])] = item
    return cache


def run_one_sby(
    sby_path: Path,
    root: Path,
    log_dir: Path,
    env: Dict[str, str],
    cache: Dict[str, Dict[str, object]],
) -> Dict[str, object]:
    """Run one SymbiYosys `.sby` specification (or reuse SHA-256-verified PASS receipt)."""
    sby_sha = hashlib.sha256(sby_path.read_bytes()).hexdigest()
    if sby_sha in cache:
        return cache[sby_sha]
    name = sby_path.stem
    work_dir = log_dir / f"sby_{name}"
    t0 = time.time()
    proc = subprocess.run(
        ["taskset", "-c", "0-29", "sby", "-f", "--prefix", str(work_dir), str(sby_path)],
        cwd=str(root),
        env=env,
        capture_output=True,
        text=True,
    )
    full_out = proc.stdout + proc.stderr
    (log_dir / f"stage_c1_{name}.log").write_text(full_out, encoding="utf-8")
    done_lines = [ln.strip() for ln in full_out.splitlines() if "DONE (" in ln]
    return {
        "property": name,
        "passed": proc.returncode == 0,
        "returncode": proc.returncode,
        "elapsed_s": round(time.time() - t0, 3),
        "summary_lines": done_lines,
        "sby_sha256": hashlib.sha256(sby_path.read_bytes()).hexdigest(),
    }


def run_stage_c(out_receipt: Path) -> Dict[str, object]:
    """Execute full Stage C (SymbiYosys + Lean 4) and write compact JSON receipt."""
    root = repo_root()
    log_dir = Path("/tmp/worm_v3_logs")
    log_dir.mkdir(parents=True, exist_ok=True)
    env = build_formal_env()
    lean_res = run_lean4_verification(root, log_dir, env)
    cache = _load_cached_sby(out_receipt)
    sby_files = sorted((root / "pqms_worm_v3" / "sby").glob("p*.sby"))
    sby_results: List[Dict[str, object]] = [
        run_one_sby(p, root, log_dir, env, cache) for p in sby_files
    ]
    all_sby_ok = all(bool(item["passed"]) for item in sby_results)
    receipt: Dict[str, object] = {
        "stage": "STAGE_C_FORMAL_PROOFS",
        "all_passed": bool(lean_res["passed"]) and all_sby_ok,
        "sby_properties_passed": sum(1 for item in sby_results if item["passed"]),
        "sby_properties_total": len(sby_results),
        "sby_results": sby_results,
        "lean4": lean_res,
    }
    out_receipt.parent.mkdir(parents=True, exist_ok=True)
    out_receipt.write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return receipt


def main() -> int:
    """CLI entry point for Stage C formal verification."""
    out_path = repo_root() / "pqms_worm_v3" / "receipts" / "worm_v3_stage_c_formal_receipt.json"
    res = run_stage_c(out_path)
    print(f"STAGE_C_ALL_PASSED={res['all_passed']}")
    print(f"LEAN4_PASSED={res['lean4']['passed']} sorry={res['lean4']['sorry_count']} native_decide={res['lean4']['native_decide_count']}")
    for ax in res["lean4"]["axiom_declarations"]:
        print(f"  {ax}")
    for item in res["sby_results"]:
        print(f"SBY {item['property']}: passed={item['passed']} ({item['elapsed_s']}s) {item['summary_lines']}")
    return 0 if res["all_passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
