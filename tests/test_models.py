import pytest

from devdoot.models import Outcome, Status, Task, TaskAlreadySettled


def make_task():
    return Task(task_id="t1", robot_id="r1", command="goto A")


def test_new_task_is_pending():
    task = make_task()
    assert task.status is Status.PENDING
    assert task.outcome is None


def test_settle_with_confirmed():
    task = make_task()
    task.settle(Outcome(Status.CONFIRMED))
    assert task.status is Status.CONFIRMED


def test_refused_without_reason_is_rejected():
    with pytest.raises(ValueError):
        Outcome(Status.REFUSED)


def test_refused_keeps_its_reason():
    task = make_task()
    task.settle(Outcome(Status.REFUSED, reason="door blocked"))
    assert task.outcome.reason == "door blocked"


def test_confirmed_with_reason_is_rejected():
    with pytest.raises(ValueError):
        Outcome(Status.CONFIRMED, reason="because")


def test_pending_is_not_a_valid_outcome():
    with pytest.raises(ValueError):
        Outcome(Status.PENDING)


def test_task_cannot_settle_twice():
    task = make_task()
    task.settle(Outcome(Status.UNKNOWN))
    with pytest.raises(TaskAlreadySettled):
        task.settle(Outcome(Status.CONFIRMED))


def test_failed_second_settle_keeps_first_outcome():
    task = make_task()
    task.settle(Outcome(Status.UNKNOWN))
    with pytest.raises(TaskAlreadySettled):
        task.settle(Outcome(Status.CONFIRMED))
    assert task.status is Status.UNKNOWN


def test_outcome_cannot_be_assigned_directly():
    task = make_task()
    with pytest.raises(AttributeError):
        task.outcome = Outcome(Status.CONFIRMED)
