
import pytest

from app import app
from webhook.services.intent_handler import build_response


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as test_client:
        yield test_client


# TESTS 1-8: All custom Dialogflow intents

@pytest.mark.parametrize("intent,parameter,expected", [
    ("Admission_Inquiry", {"degree_program": "Software Engineering"}, "Software Engineering"),
    ("Fee_Inquiry", {"semester": "Semester 4"}, "Semester 4"),
    ("Scholarship_Inquiry", {}, "scholarships"),
    ("Attendance_Inquiry", {"semester": "Semester 5"}, "Semester 5"),
    ("Examination_Inquiry", {}, "examination"),
    ("Timetable_Inquiry", {}, "timetable"),
    ("Department_Inquiry", {"department": "Software Engineering"}, "Software Engineering"),
    ("Contact_Inquiry", {}, "contact information"),
])
def test_custom_intents(intent, parameter, expected):
    response = build_response(intent, parameter)
    assert expected.lower() in response.lower()


# TEST 9: Welcome intent

def test_welcome_intent():
    response = build_response("Default Welcome Intent", {})
    assert "Welcome to UniAssist" in response


# TEST 10: Fallback intent

def test_fallback_intent():
    response = build_response("Default Fallback Intent", {})
    assert "couldn't understand" in response.lower()


# TEST 11: Unknown intent

def test_unknown_intent():
    response = build_response("Unknown_Intent", {})
    assert "couldn't process" in response.lower()


# TEST 12: Missing semester parameter

def test_missing_semester():
    response = build_response("Fee_Inquiry", {})
    assert "university fees" in response.lower()


# TEST 13: Alternative parameter format

def test_parameter_with_name():
    response = build_response(
        "Admission_Inquiry",
        {"degree_program": {"name": "Software Engineering"}}
    )
    assert "Software Engineering" in response


# TEST 14: Invalid parameters

def test_invalid_parameters():
    response = build_response("Attendance_Inquiry", None)
    assert "attendance" in response.lower()


# TEST 15: Invalid request body

def test_invalid_json(client):
    response = client.post(
        "/webhook",
        data="invalid json",
        content_type="application/json"
    )
    assert response.status_code == 400


# TEST 16: Missing intent name

def test_missing_intent_name(client):
    response = client.post(
        "/webhook",
        json={"queryResult": {"intent": {}, "parameters": {}}}
    )
    assert response.status_code == 400
