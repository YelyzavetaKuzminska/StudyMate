from dataclasses import dataclass


@dataclass(frozen=True)
class TaskAnalysis:
    category: str
    recommendation: str
