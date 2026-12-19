import httpx
from src.models import Post
import pytest

def test_get_post(client):
    responce = client.get("/posts/1")
    assert responce.status_code == 200
    body = responce.json()
    post = Post.model_validate(body)
    assert post.id == 1
    assert post.userId == 1
    assert post.title


def test_create_post(client):
    payload = {"title": "test", "body": "body", "userId": 1}
    responce = client.post("/posts", json=payload)
    assert responce.status_code == 201
    body = responce.json()
    assert body["title"] == "test"
    assert body["userId"] == 1
