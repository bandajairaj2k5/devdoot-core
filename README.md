# devdoot-core

Pure-Python core data model (`src/devdoot/models.py`) that must never import `rclpy`.

## Single-Terminal-State Rule
- Every `Task` starts in `Status.PENDING` (`outcome` is `None`).
- A `Task` can be settled **at most once** via `Task.settle(outcome)` into a terminal `Status` (`CONFIRMED`, `REFUSED`, or `UNKNOWN`).
- `Outcome` enforces that:
  - `status` must be in `TERMINAL_STATUSES` (`CONFIRMED`, `REFUSED`, `UNKNOWN`).
  - `Status.REFUSED` requires a non-empty `reason`; `CONFIRMED` and `UNKNOWN` must have `reason=None`.
- Calling `Task.settle(...)` on an already settled task raises `TaskAlreadySettled`.

## Running Tests
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
pytest
```
