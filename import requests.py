import requests
import pytest

BASE_URL = "https://jsonplaceholder.typicode.com"

def test_create_post():
    payload = {
        "userId": 1,
        "title": "QA Test Post",
        "body": "Created during internship task"
    }
    response = requests.post(f"{BASE_URL}/posts", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert "id" in data
    assert data["title"] == payload["title"]
    assert data["body"] == payload["body"]

def test_update_post():
    payload = {
        "id": 1,
        "userId": 1,
        "title": "Updated QA Post",
        "body": "This post was updated during test"
    }
    response = requests.put(f"{BASE_URL}/posts/1", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == payload["title"]
    assert data["body"] == payload["body"]

def test_delete_post():
    response = requests.delete(f"{BASE_URL}/posts/1")
    assert response.status_code == 200
    assert response.json() == {}