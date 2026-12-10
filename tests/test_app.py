from fastapi.testclient import TestClient

from src.app import app

client = TestClient(app)


def test_get_activities():
    # Arrange: the app exposes an /activities endpoint
    # Act: request the list of activities
    response = client.get("/activities")
    # Assert: the response contains the sample activities
    assert response.status_code == 200
    activities = response.json()
    assert "Chess Club" in activities
    assert "max_participants" in activities["Chess Club"]
    assert "participants" in activities["Chess Club"]


def test_signup_for_activity():
    # Arrange: a student not yet signed up
    email = "newstudent@mergington.edu"
    # Act: sign the student up for Chess Club
    response = client.post("/activities/Chess Club/signup", params={"email": email})
    # Assert: the signup succeeds
    assert response.status_code == 200
    assert "Signed up" in response.json()["message"]


def test_signup_duplicate_returns_400():
    # Arrange: sign a student up once
    email = "duplicatetest@mergington.edu"
    first = client.post("/activities/Chess Club/signup", params={"email": email})
    assert first.status_code == 200
    # Act: sign the same student up again
    second = client.post("/activities/Chess Club/signup", params={"email": email})
    # Assert: the duplicate signup is rejected
    assert second.status_code == 400
    assert "already signed up" in second.json()["detail"]


def test_signup_unknown_activity_returns_404():
    # Act: sign up for an activity that does not exist
    response = client.post("/activities/Nonexistent/signup", params={"email": "ghost@mergington.edu"})
    # Assert: the request is rejected
    assert response.status_code == 404


def test_unregister_participant():
    # Arrange: a signed-up student
    email = "leaver@mergington.edu"
    signup = client.post("/activities/Chess Club/signup", params={"email": email})
    assert signup.status_code == 200
    # Act: unregister the student
    response = client.delete("/activities/Chess Club/unregister", params={"email": email})
    # Assert: the unregistration succeeds
    assert response.status_code == 200
    assert "Unregistered" in response.json()["message"]


def test_unregister_unknown_participant_returns_404():
    # Act: unregister a student who never signed up
    response = client.delete("/activities/Chess Club/unregister", params={"email": "notenrolled@mergington.edu"})
    # Assert: the request is rejected
    assert response.status_code == 404


def test_unregister_unknown_activity_returns_404():
    # Act: unregister from an activity that does not exist
    response = client.delete("/activities/Nonexistent/unregister", params={"email": "ghost@mergington.edu"})
    # Assert: the request is rejected
    assert response.status_code == 404
