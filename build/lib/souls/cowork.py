"""Cowork feed: agents that see each other work.

Work-agentic: agents share a plan and guess at each other. Cowork-agentic:
agents watch each other's measured acts, live, and align on evidence.

Each agent appends JSON lines to a shared directory:
    {"agent": "alpha", "act": "ran gate: PASS", "ts": "2026-08-17T05:00:00Z"}
"""
from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Iterator


@dataclass
class Act:
    agent: str
    act: str
    ts: str

    def line(self) -> str:
        return f"[{self.ts}] {self.agent}: {self.act}"


def read_acts(directory: str | Path, limit: int = 200) -> list[Act]:
    d = Path(directory)
    acts: list[Act] = []
    if not d.is_dir():
        return acts
    for f in sorted(d.glob("*.jsonl")):
        for raw in f.read_text(encoding="utf-8", errors="replace").splitlines():
            raw = raw.strip()
            if not raw:
                continue
            try:
                rec = json.loads(raw)
            except json.JSONDecodeError:
                continue
            if isinstance(rec, dict) and rec.get("agent") and rec.get("act"):
                acts.append(Act(agent=str(rec["agent"]), act=str(rec["act"]), ts=str(rec.get("ts", ""))))
    acts.sort(key=lambda a: a.ts)
    return acts[-limit:]


def feed(directory: str | Path, limit: int = 10) -> list[str]:
    """Latest acts from every agent, merged on one timeline."""
    return [a.line() for a in read_acts(directory, limit=limit)]


def append(directory: str | Path, agent: str, act: str, ts: str = "") -> Path:
    """Append one act. One file per agent."""
    from datetime import datetime, timezone

    d = Path(directory)
    d.mkdir(parents=True, exist_ok=True)
    ts = ts or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    path = d / f"{agent}.jsonl"
    with path.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps({"agent": agent, "act": act, "ts": ts}) + "\n")
    return path
