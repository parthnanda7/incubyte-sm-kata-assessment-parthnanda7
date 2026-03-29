class TestSalaryCalculation:
    """Tests for GET /employees/{employee_id}/salary"""

    def test_salary_calculation_returns_200(self, client, sample_employee_data):
        created = client.post("/employees/", json=sample_employee_data).json()["data"]
        response = client.get(f"/employees/{created['id']}/salary")
        assert response.status_code == 200

    def test_salary_calculation_response_has_standard_envelope(self, client, sample_employee_data):
        created = client.post("/employees/", json=sample_employee_data).json()["data"]
        data = client.get(f"/employees/{created['id']}/salary").json()
        assert data["status"] == "success"
        assert data["error"] is None
        assert data["data"] is not None

    def test_salary_calculation_response_has_required_fields(self, client, sample_employee_data):
        created = client.post("/employees/", json=sample_employee_data).json()["data"]
        data = client.get(f"/employees/{created['id']}/salary").json()["data"]
        assert "employee_id" in data
        assert "gross_salary" in data
        assert "tds" in data
        assert "net_salary" in data

    def test_salary_calculation_india_tds_is_10_percent(self, client):
        employee = client.post("/employees/", json={
            "full_name": "Parth Nanda",
            "job_title": "Software Engineer",
            "country": "India",
            "salary": 80000.0,
        }).json()["data"]
        data = client.get(f"/employees/{employee['id']}/salary").json()["data"]
        assert data["tds"] == 8000.0

    def test_salary_calculation_india_net_salary_is_gross_minus_tds(self, client):
        employee = client.post("/employees/", json={
            "full_name": "Parth Nanda",
            "job_title": "Software Engineer",
            "country": "India",
            "salary": 80000.0,
        }).json()["data"]
        data = client.get(f"/employees/{employee['id']}/salary").json()["data"]
        assert data["gross_salary"] == 80000.0
        assert data["net_salary"] == 72000.0

    def test_salary_calculation_usa_tds_is_12_percent(self, client):
        employee = client.post("/employees/", json={
            "full_name": "John Doe",
            "job_title": "Software Engineer",
            "country": "United States",
            "salary": 100000.0,
        }).json()["data"]
        data = client.get(f"/employees/{employee['id']}/salary").json()["data"]
        assert data["tds"] == 12000.0

    def test_salary_calculation_usa_net_salary_is_gross_minus_tds(self, client):
        employee = client.post("/employees/", json={
            "full_name": "John Doe",
            "job_title": "Software Engineer",
            "country": "United States",
            "salary": 100000.0,
        }).json()["data"]
        data = client.get(f"/employees/{employee['id']}/salary").json()["data"]
        assert data["gross_salary"] == 100000.0
        assert data["net_salary"] == 88000.0

    def test_salary_calculation_other_country_has_no_tds(self, client):
        employee = client.post("/employees/", json={
            "full_name": "Jane Smith",
            "job_title": "Designer",
            "country": "Germany",
            "salary": 60000.0,
        }).json()["data"]
        data = client.get(f"/employees/{employee['id']}/salary").json()["data"]
        assert data["tds"] == 0.0

    def test_salary_calculation_other_country_net_equals_gross(self, client):
        employee = client.post("/employees/", json={
            "full_name": "Jane Smith",
            "job_title": "Designer",
            "country": "Germany",
            "salary": 60000.0,
        }).json()["data"]
        data = client.get(f"/employees/{employee['id']}/salary").json()["data"]
        assert data["net_salary"] == data["gross_salary"]

    def test_salary_calculation_employee_not_found_returns_404(self, client):
        non_existent_id = "00000000-0000-0000-0000-000000000000"
        response = client.get(f"/employees/{non_existent_id}/salary")
        assert response.status_code == 404

    def test_salary_calculation_not_found_uses_standard_error_envelope(self, client):
        non_existent_id = "00000000-0000-0000-0000-000000000000"
        data = client.get(f"/employees/{non_existent_id}/salary").json()
        assert data["status"] == "error"
        assert data["data"] is None
        assert data["error"]["code"] == "EMPLOYEE_NOT_FOUND"

    def test_salary_calculation_invalid_id_format_returns_422(self, client):
        response = client.get("/employees/not-a-valid-uuid/salary")
        assert response.status_code == 422

    def test_salary_calculation_response_employee_id_matches(self, client, sample_employee_data):
        created = client.post("/employees/", json=sample_employee_data).json()["data"]
        data = client.get(f"/employees/{created['id']}/salary").json()["data"]
        assert data["employee_id"] == created["id"]

    def test_salary_calculation_zero_salary_has_zero_tds_and_net(self, client):
        employee = client.post("/employees/", json={
            "full_name": "Parth Nanda",
            "job_title": "Software Engineer",
            "country": "India",
            "salary": 0,
        }).json()["data"]
        data = client.get(f"/employees/{employee['id']}/salary").json()["data"]
        assert data["tds"] == 0.0
        assert data["net_salary"] == 0.0

    def test_salary_calculation_india_country_is_case_insensitive(self, client):
        employee = client.post("/employees/", json={
            "full_name": "Parth Nanda",
            "job_title": "Software Engineer",
            "country": "india",
            "salary": 80000.0,
        }).json()["data"]
        data = client.get(f"/employees/{employee['id']}/salary").json()["data"]
        assert data["tds"] == 8000.0
        assert data["net_salary"] == 72000.0

    def test_salary_calculation_usa_country_is_case_insensitive(self, client):
        employee = client.post("/employees/", json={
            "full_name": "John Doe",
            "job_title": "Software Engineer",
            "country": "united states",
            "salary": 100000.0,
        }).json()["data"]
        data = client.get(f"/employees/{employee['id']}/salary").json()["data"]
        assert data["tds"] == 12000.0
        assert data["net_salary"] == 88000.0
