"""
Unit tests for the Employee Data Processor.
Run: python -m pytest test_processor.py -v
All tests must pass for full marks.
"""

import os
import json
import pytest
from processor import DataLoader, EmployeeAnalyzer, ReportGenerator


# --- Fixtures ---

@pytest.fixture
def employees():
    return DataLoader.load_csv("employees.csv")

@pytest.fixture
def departments():
    data = DataLoader.load_json("departments.json")
    return data["departments"]

@pytest.fixture
def analyzer(employees, departments):
    return EmployeeAnalyzer(employees, departments)

@pytest.fixture
def reporter(analyzer):
    return ReportGenerator(analyzer)


# --- DataLoader Tests ---

class TestDataLoader:

    def test_load_csv_returns_list(self, employees):
        assert isinstance(employees, list)
        assert len(employees) == 20

    def test_load_csv_correct_keys(self, employees):
        expected_keys = {"emp_id", "name", "department_id", "title", "salary", "hire_date", "status"}
        assert set(employees[0].keys()) == expected_keys

    def test_load_csv_numeric_conversion(self, employees):
        first = employees[0]
        assert isinstance(first["emp_id"], int)
        assert isinstance(first["salary"], int)
        assert isinstance(first["department_id"], int)

    def test_load_csv_string_stripped(self, employees):
        for emp in employees:
            assert emp["name"] == emp["name"].strip()
            assert emp["status"] == emp["status"].strip()

    def test_load_csv_file_not_found(self):
        with pytest.raises(FileNotFoundError):
            DataLoader.load_csv("nonexistent.csv")

    def test_load_json_returns_dict(self, departments):
        assert isinstance(departments, list)
        assert len(departments) == 4

    def test_load_json_file_not_found(self):
        with pytest.raises(FileNotFoundError):
            DataLoader.load_json("nonexistent.json")


# --- EmployeeAnalyzer Tests ---

class TestEmployeeAnalyzer:

    def test_active_employees_count(self, analyzer):
        active = analyzer.get_active_employees()
        assert len(active) == 18  # 20 total minus 2 inactive

    def test_active_employees_no_inactive(self, analyzer):
        active = analyzer.get_active_employees()
        statuses = {e["status"] for e in active}
        assert statuses == {"active"}

    def test_department_summary_structure(self, analyzer):
        summary = analyzer.department_summary()
        assert isinstance(summary, list)
        assert len(summary) == 4
        required_keys = {"department_name", "location", "headcount", "total_salary",
                         "avg_salary", "budget", "budget_utilization"}
        for dept in summary:
            assert required_keys.issubset(set(dept.keys()))

    def test_department_summary_sorted_by_headcount(self, analyzer):
        summary = analyzer.department_summary()
        headcounts = [d["headcount"] for d in summary]
        assert headcounts == sorted(headcounts, reverse=True)

    def test_department_summary_engineering(self, analyzer):
        summary = analyzer.department_summary()
        eng = next(d for d in summary if d["department_name"] == "Engineering")
        assert eng["headcount"] == 7  # 8 in dept 10 minus 1 inactive (Amira)
        assert eng["location"] == "Abu Dhabi"

    def test_salary_statistics_keys(self, analyzer):
        stats = analyzer.salary_statistics()
        required_keys = {"min_salary", "max_salary", "avg_salary", "median_salary",
                         "total_payroll", "highest_paid", "lowest_paid"}
        assert required_keys.issubset(set(stats.keys()))

    def test_salary_statistics_values(self, analyzer):
        stats = analyzer.salary_statistics()
        assert stats["highest_paid"]["name"] == "Vikram Singh"
        assert stats["highest_paid"]["salary"] == 135000
        assert stats["min_salary"] < stats["max_salary"]
        assert stats["min_salary"] <= stats["avg_salary"] <= stats["max_salary"]

    def test_tenure_analysis_structure(self, analyzer):
        tenure = analyzer.tenure_analysis()
        assert isinstance(tenure, list)
        assert len(tenure) == 18  # active only
        required_keys = {"emp_id", "name", "tenure_years", "tenure_class"}
        for t in tenure:
            assert required_keys.issubset(set(t.keys()))

    def test_tenure_analysis_sorted(self, analyzer):
        tenure = analyzer.tenure_analysis()
        years = [t["tenure_years"] for t in tenure]
        assert years == sorted(years, reverse=True)

    def test_tenure_classification(self, analyzer):
        tenure = analyzer.tenure_analysis()
        classes = {t["tenure_class"] for t in tenure}
        assert classes.issubset({"New", "Junior", "Mid", "Senior"})

    def test_search_by_department(self, analyzer):
        results = analyzer.search_employees(department_id=10)
        assert all(e["department_id"] == 10 for e in results)
        assert len(results) > 0

    def test_search_by_name_partial(self, analyzer):
        results = analyzer.search_employees(name="kumar")
        assert len(results) >= 1
        assert any("Kumar" in e["name"] for e in results)

    def test_search_multiple_criteria(self, analyzer):
        results = analyzer.search_employees(department_id=10, status="active")
        assert all(e["department_id"] == 10 and e["status"] == "active" for e in results)

    def test_search_no_results(self, analyzer):
        results = analyzer.search_employees(name="zzzznonexistent")
        assert results == []


# --- ReportGenerator Tests ---

class TestReportGenerator:

    def test_json_report_created(self, reporter, tmp_path):
        outpath = str(tmp_path / "report.json")
        reporter.generate_json_report(outpath)
        assert os.path.exists(outpath)

    def test_json_report_valid(self, reporter, tmp_path):
        outpath = str(tmp_path / "report.json")
        reporter.generate_json_report(outpath)
        with open(outpath) as f:
            data = json.load(f)
        assert "summary" in data
        assert "department_summary" in data
        assert "salary_statistics" in data
        assert "generated_at" in data

    def test_json_report_summary(self, reporter, tmp_path):
        outpath = str(tmp_path / "report.json")
        reporter.generate_json_report(outpath)
        with open(outpath) as f:
            data = json.load(f)
        assert data["summary"]["total_employees"] == 20
        assert data["summary"]["active_employees"] == 18
        assert data["summary"]["departments"] == 4

    def test_text_report_created(self, reporter, tmp_path):
        outpath = str(tmp_path / "report.txt")
        reporter.generate_text_report(outpath)
        assert os.path.exists(outpath)
        content = open(outpath).read()
        assert len(content) > 100  # Should have meaningful content


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
