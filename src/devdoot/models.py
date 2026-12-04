"""Core data model. Pure Python: this module must never import rclpy."""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Optional


class Status(Enum):
    PENDING = "pending"
    CONFIRMED = "confirmed"
    REFUSED = "refused"
    UNKNOWN = "unknown"


TERMINAL_STATUSES = frozenset(
    {Status.CONFIRMED, Status.REFUSED, Status.UNKNOWN}
)


class TaskAlreadySettled(Exception):
    """Raised when a task that already has an outcome is settled again."""


@dataclass(frozen=True)
class Robot:
    robot_id: str
    protocol: str  # "mqtt", "rest", "ros2", "fake", ...


@dataclass(frozen=True)
class Outcome:
    status: Status
    reason: Optional[str] = None

    def __post_init__(self) -> None:
        if self.status not in TERMINAL_STATUSES:
            raise ValueError(f"{self.status} is not a terminal status")
        if self.status is Status.REFUSED and not self.reason:
            raise ValueError("REFUSED requires a non-empty reason")
        if self.status is not Status.REFUSED and self.reason is not None:
            raise ValueError("only REFUSED may carry a reason")


@dataclass
class Task:
    task_id: str
    robot_id: str
    command: str
    _outcome: Optional[Outcome] = field(default=None, init=False)

    @property
    def outcome(self) -> Optional[Outcome]:
        return self._outcome

    @property
    def status(self) -> Status:
        if self._outcome is None:
            return Status.PENDING
        return self._outcome.status

    def settle(self, outcome: Outcome) -> None:
        if self._outcome is not None:
            raise TaskAlreadySettled(
                f"task {self.task_id} already {self._outcome.status.value}"
            )
        self._outcome = outcome
