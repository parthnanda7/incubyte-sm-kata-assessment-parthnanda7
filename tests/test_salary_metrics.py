class TestSalaryMetrics:
    """Tests for salary metrics endpoints"""

    def test_country_metrics_returns_200(self, client, sample_employee_data):
        client.post("/employees/", json=sample_employee_data)
        response = client.get("/metrics/country/India")
        assert response.status_code == 200

    def test_country_metrics_response_has_standard_envelope(self, client, sample_employee_data):
        client.post("/employees/", json=sample_employee_data)
        data = client.get("/metrics/country/India").json()
        assert data["status"] == "success"
        assert data["error"] is None
        assert data["data"] is not None

    def test_country_metrics_fields(self, client, sample_employee_data):
        client.post("/employees/", json=sample_employee_data)
        data = client.get("/metrics/country/India").json()["data"]
        assert "country" in data
        assert "min_salary" in data
        assert "max_salary" in data
        assert "avg_salary" in data

    def test_country_metrics_correct_values(self, client):
        client.post("/employees/", json={"full_name": "A", "job_title": "X", "country": "India", "salary": 50000})
        client.post("/employees/", json={"full_name": "B", "job_title": "Y", "country": "India", "salary": 100000})
        data = client.get("/metrics/country/India").json()["data"]
        assert data["min_salary"] == 50000
        assert data["max_salary"] == 100000
        assert data["avg_salary"] == 75000

    def test_country_metrics_case_insensitive(self, client):
        client.post("/employees/", json={"full_name": "A", "job_title": "X", "country": "india", "salary": 50000})
        client.post("/employees/", json={"full_name": "B", "job_title": "Y", "country": "INDIA", "salary": 100000})
        data = client.get("/metrics/country/India").json()["data"]
        assert data["min_salary"] == 50000
        assert data["max_salary"] == 100000
        assert data["avg_salary"] == 75000

    def test_country_metrics_404_uses_standard_error_envelope(self, client):
        data = client.get("/metrics/country/Atlantis").json()
        assert data["status"] == "error"
        assert data["data"] is None
        assert data["error"]["code"] == "NO_METRICS_FOUND_FOR_THE_COUNTRY"

    def test_job_title_metrics_returns_200(self, client, sample_employee_data):
        client.post("/employees/", json=sample_employee_data)
        response = client.get("/metrics/job/Software Engineer")
        assert response.status_code == 200

    def test_job_title_metrics_response_has_standard_envelope(self, client, sample_employee_data):
        client.post("/employees/", json=sample_employee_data)
        data = client.get("/metrics/job/Software Engineer").json()
        assert data["status"] == "success"
        assert data["error"] is None
        assert data["data"] is not None

    def test_job_title_metrics_fields(self, client, sample_employee_data):
        client.post("/employees/", json=sample_employee_data)
        data = client.get("/metrics/job/Software Engineer").json()["data"]
        assert "job_title" in data
        assert "avg_salary" in data

    def test_job_title_metrics_correct_value(self, client):
        client.post("/employees/", json={"full_name": "A", "job_title": "Engineer", "country": "India", "salary": 50000})
        client.post("/employees/", json={"full_name": "B", "job_title": "Engineer", "country": "USA", "salary": 100000})
        data = client.get("/metrics/job/Engineer").json()["data"]
        assert data["avg_salary"] == 75000

    def test_job_title_metrics_case_insensitive(self, client):
        client.post("/employees/", json={"full_name": "A", "job_title": "engineer", "country": "India", "salary": 50000})
        client.post("/employees/", json={"full_name": "B", "job_title": "ENGINEER", "country": "USA", "salary": 100000})
        data = client.get("/metrics/job/Engineer").json()["data"]
        assert data["avg_salary"] == 75000

    def test_job_title_metrics_404_uses_standard_error_envelope(self, client):
        data = client.get("/metrics/job/Astronaut").json()
        assert data["status"] == "error"
        assert data["data"] is None
        assert data["error"]["code"] == "NO_METRICS_FOUND_FOR_THE_JOB_TITLE"

    def test_job_title_metrics_db_failure(self, mocker, client):
        # Patch the metrics service to raise Exception for job title
        mocker.patch("app.services.metrics.get_job_title_metrics", side_effect=Exception("DB Failure"))
        response = client.get("/metrics/job/Engineer")
        assert response.status_code == 500
        data = response.json()
        assert data["status"] == "error"
        assert data["error"] is not None
        assert "DB Failure" in data["error"]["message"]

    def test_country_metrics_includes_zero_salary(self, client):
        client.post("/employees/", json={"full_name": "A", "job_title": "X", "country": "India", "salary": 0})
        client.post("/employees/", json={"full_name": "B", "job_title": "Y", "country": "India", "salary": 100000})
        data = client.get("/metrics/country/India").json()["data"]
        assert data["min_salary"] == 0
        assert data["max_salary"] == 100000
        assert data["avg_salary"] == 50000

    def test_country_metrics_single_employee(self, client):
        client.post("/employees/", json={"full_name": "A", "job_title": "X", "country": "India", "salary": 42000})
        data = client.get("/metrics/country/India").json()["data"]
        assert data["min_salary"] == 42000
        assert data["max_salary"] == 42000
        assert data["avg_salary"] == 42000

    def test_job_title_metrics_includes_zero_salary(self, client):
        client.post("/employees/", json={"full_name": "A", "job_title": "Engineer", "country": "India", "salary": 0})
        client.post("/employees/", json={"full_name": "B", "job_title": "Engineer", "country": "USA", "salary": 100000})
        data = client.get("/metrics/job/Engineer").json()["data"]
        assert data["avg_salary"] == 50000

    def test_job_title_metrics_single_employee(self, client):
        client.post("/employees/", json={"full_name": "A", "job_title": "Engineer", "country": "India", "salary": 42000})
        data = client.get("/metrics/job/Engineer").json()["data"]
        assert data["avg_salary"] == 42000

    def test_country_metrics_large_dataset(self, client):
        # Insert 100 employees for India with incremental salaries
        for i in range(100):
            client.post("/employees/", json={
                "full_name": f"Emp{i}",
                "job_title": "Engineer",
                "country": "India",
                "salary": 1000 + i
            })
        data = client.get("/metrics/country/India").json()["data"]
        assert data["min_salary"] == 1000
        assert data["max_salary"] == 1099
        assert data["avg_salary"] == 1049.5

    def test_job_title_metrics_precision(self, client):
        client.post("/employees/", json={"full_name": "A", "job_title": "Tester", "country": "India", "salary": 10000})
        client.post("/employees/", json={"full_name": "B", "job_title": "Tester", "country": "India", "salary": 10001})
        data = client.get("/metrics/job/Tester").json()["data"]
        # Should be 10000.5, check for float precision
        assert round(data["avg_salary"], 2) == 10000.5

    def test_salary_metrics_db_failure(self, mocker, client):
        # Patch the metrics service to raise Exception
        mocker.patch("app.services.metrics.get_country_metrics", side_effect=Exception("DB Failure"))
        response = client.get("/metrics/country/India")
        assert response.status_code == 500
        data = response.json()
        assert data["status"] == "error"
        assert data["error"] is not None
        assert "DB Failure" in data["error"]["message"]
