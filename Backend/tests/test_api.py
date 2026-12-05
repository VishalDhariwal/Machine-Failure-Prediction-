import io


VALID_MACHINE_PAYLOAD = {
    "Air_temperature__K_": 300.0,
    "Process_temperature__K_": 310.0,
    "Rotational_speed__rpm_": 1500.0,
    "Torque__Nm_": 40.0,
    "Tool_wear__min_": 100.0,
    "Type_H": 0,
    "Type_L": 1,
    "Type_M": 0,
}


def test_health_check(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "API is running 🚀"}


def test_latest_initial(client):
    response = client.get("/latest")
    assert response.status_code == 200
    assert response.json() == {"status": "no data yet"}


def test_predict_valid(client):
    response = client.post("/predict", json=VALID_MACHINE_PAYLOAD)
    assert response.status_code == 200

    body = response.json()
    assert 0.0 <= body["failure_probability"] <= 1.0
    assert isinstance(body["failure_detected"], bool)
    assert body["failure_type"] is None or isinstance(body["failure_type"], str)
    assert isinstance(body["anomaly_score"], float)
    assert isinstance(body["is_anomaly"], bool)


def test_predict_invalid_one_hot_returns_422(client):
    invalid_payload = {**VALID_MACHINE_PAYLOAD, "Type_H": 1, "Type_L": 1}
    response = client.post("/predict", json=invalid_payload)
    assert response.status_code == 422


def test_predict_csv(client):
    csv_content = (
        "Air_temperature__K_,Process_temperature__K_,Rotational_speed__rpm_,"
        "Torque__Nm_,Tool_wear__min_,Type\n"
        "300.0,310.0,1500,40.0,100,L\n"
        "302.0,311.5,1400,50.0,180,M\n"
    )
    files = {"file": ("sample.csv", io.BytesIO(csv_content.encode("utf-8")), "text/csv")}
    response = client.post("/predict_csv", files=files)
    assert response.status_code == 200
    body = response.json()
    assert isinstance(body, (dict, list))


def test_chat_mocked_graph(client, monkeypatch):
    monkeypatch.setattr(
        "Backend.main.graph.invoke",
        lambda state: {"answer": f"Mocked answer for: {state['user_question']}"},
    )
    response = client.post(
        "/chat",
        json={
            "question": "Why is torque high?",
            "machine_state": VALID_MACHINE_PAYLOAD,
        },
    )
    assert response.status_code == 200
    assert response.json() == {"answer": "Mocked answer for: Why is torque high?"}
