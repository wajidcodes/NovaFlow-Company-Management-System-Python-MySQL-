"""
NovaFlow CSV export runner.

Standalone command-line runner for the CSV export feature:

    python export_data.py
    python export_data.py --only employees orders
    python export_data.py --output-dir my_exports

It exports employees, orders and products to CSV files using
services.export_service.ExportService. It only reads through the
existing repositories and writes CSV files, so the main app
(main.py) is untouched and works exactly as before.

Requires the same database setup as the main app: copy
.env.example to .env and fill in the database details first.
"""

import argparse
import os
import sys

from dotenv import load_dotenv

from services.export_service import ExportService
from utils.logger import setup_logger

logger = setup_logger(__name__)

DEFAULT_OUTPUT_DIR = "exports"

EXPORTS = {
    "employees": ("employees.csv", "export_employees"),
    "orders": ("orders.csv", "export_orders"),
    "products": ("products.csv", "export_products"),
}


def parse_args(argv=None):
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Export NovaFlow employees, orders and products to CSV files."
    )
    parser.add_argument(
        "--output-dir",
        default=DEFAULT_OUTPUT_DIR,
        help=f"Folder to write the CSV files into (default: {DEFAULT_OUTPUT_DIR}).",
    )
    parser.add_argument(
        "--only",
        nargs="+",
        choices=list(EXPORTS),
        default=list(EXPORTS),
        help="Which data to export (default: all three).",
    )
    return parser.parse_args(argv)


def run_export(output_dir, only):
    """Export the requested tables and return {name: rows written}."""
    service = ExportService()
    results = {}
    for name in only:
        filename, method_name = EXPORTS[name]
        filepath = os.path.join(output_dir, filename)
        export_method = getattr(service, method_name)
        results[name] = export_method(filepath)
    return results


def main(argv=None):
    """Run the export and print a short summary."""
    load_dotenv()
    args = parse_args(argv)
    results = run_export(args.output_dir, args.only)
    for name, count in results.items():
        filename, _ = EXPORTS[name]
        filepath = os.path.join(args.output_dir, filename)
        print(f"{name}: {count} rows -> {filepath}")
        logger.info(f"Exported {count} {name} rows to {filepath}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
