"""A read-only adaptation of the original five-field handoff."""
from dataclasses import asdict, dataclass, field


@dataclass
class Handoff:
    task_id: str
    owner: str
    inputs: dict = field(default_factory=dict)
    evidence: list = field(default_factory=list)
    open: list = field(default_factory=list)

    def to(self, owner: str) -> "Handoff":
        self.owner = owner
        return self

    def as_dict(self) -> dict:
        return asdict(self)
