from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_roster_summary_uses_shared_fixture():
    response = client.get("/events/evt-riverlight/roster")
    assert response.status_code == 200
    assert response.json()["summary"] == {"signed": 2, "total": 4, "completion": 0.5}


def test_missing_event_is_404():
    response = client.get("/events/missing/roster")
    assert response.status_code == 404


def test_release_validation_returns_evidence_id():
    payload = {"subject_name":"Amara Lewis","subject_email":"amara@fictional-studio.co","commercial_consent":True,"ai_consent":"declined","template_version":"2026.4","signature_hash":"ca7fa468f9b4a663b711e8a0"}
    response = client.post("/releases/validate", json=payload)
    assert response.status_code == 200
    assert response.json() == {"valid":True,"gaps":[],"template_version":"2026.4","evidence_id":"rr-ca7fa468f9b4"}


def test_incomplete_consent_is_flagged():
    payload = {"subject_name":"Nina Patel","subject_email":"nina@fictional-studio.co","commercial_consent":False,"ai_consent":"not_asked","template_version":"2026.4","signature_hash":"2214a468f9b4a663b711e8a0"}
    response = client.post("/releases/validate", json=payload)
    assert response.status_code == 200
    assert response.json()["gaps"] == ["commercial_consent", "ai_consent_choice"]


def test_invalid_email_and_signature_are_rejected():
    payload = {"subject_name":"A","subject_email":"bad","commercial_consent":True,"ai_consent":"allowed","template_version":"old","signature_hash":"short"}
    response = client.post("/releases/validate", json=payload)
    assert response.status_code == 422
