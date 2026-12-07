"""
Export Service

Exports NovaFlow data to CSV files.

Standalone module: it only reads through the existing repositories and
writes CSV files with the Python standard library. Nothing in the app
imports it (not main.py, not any dialog), so the main app works exactly
as before even if this module is removed or fails.
"""
import csv
import os

from models.employee_repository import EmployeeRepository
from utils.logger import setup_logger

logger = setup_logger(__name__)


class ExportService:
    """
    Service for exporting data to CSV files.

    Each export method returns the number of data rows written.
    A file with no matching rows still gets its header row.
    """

    EMPLOYEE_COLUMNS = [
        "person_id",
        "name",
        "email",
        "person_type",
        "department_name",
        "phone",
        "is_active",
        "supervisor_name",
        "salary_rate",
    ]

    def __init__(self, employee_repo=None):
        """
        Args:
            employee_repo: Optional repository to use (for testing).
                Defaults to the real EmployeeRepository.
        """
        self.employee_repo = employee_repo or EmployeeRepository()

    def export_employees(self, filepath, **filters):
        """
        Export employees to a CSV file.

        Args:
            filepath: Path of the CSV file to write.
            **filters: Same filters as EmployeeRepository.get_all
                (department_id, supervisor_id, person_type,
                is_active, search_term).

        Returns:
            int: Number of employee rows written (header not counted).
        """
        employees = self.employee_repo.get_all(**filters)
        return self._write_csv(filepath, self.EMPLOYEE_COLUMNS, employees)

    @staticmethod
    def _write_csv(filepath, columns, rows):
        """
        Write rows of dicts to a CSV file.

        Args:
            filepath: Path of the CSV file to write.
            columns: Column names, also used as the header row.
            rows: List of dicts, one per data row.

        Returns:
            int: Number of data rows written (header not counted).
        """
        directory = os.path.dirname(filepath)
        if directory:
            os.makedirs(directory, exist_ok=True)

        count = 0
        with open(filepath, "w", newline="", encoding="utf-8") as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=columns)
            writer.writeheader()
            for row in rows:
                writer.writerow({
                    column: ExportService._clean_value(row.get(column))
                    for column in columns
                })
                count += 1

        logger.info(f"Exported {count} rows to {filepath}")
        return count

    @staticmethod
    def _clean_value(value):
        """
        Convert one value for CSV output.

        None becomes an empty cell; anything else becomes text,
        so dates and money values survive the export unchanged.
        """
        if value is None:
            return ""
        return str(value)
