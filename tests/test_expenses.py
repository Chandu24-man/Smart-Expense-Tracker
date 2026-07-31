from fastapi.testclient import TestClient


def test_add_expense(client: TestClient):
    """Test adding a valid expense."""
    payload = {
        "title": "Grocery Shopping",
        "amount": 45.75,
        "category": "Food",
        "date": "2026-07-31"
    }
    response = client.post("/expenses", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["id"] == 1
    assert data["title"] == "Grocery Shopping"
    assert data["amount"] == 45.75
    assert data["category"] == "Food"
    assert data["date"] == "2026-07-31"


def test_get_all_expenses(client: TestClient):
    """Test getting all expenses."""
    client.post("/expenses", json={"title": "Coffee", "amount": 4.50, "category": "Food", "date": "2026-07-30"})
    client.post("/expenses", json={"title": "Bus Ticket", "amount": 2.50, "category": "Transport", "date": "2026-07-31"})

    response = client.get("/expenses")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert data[0]["title"] == "Coffee"
    assert data[1]["title"] == "Bus Ticket"


def test_filter_by_category(client: TestClient):
    """Test filtering expenses by category."""
    client.post("/expenses", json={"title": "Lunch", "amount": 12.00, "category": "Food", "date": "2026-07-31"})
    client.post("/expenses", json={"title": "Taxi", "amount": 25.00, "category": "Transport", "date": "2026-07-31"})

    response = client.get("/expenses?category=Food")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["category"] == "Food"
    assert data[0]["title"] == "Lunch"


def test_calculate_total_expenses(client: TestClient):
    """Test calculating total amount of all expenses."""
    client.post("/expenses", json={"title": "Books", "amount": 30.00, "category": "Education", "date": "2026-07-31"})
    client.post("/expenses", json={"title": "Pen", "amount": 5.50, "category": "Education", "date": "2026-07-31"})

    response = client.get("/expenses/total")
    assert response.status_code == 200
    assert response.json() == {"total": 35.50}


def test_calculate_total_by_category(client: TestClient):
    """Test calculating total expenses by a specific category."""
    client.post("/expenses", json={"title": "Dinner", "amount": 50.00, "category": "Food", "date": "2026-07-31"})
    client.post("/expenses", json={"title": "Snack", "amount": 10.00, "category": "Food", "date": "2026-07-31"})
    client.post("/expenses", json={"title": "Subway", "amount": 15.00, "category": "Transport", "date": "2026-07-31"})

    response = client.get("/expenses/total?category=Food")
    assert response.status_code == 200
    assert response.json() == {"category": "Food", "total": 60.00}


def test_delete_expense(client: TestClient):
    """Test deleting an existing expense."""
    create_res = client.post("/expenses", json={"title": "Movie", "amount": 15.00, "category": "Entertainment", "date": "2026-07-31"})
    expense_id = create_res.json()["id"]

    delete_res = client.delete(f"/expenses/{expense_id}")
    assert delete_res.status_code == 200

    get_res = client.get("/expenses")
    assert len(get_res.json()) == 0


def test_invalid_amount(client: TestClient):
    """Test validation failure for negative or zero amount."""
    invalid_payload = {
        "title": "Invalid Expense",
        "amount": -10.00,
        "category": "Test",
        "date": "2026-07-31"
    }
    response = client.post("/expenses", json=invalid_payload)
    assert response.status_code == 422


def test_invalid_date(client: TestClient):
    """Test validation failure for invalid date format."""
    invalid_payload = {
        "title": "Bad Date Expense",
        "amount": 20.00,
        "category": "Test",
        "date": "not-a-valid-date"
    }
    response = client.post("/expenses", json=invalid_payload)
    assert response.status_code == 422


def test_delete_non_existent_expense(client: TestClient):
    """Test deleting an expense ID that does not exist."""
    response = client.delete("/expenses/9999")
    assert response.status_code == 404
