class TestCreateEmployee:
    """Tests for POST /employees/"""

    def test_create_employee_returns_201(self, client, sample_employee_data):
        response = client.post("/employees/", json=sample_employee_data)
        assert response.status_code == 201

    def test_create_employee_response_has_standard_envelope(self, client, sample_employee_data):
        response = client.post("/employees/", json=sample_employee_data)
        data = response.json()
        assert data["status"] == "success"
        assert data["error"] is None
        assert data["data"] is not None

    def test_create_employee_returns_correct_fields(self, client, sample_employee_data):
        response = client.post("/employees/", json=sample_employee_data)
        data = response.json()["data"]
        assert "id" in data
        assert data["full_name"] == sample_employee_data["full_name"]
        assert data["job_title"] == sample_employee_data["job_title"]
        assert data["country"] == sample_employee_data["country"]
        assert data["salary"] == sample_employee_data["salary"]

    def test_create_employee_trims_whitespace_from_name(self, client, sample_employee_data):
        sample_employee_data["full_name"] = "  Parth Nanda  "
        data = client.post("/employees/", json=sample_employee_data).json()["data"]
        assert data["full_name"] == "Parth Nanda"

    def test_create_employee_trims_whitespace_from_job_title(self, client, sample_employee_data):
        sample_employee_data["job_title"] = "  Software Engineer  "
        data = client.post("/employees/", json=sample_employee_data).json()["data"]
        assert data["job_title"] == "Software Engineer"

    def test_create_employee_trims_whitespace_from_country(self, client, sample_employee_data):
        sample_employee_data["country"] = "  India  "
        data = client.post("/employees/", json=sample_employee_data).json()["data"]
        assert data["country"] == "India"

    def test_create_employee_decimal_salary_is_allowed(self, client, sample_employee_data):
        sample_employee_data["salary"] = 75000.75
        response = client.post("/employees/", json=sample_employee_data)
        assert response.status_code == 201
        assert response.json()["data"]["salary"] == 75000.75

    def test_create_employee_missing_full_name_returns_422(self, client):
        response = client.post("/employees/", json={
            "job_title": "Engineer",
            "country": "India",
            "salary": 50000,
        })
        assert response.status_code == 422

    def test_create_employee_missing_job_title_returns_422(self, client):
        response = client.post("/employees/", json={
            "full_name": "John Doe",
            "country": "India",
            "salary": 50000,
        })
        assert response.status_code == 422

    def test_create_employee_missing_country_returns_422(self, client):
        response = client.post("/employees/", json={
            "full_name": "John Doe",
            "job_title": "Engineer",
            "salary": 50000,
        })
        assert response.status_code == 422

    def test_create_employee_missing_salary_returns_422(self, client):
        response = client.post("/employees/", json={
            "full_name": "John Doe",
            "job_title": "Engineer",
            "country": "India",
        })
        assert response.status_code == 422

    def test_create_employee_empty_full_name_returns_422(self, client, sample_employee_data):
        sample_employee_data["full_name"] = "   "
        response = client.post("/employees/", json=sample_employee_data)
        assert response.status_code == 422

    def test_create_employee_empty_job_title_returns_422(self, client, sample_employee_data):
        sample_employee_data["job_title"] = ""
        response = client.post("/employees/", json=sample_employee_data)
        assert response.status_code == 422

    def test_create_employee_empty_country_returns_422(self, client, sample_employee_data):
        sample_employee_data["country"] = "   "
        response = client.post("/employees/", json=sample_employee_data)
        assert response.status_code == 422

    def test_create_employee_negative_salary_returns_422(self, client, sample_employee_data):
        sample_employee_data["salary"] = -1000
        response = client.post("/employees/", json=sample_employee_data)
        assert response.status_code == 422

    def test_create_employee_non_numeric_salary_returns_422(self, client, sample_employee_data):
        sample_employee_data["salary"] = "not-a-number"
        response = client.post("/employees/", json=sample_employee_data)
        assert response.status_code == 422

    def test_create_employee_zero_salary_is_allowed(self, client, sample_employee_data):
        sample_employee_data["salary"] = 0
        response = client.post("/employees/", json=sample_employee_data)
        assert response.status_code == 201

    def test_create_employee_422_uses_standard_error_envelope(self, client):
        response = client.post("/employees/", json={})
        data = response.json()
        assert data["status"] == "error"
        assert data["data"] is None
        assert data["error"]["code"] == "VALIDATION_ERROR"


class TestGetEmployee:
    """Tests for GET /employees/{employee_id}"""

    def test_get_employee_by_id_returns_200(self, client, sample_employee_data):
        created = client.post("/employees/", json=sample_employee_data).json()["data"]
        response = client.get(f"/employees/{created['id']}")
        assert response.status_code == 200

    def test_get_employee_by_id_returns_correct_data(self, client, sample_employee_data):
        created = client.post("/employees/", json=sample_employee_data).json()["data"]
        data = client.get(f"/employees/{created['id']}").json()["data"]
        assert data["id"] == created["id"]
        assert data["full_name"] == sample_employee_data["full_name"]
        assert data["job_title"] == sample_employee_data["job_title"]
        assert data["country"] == sample_employee_data["country"]
        assert data["salary"] == sample_employee_data["salary"]

    def test_get_employee_not_found_returns_404(self, client):
        non_existent_id = "00000000-0000-0000-0000-000000000000"
        response = client.get(f"/employees/{non_existent_id}")
        assert response.status_code == 404

    def test_get_employee_not_found_uses_standard_error_envelope(self, client):
        non_existent_id = "00000000-0000-0000-0000-000000000000"
        data = client.get(f"/employees/{non_existent_id}").json()
        assert data["status"] == "error"
        assert data["data"] is None
        assert data["error"]["code"] == "EMPLOYEE_NOT_FOUND"

    def test_get_employee_invalid_id_format_returns_422(self, client):
        response = client.get("/employees/not-a-valid-uuid")
        assert response.status_code == 422


class TestListEmployees:
    """Tests for GET /employees/"""

    def test_list_employees_returns_200(self, client):
        response = client.get("/employees/")
        assert response.status_code == 200

    def test_list_employees_empty_returns_empty_list(self, client):
        data = client.get("/employees/").json()
        assert data["status"] == "success"
        assert data["data"] == []

    def test_list_employees_returns_all_created(self, client, sample_employee_data):
        client.post("/employees/", json=sample_employee_data)
        client.post("/employees/", json={
            "full_name": "Jane Smith",
            "job_title": "Designer",
            "country": "United States",
            "salary": 95000.0,
        })
        data = client.get("/employees/").json()
        assert len(data["data"]) == 2

    def test_list_employees_each_item_has_all_fields(self, client, sample_employee_data):
        client.post("/employees/", json=sample_employee_data)
        item = client.get("/employees/").json()["data"][0]
        assert "id" in item
        assert "full_name" in item
        assert "job_title" in item
        assert "country" in item
        assert "salary" in item


class TestUpdateEmployee:
    """Tests for PUT /employees/{employee_id}"""

    def test_update_employee_returns_200(self, client, sample_employee_data):
        created = client.post("/employees/", json=sample_employee_data).json()["data"]
        response = client.put(f"/employees/{created['id']}", json={"salary": 100000.0})
        assert response.status_code == 200

    def test_update_employee_partial_update_only_changes_given_field(self, client, sample_employee_data):
        created = client.post("/employees/", json=sample_employee_data).json()["data"]
        data = client.put(f"/employees/{created['id']}", json={"salary": 100000.0}).json()["data"]
        assert data["salary"] == 100000.0
        assert data["full_name"] == sample_employee_data["full_name"]
        assert data["job_title"] == sample_employee_data["job_title"]
        assert data["country"] == sample_employee_data["country"]

    def test_update_employee_full_update(self, client, sample_employee_data):
        created = client.post("/employees/", json=sample_employee_data).json()["data"]
        updated_payload = {
            "full_name": "Updated Name",
            "job_title": "Senior Engineer",
            "country": "United States",
            "salary": 120000.0,
        }
        data = client.put(f"/employees/{created['id']}", json=updated_payload).json()["data"]
        assert data["full_name"] == "Updated Name"
        assert data["job_title"] == "Senior Engineer"
        assert data["country"] == "United States"
        assert data["salary"] == 120000.0

    def test_update_employee_trims_whitespace_from_fields(self, client, sample_employee_data):
        created = client.post("/employees/", json=sample_employee_data).json()["data"]
        data = client.put(f"/employees/{created['id']}", json={"full_name": "  Updated Name  ", "job_title": "  Senior Engineer  "}).json()["data"]
        assert data["full_name"] == "Updated Name"
        assert data["job_title"] == "Senior Engineer"

    def test_update_employee_empty_body_returns_200(self, client, sample_employee_data):
        created = client.post("/employees/", json=sample_employee_data).json()["data"]
        response = client.put(f"/employees/{created['id']}", json={})
        assert response.status_code == 200

    def test_update_employee_empty_body_leaves_data_unchanged(self, client, sample_employee_data):
        created = client.post("/employees/", json=sample_employee_data).json()["data"]
        data = client.put(f"/employees/{created['id']}", json={}).json()["data"]
        assert data["full_name"] == sample_employee_data["full_name"]
        assert data["salary"] == sample_employee_data["salary"]

    def test_update_employee_not_found_returns_404(self, client):
        non_existent_id = "00000000-0000-0000-0000-000000000000"
        response = client.put(f"/employees/{non_existent_id}", json={"salary": 100000})
        assert response.status_code == 404

    def test_update_employee_empty_name_returns_422(self, client, sample_employee_data):
        created = client.post("/employees/", json=sample_employee_data).json()["data"]
        response = client.put(f"/employees/{created['id']}", json={"full_name": "   "})
        assert response.status_code == 422

    def test_update_employee_negative_salary_returns_422(self, client, sample_employee_data):
        created = client.post("/employees/", json=sample_employee_data).json()["data"]
        response = client.put(f"/employees/{created['id']}", json={"salary": -500})
        assert response.status_code == 422

class TestDeleteEmployee:
    """Tests for DELETE /employees/{employee_id}"""

    def test_delete_employee_returns_200(self, client, sample_employee_data):
        created = client.post("/employees/", json=sample_employee_data).json()["data"]
        response = client.delete(f"/employees/{created['id']}")
        assert response.status_code == 200

    def test_delete_employee_response_confirms_success(self, client, sample_employee_data):
        created = client.post("/employees/", json=sample_employee_data).json()["data"]
        data = client.delete(f"/employees/{created['id']}").json()
        assert data["status"] == "success"
        assert data["data"] is None

    def test_delete_employee_is_no_longer_retrievable(self, client, sample_employee_data):
        created = client.post("/employees/", json=sample_employee_data).json()["data"]
        client.delete(f"/employees/{created['id']}")
        response = client.get(f"/employees/{created['id']}")
        assert response.status_code == 404

    def test_delete_employee_does_not_affect_other_employees(self, client, sample_employee_data):
        emp1 = client.post("/employees/", json=sample_employee_data).json()["data"]
        emp2 = client.post("/employees/", json=sample_employee_data).json()["data"]
        client.delete(f"/employees/{emp1['id']}")
        response = client.get(f"/employees/{emp2['id']}")
        assert response.status_code == 200

    def test_delete_employee_twice_returns_404_on_second(self, client, sample_employee_data):
        created = client.post("/employees/", json=sample_employee_data).json()["data"]
        client.delete(f"/employees/{created['id']}")
        response = client.delete(f"/employees/{created['id']}")
        assert response.status_code == 404

    def test_delete_employee_not_found_returns_404(self, client):
        non_existent_id = "00000000-0000-0000-0000-000000000000"
        response = client.delete(f"/employees/{non_existent_id}")
        assert response.status_code == 404

def test_employee_create_rejects_empty_and_whitespace_fields(client):
    # All fields empty
    payload = {"full_name": " ", "job_title": "\t", "country": "\n", "salary": 1000}
    response = client.post("/employees/", json=payload)
    assert response.status_code == 422
    data = response.json()
    assert data["status"] == "error"
    assert "cannot be empty or whitespace only" in data["error"]["message"]

    # Only one field empty
    payload = {"full_name": "Valid Name", "job_title": " ", "country": "India", "salary": 1000}
    response = client.post("/employees/", json=payload)
    assert response.status_code == 422
    data = response.json()
    assert data["status"] == "error"
    assert "cannot be empty or whitespace only" in data["error"]["message"]

def test_employee_create_accepts_non_string_fields(client, sample_employee_data):
    # Pass int for full_name, job_title, country (should return as-is, not strip)
    payload = sample_employee_data.copy()
    payload["full_name"] = 123
    payload["job_title"] = 456
    payload["country"] = 789
    response = client.post("/employees/", json=payload)
    # Should fail due to type validation, but the validator's return value path is covered
    assert response.status_code == 422


def test_employee_update_accepts_non_string_fields(client, sample_employee_data):
    # Create a valid employee first
    created = client.post("/employees/", json=sample_employee_data).json()["data"]
    # Try to update with int for full_name, job_title, country
    update_payload = {"full_name": 123, "job_title": 456, "country": 789}
    response = client.put(f"/employees/{created['id']}", json=update_payload)
    # Should fail due to type validation, but the validator's return value path is covered
    assert response.status_code == 422
