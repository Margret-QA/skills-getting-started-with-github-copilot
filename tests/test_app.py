import pytest
from fastapi import HTTPException

from src import app as app_module


def test_signup_rejects_activity_at_capacity(monkeypatch):
    activity = {
        "max_participants": 2,
        "participants": ["existing@mergington.edu"],
    }
    monkeypatch.setitem(app_module.activities, "Test Activity", activity)

    app_module.signup_for_activity("Test Activity", "new@mergington.edu")

    with pytest.raises(HTTPException) as exc_info:
        app_module.signup_for_activity("Test Activity", "another@mergington.edu")

    assert exc_info.value.status_code == 400
    assert exc_info.value.detail == "Activity is full"
    assert len(activity["participants"]) == activity["max_participants"]


def test_unregister_removes_participant(monkeypatch):
    activity = {
        "max_participants": 2,
        "participants": ["student@mergington.edu"],
    }
    monkeypatch.setitem(app_module.activities, "Test Activity", activity)

    result = app_module.unregister_from_activity(
        "Test Activity", "student@mergington.edu"
    )

    assert result == {
        "message": "Unregistered student@mergington.edu from Test Activity"
    }
    assert activity["participants"] == []


def test_unregister_rejects_unknown_participant(monkeypatch):
    activity = {"max_participants": 2, "participants": []}
    monkeypatch.setitem(app_module.activities, "Test Activity", activity)

    with pytest.raises(HTTPException) as exc_info:
        app_module.unregister_from_activity(
            "Test Activity", "student@mergington.edu"
        )

    assert exc_info.value.status_code == 404
    assert exc_info.value.detail == "Student is not signed up for this activity"
