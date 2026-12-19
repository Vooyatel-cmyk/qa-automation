import pytest
import httpx


@pytest.fixture
def sample_price():
    return 100

@pytest.fixture
def client():
    with httpx.Client(base_url="https://jsonplaceholder.typicode.com", timeout=5.0) as c:
        yield c