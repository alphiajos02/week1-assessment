import csv
import json
import os
from datetime import datetime, date


class DataLoader:

    @staticmethod
    def load_csv(filepath: str):
        if not os.path.exists(filepath):
            raise FileNotFoundError("CSV file not found")

        data = []
        with open(filepath, "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                row["emp_id"] = int(row["emp_id"])
                row["department_id"] = int(row["department_id"])
                row["salary"] = int(row["salary"])
                data.append(row)

        return data

    @staticmethod
    def load_json(filepath: str):
        if not os.path.exists(filepath):
            raise FileNotFoundError("JSON file not found")

        with open(filepath, "r") as file:
            return json.load(file)


class EmployeeAnalyzer:

    def __init__(self, employees, departments):
        self.employees = employees
        self.departments = departments

    def get_active_employees(self):
        return [e for e in self.employees if e["status"] == "active"]

    def department_summary(self):
        result = []
        active = self.get_active_employees()

        for dept in self.departments:
            dept_id = dept["id"]
            dept_emps = [e for e in active if e["department_id"] == dept_id]

            count = len(dept_emps)
            total_salary = sum(e["salary"] for e in dept_emps)

            avg_salary = total_salary / count if count > 0 else 0
            budget_util = (total_salary / dept["budget"]) * 100 if dept["budget"] > 0 else 0

            result.append({
                "department_id": dept_id,
                "department_name": dept["name"],
                "headcount": count,
                "average_salary": round(avg_salary, 2),
                "budget": dept["budget"],
                "budget_utilization": round(budget_util, 2)
            })

        return result

    def salary_statistics(self):
        salaries = [e["salary"] for e in self.employees]

        salaries.sort()
        avg = sum(salaries) / len(salaries)

        if len(salaries) % 2 == 1:
            median = salaries[len(salaries)//2]
        else:
            mid = len(salaries)//2
            median = (salaries[mid-1] + salaries[mid]) / 2

        lowest = min(self.employees, key=lambda x: x["salary"])
        highest = max(self.employees, key=lambda x: x["salary"])

        return {
            "min_salary": min(salaries),
            "max_salary": max(salaries),
            "average_salary": round(avg, 2),
            "median_salary": median,
            "lowest_paid_employee": lowest["name"],
            "highest_paid_employee": highest["name"]
        }

    def tenure_analysis(self):
        result = []
        today = date.today()

        for e in self.employees:
            join = datetime.strptime(e["hire_date"], "%Y-%m-%d").date()
            years = (today - join).days / 365

            if years < 2:
                category = "Junior"
            elif years < 5:
                category = "Mid-level"
            else:
                category = "Senior"

            result.append({
                "emp_id": e["emp_id"],
                "name": e["name"],
                "years_of_service": round(years, 1),
                "tenure_category": category
            })

        return result

    def search_employees(self, name=None, department_id=None, status=None):
        result = self.employees

        if name:
            result = [e for e in result if name.lower() in e["name"].lower()]

        if department_id:
            result = [e for e in result if e["department_id"] == department_id]

        if status:
            result = [e for e in result if e["status"] == status]

        return result


class ReportGenerator:

    def __init__(self, analyzer):
        self.analyzer = analyzer

    def generate_json_report(self, filepath):
        data = {
            "summary": {
                "total_employees": len(self.analyzer.employees),
                "active_employees": len(self.analyzer.get_active_employees()),
                "departments": len(self.analyzer.departments)
            },
            "department_summary": self.analyzer.department_summary(),
            "salary_statistics": self.analyzer.salary_statistics(),
            "tenure_analysis": self.analyzer.tenure_analysis()
        }

        with open(filepath, "w") as f:
            json.dump(data, f, indent=4)
    def generate_text_report(self, filepath):
     with open(filepath, "w", encoding="utf-8") as f:
        f.write("EMPLOYEE REPORT\n")
        f.write("=" * 50 + "\n\n")

        f.write("SUMMARY\n")
        f.write("-" * 50 + "\n")
        f.write(f"Total Employees: {len(self.analyzer.employees)}\n")
        f.write(f"Active Employees: {len(self.analyzer.get_active_employees())}\n")
        f.write(f"Departments: {len(self.analyzer.departments)}\n\n")

        f.write("DEPARTMENT SUMMARY\n")
        f.write("-" * 50 + "\n")
        for d in self.analyzer.department_summary():
            f.write(
                f"{d['department_name']} | Headcount: {d['headcount']} | "
                f"Average Salary: {d['average_salary']} | "
                f"Budget Utilization: {d['budget_utilization']}%\n"
            )

        f.write("\nSALARY STATISTICS\n")
        f.write("-" * 50 + "\n")
        stats = self.analyzer.salary_statistics()
        for k, v in stats.items():
            f.write(f"{k}: {v}\n")

        f.write("\nTENURE ANALYSIS\n")
        f.write("-" * 50 + "\n")
        for t in self.analyzer.tenure_analysis():
            f.write(
                f"{t['emp_id']} | {t['name']} | "
                f"{t['years_of_service']} years | {t['tenure_category']}\n"
            )
