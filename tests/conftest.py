import pytest
from fastapi.testclient import TestClient

import src.storage as storage
from src.main import app


@pytest.fixture(autouse=True)
def isolate_storage(tmp_path, monkeypatch):
    """
    Isolate storage for every test by overriding DATA_FILE with a temporary path.
    Guarantees clean test environment and independence between tests.
    """
    test_file = tmp_path / "test_data.json"
    monkeypatch.setattr(storage, "DATA_FILE", test_file)
    storage.save_expenses([])
    yield


@pytest.fixture
def client():
    """
    FastAPI TestClient fixture.
    """
    return TestClient(app)
