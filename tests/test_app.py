from app import app


def test_homepage():
    client = app.test_client()
    response = client.get("/")

    assert response.status_code == 200
    assert response.data.decode() == "Welcome to my AWS Devops Project!"

def test_health():
    client = app.test_client()
    response = client.get("/health")

    assert response.status_code == 200
    assert response.data.decode() == "Application is healthy!"


def test_invalid_url():
    client = app.test_client()
    response = client.get("/invalid")

    assert response.status_code == 404