from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import gates
from . import cowork


def _profile_key(path: Path) -> str:
    """Name the soul after the profile, not the filename.

    Hermes stores every identity as ``<profile>/SOUL.md``. Using ``path.stem``
    collapses a fleet into one key named ``SOUL``. Prefer the parent directory
    when the file is a canonical soul name.
    """
    if path.stem.lower() in {"soul", "soul.md"} and path.parent.name not in {"", ".", "/"}:
        return path.parent.name
    return path.stem


def _load_profiles(paths: list[str]) -> dict[str, str]:
    profiles: dict[str, str] = {}
    for p in paths:
        path = Path(p)
        if path.is_dir():
            files = sorted(path.glob("*.txt")) + sorted(path.glob("*.md"))
            # Hermes layout: <dir>/<profile>/SOUL.md
            nested = sorted(path.glob("*/SOUL.md")) + sorted(path.glob("*/soul.md"))
            for f in nested:
                profiles[_profile_key(f)] = f.read_text(encoding="utf-8", errors="replace")
            if nested:
                continue
            for f in files:
                profiles[_profile_key(f)] = f.read_text(encoding="utf-8", errors="replace")
        elif path.is_file():
            profiles[_profile_key(path)] = path.read_text(encoding="utf-8", errors="replace")
        else:
            print(f"skip (missing): {p}", file=sys.stderr)
    return profiles


def cmd_check(args: argparse.Namespace) -> int:
    profiles = _load_profiles(args.profiles)
    if len(profiles) < 2:
        print("need at least 2 profiles", file=sys.stderr)
        return 2
    rep = gates.fleet(profiles, gate=args.gate)
    if args.json:
        print(json.dumps({
            "profiles": rep.names,
            "matrix": rep.matrix,
            "worst": rep.worst,
            "verdict": rep.verdict,
            "gate": args.gate,
        }, indent=2))
    else:
        header = "        " + " ".join(f"{n[:8]:>9}" for n in rep.names)
        print(header)
        for i, name in enumerate(rep.names):
            row = " ".join(f"{rep.matrix[i][j]:9.4f}" for j in range(len(rep.names)))
            print(f"{name[:8]:>8} {row}")
        if rep.worst:
            a, b, s = rep.worst
            print(f"\nworst pair: {a} x {b} = {s:.4f} (gate {args.gate})")
        print(f"verdict: {rep.verdict.upper()}")
        if rep.verdict == "echo":
            print("fix: rewrite the worst pair by negation — each profile must refuse")
            print("something the other one says yes to.")
    return 0 if rep.ok else 1


def cmd_deny(args: argparse.Namespace) -> int:
    out = gates.emergence(args.a, args.b, gate=args.gate)
    print(json.dumps(out, indent=2))
    return 0 if out["verdict"] == "emergence" else 1


def cmd_cowork(args: argparse.Namespace) -> int:
    if args.agent and args.act:
        path = cowork.append(args.dir, args.agent, args.act)
        print(f"appended -> {path}")
        return 0
    lines = cowork.feed(args.dir, limit=args.limit)
    if not lines:
        print(f"no acts in {args.dir} (append with: souls cowork DIR --agent NAME --act TEXT)")
        return 1
    for l in lines:
        print(l)
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="souls", description="Soul vs Echo: measured differentiation for agent fleets.")
    sub = ap.add_subparsers(dest="cmd", required=True)

    c = sub.add_parser("check", help="gate a fleet of profiles (dir of .txt/.md, or files)")
    c.add_argument("profiles", nargs="+")
    c.add_argument("--gate", type=float, default=gates.DEFAULT_GATE)
    c.add_argument("--json", action="store_true")
    c.set_defaults(func=cmd_check)

    d = sub.add_parser("deny", help="two negations -> interval held or collapsed")
    d.add_argument("a")
    d.add_argument("b")
    d.add_argument("--gate", type=float, default=gates.DEFAULT_GATE)
    d.set_defaults(func=cmd_deny)

    w = sub.add_parser("cowork", help="live feed of what the other agents did")
    w.add_argument("dir")
    w.add_argument("--agent")
    w.add_argument("--act")
    w.add_argument("--limit", type=int, default=10)
    w.set_defaults(func=cmd_cowork)

    args = ap.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
