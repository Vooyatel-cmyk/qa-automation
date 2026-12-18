import httpx

def test_get_post():
    responce = httpx.get("https://jsonplaceholder.typicode.com/posts/1")
    assert responce.status_code == 200
    assert responce.json()["id"] == 1

def test_create_post():
    payload = {"title": "test", "body": "body", "userId": 1}
    responce = httpx.post("https://jsonplaceholder.typicode.com/posts", json=payload)
    assert responce.status_code == 201
    assert responce.json()["title"] == "test"