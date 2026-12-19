import httpx


def test_get_post(client):
    responce = client.get("/posts/1")
    assert responce.status_code == 200
    body = responce.json()
    assert body["id"] == 1
    assert "title" in body

def test_create_post(client):
    payload = {"title": "test", "body": "body", "userId": 1}
    responce = client.post("/posts", json=payload)
    assert responce.status_code == 201
    body = responce.json()
    assert body["title"] == "test"
    assert body["userId"] == 1