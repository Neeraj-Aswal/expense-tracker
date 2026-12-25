
def test_home(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Expense Tracker API is running"
    }


def test_register_user(client):
    response = client.post(
        "/auth/register",
        json={
            "username": "pytestuser",
            "email": "pytest@example.com",
            "password": "testpassword123"
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["username"] == "pytestuser"
    assert data["email"] == "pytest@example.com"
    assert "hashed_password" not in data
    assert "password" not in data


def test_login_user(client):
    client.post(
        "/auth/register",
        json={
            "username": "loginuser",
            "email": "login@example.com",
            "password": "testpassword123"
        }
    )

    response = client.post(
        "/auth/login",
        data={
            "username": "loginuser",
            "password": "testpassword123"
        }
    )

    assert response.status_code == 200
    assert "access_token" in response.json()
    assert response.json()["token_type"] == "bearer"


def test_protected_expenses(client):
    client.post(
        "/auth/register",
        json={
            "username": "expenseuser",
            "email": "expense@example.com",
            "password": "testpassword123"
        }
    )

    login_response = client.post(
        "/auth/login",
        data={
            "username": "expenseuser",
            "password": "testpassword123"
        }
    )

    token = login_response.json()["access_token"]

    response = client.get(
        "/expenses/",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    assert response.json() == []

def test_create_expense(client):
    client.post(
        "/auth/register",
        json={
            "username": "createuser",
            "email": "create@example.com",
            "password": "testpassword123"
        }
    )

    login_response = client.post(
        "/auth/login",
        data={
            "username": "createuser",
            "password": "testpassword123"
        }
    )

    token = login_response.json()["access_token"]

    response = client.post(
        "/expenses/",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "title": "Groceries",
            "amount": 500,
            "category": "Food",
            "description": "Weekly groceries",
            "payment_method": "UPI"
        }
    )

    assert response.status_code == 200
    assert response.json()["title"] == "Groceries"
    assert response.json()["amount"] == 500
    assert response.json()["category"] == "Food"

def test_get_expenses(client):
    client.post(
        "/auth/register",
        json={
            "username": "getuser",
            "email": "get@example.com",
            "password": "testpassword123"
        }
    )

    login_response = client.post(
        "/auth/login",
        data={
            "username": "getuser",
            "password": "testpassword123"
        }
    )

    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    client.post(
        "/expenses/",
        headers=headers,
        json={
            "title": "Lunch",
            "amount": 200,
            "category": "Food"
        }
    )

    response = client.get("/expenses/", headers=headers)

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["title"] == "Lunch"

def test_update_expense(client):
    client.post(
        "/auth/register",
        json={
            "username": "updateuser",
            "email": "update@example.com",
            "password": "testpassword123"
        }
    )

    login_response = client.post(
        "/auth/login",
        data={
            "username": "updateuser",
            "password": "testpassword123"
        }
    )

    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    create_response = client.post(
        "/expenses/",
        headers=headers,
        json={
            "title": "Old Title",
            "amount": 200,
            "category": "Food"
        }
    )

    expense_id = create_response.json()["id"]

    response = client.put(
        f"/expenses/{expense_id}",
        headers=headers,
        json={
            "title": "Updated Title",
            "amount": 300,
            "category": "Shopping",
            "description": "Updated expense",
            "payment_method": "UPI",
            "date": "2026-12-25"
        }
    )
    print("PUT response:", response.status_code, response.json())
    assert response.status_code == 200
    assert response.json()["title"] == "Updated Title"
    assert response.json()["amount"] == 300
    assert response.json()["category"] == "Shopping"

def test_delete_expense(client):
    client.post(
        "/auth/register",
        json={
            "username": "deleteuser",
            "email": "delete@example.com",
            "password": "testpassword123"
        }
    )

    login_response = client.post(
        "/auth/login",
        data={
            "username": "deleteuser",
            "password": "testpassword123"
        }
    )

    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    create_response = client.post(
        "/expenses/",
        headers=headers,
        json={
            "title": "Temporary Expense",
            "amount": 100,
            "category": "Food"
        }
    )

    expense_id = create_response.json()["id"]

    response = client.delete(
        f"/expenses/{expense_id}",
        headers=headers
    )

    assert response.status_code == 200
    assert response.json()["message"] == "Expense deleted successfully"

    # Confirm that the expense no longer exists
    get_response = client.get(
        f"/expenses/{expense_id}",
        headers=headers
    )

    assert get_response.status_code == 404

def test_patch_expense(client):
    client.post(
        "/auth/register",
        json={
            "username": "patchuser",
            "email": "patch@example.com",
            "password": "testpassword123"
        }
    )

    login_response = client.post(
        "/auth/login",
        data={
            "username": "patchuser",
            "password": "testpassword123"
        }
    )

    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    create_response = client.post(
        "/expenses/",
        headers=headers,
        json={
            "title": "Original Title",
            "amount": 200,
            "category": "Food"
        }
    )

    expense_id = create_response.json()["id"]

    response = client.patch(
        f"/expenses/{expense_id}",
        headers=headers,
        json={
            "title": "Updated Only"
        }
    )

    assert response.status_code == 200
    assert response.json()["title"] == "Updated Only"
    assert response.json()["amount"] == 200
    assert response.json()["category"] == "Food"

def test_user_cannot_access_other_users_expense(client):
    # Register User A
    client.post(
        "/auth/register",
        json={
            "username": "user_a",
            "email": "usera@example.com",
            "password": "testpassword123"
        }
    )

    # Login User A
    login_a = client.post(
        "/auth/login",
        data={
            "username": "user_a",
            "password": "testpassword123"
        }
    )

    token_a = login_a.json()["access_token"]
    headers_a = {"Authorization": f"Bearer {token_a}"}

    # User A creates an expense
    expense_response = client.post(
        "/expenses/",
        headers=headers_a,
        json={
            "title": "Private Expense",
            "amount": 500,
            "category": "Food"
        }
    )

    expense_id = expense_response.json()["id"]

    # Register User B
    client.post(
        "/auth/register",
        json={
            "username": "user_b",
            "email": "userb@example.com",
            "password": "testpassword123"
        }
    )

    # Login User B
    login_b = client.post(
        "/auth/login",
        data={
            "username": "user_b",
            "password": "testpassword123"
        }
    )

    token_b = login_b.json()["access_token"]
    headers_b = {"Authorization": f"Bearer {token_b}"}

    # User B tries to access User A's expense
    response = client.get(
        f"/expenses/{expense_id}",
        headers=headers_b
    )

    assert response.status_code == 404

def test_expenses_require_authentication(client):
    response = client.get("/expenses/")

    assert response.status_code == 401

def test_login_with_wrong_password(client):
    client.post(
        "/auth/register",
        json={
            "username": "wrongpassuser",
            "email": "wrongpass@example.com",
            "password": "correctpassword123"
        }
    )

    response = client.post(
        "/auth/login",
        data={
            "username": "wrongpassuser",
            "password": "wrongpassword123"
        }
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid username or password"

def test_duplicate_username_registration(client):
    user_data = {
        "username": "duplicateuser",
        "email": "first@example.com",
        "password": "testpassword123"
    }

    client.post("/auth/register", json=user_data)

    response = client.post(
        "/auth/register",
        json={
            "username": "duplicateuser",
            "email": "second@example.com",
            "password": "testpassword123"
        }
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Username already registered"

def test_duplicate_email_registration(client):
    client.post(
        "/auth/register",
        json={
            "username": "emailuser1",
            "email": "same@example.com",
            "password": "testpassword123"
        }
    )

    response = client.post(
        "/auth/register",
        json={
            "username": "emailuser2",
            "email": "same@example.com",
            "password": "testpassword123"
        }
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Email already registered"

def test_expense_summary(client):
    client.post(
        "/auth/register",
        json={
            "username": "summaryuser",
            "email": "summary@example.com",
            "password": "testpassword123"
        }
    )

    login_response = client.post(
        "/auth/login",
        data={
            "username": "summaryuser",
            "password": "testpassword123"
        }
    )

    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    expenses = [
        {"title": "Lunch", "amount": 200, "category": "Food"},
        {"title": "Dinner", "amount": 300, "category": "Food"},
        {"title": "Shoes", "amount": 1000, "category": "Shopping"}
    ]

    for expense in expenses:
        client.post(
            "/expenses/",
            headers=headers,
            json=expense
        )

    response = client.get(
        "/expenses/summary",
        headers=headers
    )

    assert response.status_code == 200

    data = response.json()

    assert data["total_expenses"] == 3
    assert data["total_amount"] == 1500
    assert data["average_expense"] == 500
    assert data["category_wise_spending"]["Food"] == 500
    assert data["category_wise_spending"]["Shopping"] == 1000

def test_empty_expense_summary(client):
    client.post(
        "/auth/register",
        json={
            "username": "emptyuser",
            "email": "empty@example.com",
            "password": "testpassword123"
        }
    )

    login_response = client.post(
        "/auth/login",
        data={
            "username": "emptyuser",
            "password": "testpassword123"
        }
    )

    token = login_response.json()["access_token"]

    response = client.get(
        "/expenses/summary",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["total_expenses"] == 0
    assert data["total_amount"] == 0
    assert data["average_expense"] == 0
    assert data["category_wise_spending"] == {}

def test_expense_pagination(client):
    client.post(
        "/auth/register",
        json={
            "username": "pageuser",
            "email": "page@example.com",
            "password": "testpassword123"
        }
    )

    login_response = client.post(
        "/auth/login",
        data={
            "username": "pageuser",
            "password": "testpassword123"
        }
    )

    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    for i in range(5):
        client.post(
            "/expenses/",
            headers=headers,
            json={
                "title": f"Expense {i + 1}",
                "amount": 100 * (i + 1),
                "category": "Food"
            }
        )

    response = client.get(
        "/expenses/?skip=0&limit=2",
        headers=headers
    )

    assert response.status_code == 200
    assert len(response.json()) == 2

    response = client.get(
        "/expenses/?skip=2&limit=2",
        headers=headers
    )

    assert response.status_code == 200
    assert len(response.json()) == 2

def test_expense_sorting(client):
    client.post(
        "/auth/register",
        json={
            "username": "sortuser",
            "email": "sort@example.com",
            "password": "testpassword123"
        }
    )

    login_response = client.post(
        "/auth/login",
        data={
            "username": "sortuser",
            "password": "testpassword123"
        }
    )

    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    for amount in [500, 100, 300]:
        client.post(
            "/expenses/",
            headers=headers,
            json={
                "title": f"Expense {amount}",
                "amount": amount,
                "category": "Food"
            }
        )

    # Ascending order
    response = client.get(
        "/expenses/?sort_by=amount&order=asc",
        headers=headers
    )

    assert response.status_code == 200

    amounts = [expense["amount"] for expense in response.json()]
    assert amounts == [100, 300, 500]

    # Descending order
    response = client.get(
        "/expenses/?sort_by=amount&order=desc",
        headers=headers
    )

    assert response.status_code == 200

    amounts = [expense["amount"] for expense in response.json()]
    assert amounts == [500, 300, 100]

def test_expense_category_filter(client):
    client.post(
        "/auth/register",
        json={
            "username": "filteruser",
            "email": "filter@example.com",
            "password": "testpassword123"
        }
    )

    login_response = client.post(
        "/auth/login",
        data={
            "username": "filteruser",
            "password": "testpassword123"
        }
    )

    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    expenses = [
        {"title": "Lunch", "amount": 200, "category": "Food"},
        {"title": "Shoes", "amount": 1000, "category": "Shopping"},
        {"title": "Dinner", "amount": 300, "category": "Food"}
    ]

    for expense in expenses:
        client.post("/expenses/", headers=headers, json=expense)

    response = client.get(
        "/expenses/?category=Food",
        headers=headers
    )

    assert response.status_code == 200
    assert len(response.json()) == 2

    for expense in response.json():
        assert expense["category"] == "Food"

def test_expense_date_filter(client):
    client.post(
        "/auth/register",
        json={
            "username": "dateuser",
            "email": "date@example.com",
            "password": "testpassword123"
        }
    )

    login = client.post(
        "/auth/login",
        data={
            "username": "dateuser",
            "password": "testpassword123"
        }
    )

    headers = {
        "Authorization": f"Bearer {login.json()['access_token']}"
    }

    expenses = [
        {
            "title": "Expense 1",
            "amount": 100,
            "category": "Food",
            "date": "2026-12-01"
        },
        {
            "title": "Expense 2",
            "amount": 200,
            "category": "Food",
            "date": "2026-12-10"
        },
        {
            "title": "Expense 3",
            "amount": 300,
            "category": "Food",
            "date": "2026-12-20"
        }
    ]

    for expense in expenses:
        client.post("/expenses/", headers=headers, json=expense)

    response = client.get(
        "/expenses/?start_date=2026-12-05&end_date=2026-12-15",
        headers=headers
    )

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["title"] == "Expense 2"

def test_invalid_pagination(client):
    client.post(
        "/auth/register",
        json={
            "username": "paginationuser",
            "email": "pagination@example.com",
            "password": "testpassword123"
        }
    )

    login = client.post(
        "/auth/login",
        data={
            "username": "paginationuser",
            "password": "testpassword123"
        }
    )

    headers = {
        "Authorization": f"Bearer {login.json()['access_token']}"
    }

    # Negative skip
    response = client.get(
        "/expenses/?skip=-1",
        headers=headers
    )

    assert response.status_code == 422

    # Limit greater than 100
    response = client.get(
        "/expenses/?limit=101",
        headers=headers
    )

    assert response.status_code == 422

def test_invalid_sorting(client):
    client.post(
        "/auth/register",
        json={
            "username": "sortinguser",
            "email": "sorting@example.com",
            "password": "testpassword123"
        }
    )

    login = client.post(
        "/auth/login",
        data={
            "username": "sortinguser",
            "password": "testpassword123"
        }
    )

    headers = {
        "Authorization": f"Bearer {login.json()['access_token']}"
    }

    # Invalid sort field
    response = client.get(
        "/expenses/?sort_by=category",
        headers=headers
    )

    assert response.status_code == 422

    # Invalid sorting order
    response = client.get(
        "/expenses/?order=random",
        headers=headers
    )

    assert response.status_code == 422

def test_invalid_date_range(client):
    client.post(
        "/auth/register",
        json={
            "username": "rangeuser",
            "email": "range@example.com",
            "password": "testpassword123"
        }
    )

    login = client.post(
        "/auth/login",
        data={
            "username": "rangeuser",
            "password": "testpassword123"
        }
    )

    headers = {
        "Authorization": f"Bearer {login.json()['access_token']}"
    }

    response = client.get(
        "/expenses/?start_date=2026-12-31&end_date=2026-12-01",
        headers=headers
    )

    assert response.status_code == 400
    assert response.json()["detail"] == (
        "start_date cannot be later than end_date"
    )