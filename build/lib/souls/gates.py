"""Soul vs Echo gates.

A fleet of agents that recite the same contract is not a fleet of souls,
it is one soul with subtitles. These gates measure that, so you do not
have to argue about it.

Law of the interval: identity is what remains when you subtract what the
others already say. Copy -> echo -> refused. Distinct negations -> soul.
"""
from __future__ import annotations

import math
import re
from dataclasses import dataclass

DEFAULT_GATE = 0.60  # similarity >= gate -> echo -> refuse

_STOP = {
    "the", "and", "for", "with", "this", "that", "you", "are", "not", "but",
    "les", "des", "une", "dans", "pour", "pas", "plus", "que", "qui", "est",
    "sont", "nous", "toi", "moi", "aux", "sur", "par", "mais", "donc",
}


def tokens(text: str) -> set[str]:
    """Content tokens: lowercase words, stopwords dropped."""
    raw = re.findall(r"[a-zA-Z\u00C0-\u00FF]{3,}", text or "")
    return {t.lower() for t in raw if t.lower() not in _STOP}


def jaccard(a: str, b: str) -> float:
    ta, tb = tokens(a), tokens(b)
    if not ta and not tb:
        return 1.0  # two silences are the same silence
    if not ta or not tb:
        return 0.0
    return len(ta & tb) / len(ta | tb)


@dataclass
class Pair:
    a: str
    b: str
    similarity: float
    verdict: str  # "soul" | "echo"

    @property
    def ok(self) -> bool:
        return self.verdict == "soul"


def pair(a: str, b: str, gate: float = DEFAULT_GATE) -> Pair:
    s = jaccard(a, b)
    return Pair(a=a, b=b, similarity=round(s, 4), verdict="echo" if s >= gate else "soul")


@dataclass
class Report:
    names: list[str]
    matrix: list[list[float]]
    worst: tuple[str, str, float] | None
    verdict: str  # "soul" | "echo"
    n_profiles: int

    @property
    def ok(self) -> bool:
        return self.verdict == "soul"


def fleet(profiles: dict[str, str], gate: float = DEFAULT_GATE) -> Report:
    """Compare every pair of profiles. Worst pair decides the verdict."""
    names = list(profiles)
    n = len(names)
    matrix = [[1.0] * n for _ in range(n)]
    worst = None
    for i in range(n):
        for j in range(i + 1, n):
            s = jaccard(profiles[names[i]], profiles[names[j]])
            matrix[i][j] = matrix[j][i] = round(s, 4)
            if worst is None or s > worst[2]:
                worst = (names[i], names[j], round(s, 4))
    verdict = "echo" if (worst and worst[2] >= gate) else "soul"
    return Report(names=names, matrix=matrix, worst=worst, verdict=verdict, n_profiles=n)


def emergence(deny_a: str, deny_b: str, gate: float = DEFAULT_GATE) -> dict:
    """Two negations define the interval between two souls.

    Copy (similarity ~1.0) means the second negation added nothing: no
    emergence, one agent wearing two name tags. Distinct negations mean
    the interval is held.
    """
    s = jaccard(deny_a, deny_b)
    return {
        "similarity": round(s, 4),
        "interval": "held" if s < gate else "collapsed",
        "verdict": "emergence" if s < gate else "parrot",
        "gate": gate,
    }
