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
