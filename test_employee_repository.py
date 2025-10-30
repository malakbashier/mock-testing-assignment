import unittest
from unittest.mock import patch, MagicMock
from employee_repository import EmployeeRepository

class TestEmployeeRepository(unittest.TestCase):

    @patch("requests.get")
    def test_successful_retrieval(self, mock_get):
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = [
            {"id": 3, "name": "Alice"},
            {"id": 1, "name": "Bob"},
            {"id": 2, "name": "Charlie"}
        ]
        mock_get.return_value = mock_response

        repo = EmployeeRepository("http://fakeapi.com")
        employees = repo.get_employees()

        self.assertEqual(len(employees), 3)
        self.assertEqual(employees[0]["name"], "Bob")  # id=1

    @patch("requests.get")
    def test_sorting_by_id(self, mock_get):
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = [
            {"id": 3, "name": "Alice"},
            {"id": 1, "name": "Bob"},
            {"id": 2, "name": "Charlie"}
        ]
        mock_get.return_value = mock_response

        repo = EmployeeRepository("http://fakeapi.com")
        employees = repo.get_employees()

        ids = [emp["id"] for emp in employees]
        self.assertEqual(ids, [1, 2, 3])

    @patch("requests.get")
    def test_error_handling(self, mock_get):
        mock_response = MagicMock()
        mock_response.status_code = 404
        mock_get.return_value = mock_response

        repo = EmployeeRepository("http://fakeapi.com")

        with self.assertRaises(Exception):
            repo.get_employees()

if __name__ == "__main__":
    unittest.main()
