import httpx
from src.models import Post
import pytest
from tests.api.helpers import assert_status

def test_get_post(client):
    responce = client.get("/posts/1")
    assert_status(responce, 200)
    body = responce.json()
    post = Post.model_validate(body)
    assert post.id == 1
    assert post.userId == 1
    assert post.title


def test_create_post(client):
    payload = {"title": "test", "body": "body", "userId": 1}
    responce = client.post("/posts", json=payload)
    assert_status(responce, 201)
    body = responce.json()
    assert body["title"] == "test"
    assert body["userId"] == 1

def test_post_not_found(client):
    responce = client.get("posts/999999")
    assert_status(responce, 404)

@pytest.mark.skip(reason="JSONPlaceholder не валидирует тело - 400 не получить")
def test_create_post_had_body(client):
    responce = client.post("/posts", json={})
    assert_status(responce, 400)