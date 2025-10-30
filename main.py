from employee_repository import EmployeeRepository

# Fake API URL (not used because we replace data manually)
repo = EmployeeRepository("http://fakeapi.com")

# Mock employee data (same as assignment)
employees = [
    {"id": 3, "name": "Alice", "position": "Developer"},
    {"id": 1, "name": "Bob", "position": "Manager"},
    {"id": 2, "name": "Charlie", "position": "Designer"}
]

# Sort manually, like the repository would
sorted_employees = sorted(employees, key=lambda x: x["id"])

print("Expected Output")
print("After sorting by ID, the order should be:")

for emp in sorted_employees:
    print(f"{sorted_employees.index(emp)+1}. {emp['name']} (id: {emp['id']})")
