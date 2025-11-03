#!/usr/bin/env python3
"""
JSON to XLSX Converter for OM Comparables

Converts comparables_data.json to Excel (.xlsx) format with two sheets:
- Properties: Main property data
- Units: Unit-by-unit details

Requires: openpyxl
Install: pip install openpyxl
"""

import json
import sys
from pathlib import Path
from datetime import datetime

try:
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment
    from openpyxl.utils import get_column_letter
except ImportError:
    print("Error: openpyxl is not installed.")
    print("Please install it with: pip install openpyxl")
    sys.exit(1)


def load_json(json_path: Path) -> dict:
    """Load JSON data from file"""
    try:
        with open(json_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: JSON file not found at {json_path}")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON file - {e}")
        sys.exit(1)


def create_properties_sheet(wb: Workbook, properties: list) -> None:
    """Create Properties sheet with main property data"""
    ws = wb.active
    ws.title = "Properties"

    # Define headers
    headers = [
        "Property Name",
        "Full Address",
        "Property Type",
        "Total Units",
        "Total Square Feet",
        "Year Built",
        "Year Renovated",
        "Occupancy Rate",
        "Distance from Subject",
        "Notes",
        "Source Document"
    ]

    # Style for headers
    header_font = Font(bold=True, color="FFFFFF")
    header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
    header_alignment = Alignment(horizontal="center", vertical="center")

    # Write headers
    for col_num, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col_num)
        cell.value = header
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = header_alignment

    # Write data rows
    for row_num, prop in enumerate(properties, 2):
        ws.cell(row=row_num, column=1).value = prop.get('property_name', '')
        ws.cell(row=row_num, column=2).value = prop.get('full_address', '')

        basic_info = prop.get('basic_info', {})
        ws.cell(row=row_num, column=3).value = basic_info.get('property_type', '')
        ws.cell(row=row_num, column=4).value = basic_info.get('total_units', '')
        ws.cell(row=row_num, column=5).value = basic_info.get('total_square_feet', '')
        ws.cell(row=row_num, column=6).value = basic_info.get('year_built', '')
        ws.cell(row=row_num, column=7).value = basic_info.get('year_renovated', '')
        ws.cell(row=row_num, column=8).value = basic_info.get('occupancy_rate', '')

        ws.cell(row=row_num, column=9).value = prop.get('distance_from_subject', '')
        ws.cell(row=row_num, column=10).value = prop.get('notes', '')
        ws.cell(row=row_num, column=11).value = prop.get('source_document', '')

    # Auto-adjust column widths
    for col_num in range(1, len(headers) + 1):
        column_letter = get_column_letter(col_num)
        max_length = 0
        for cell in ws[column_letter]:
            try:
                if len(str(cell.value)) > max_length:
                    max_length = len(str(cell.value))
            except:
                pass
        adjusted_width = min(max_length + 2, 50)
        ws.column_dimensions[column_letter].width = adjusted_width


def create_units_sheet(wb: Workbook, properties: list) -> None:
    """Create Units sheet with unit-by-unit details"""
    ws = wb.create_sheet("Units")

    # Define headers
    headers = [
        "Property Name",
        "Unit Type",
        "Square Feet",
        "Rent"
    ]

    # Style for headers
    header_font = Font(bold=True, color="FFFFFF")
    header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
    header_alignment = Alignment(horizontal="center", vertical="center")

    # Write headers
    for col_num, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col_num)
        cell.value = header
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = header_alignment

    # Write data rows
    row_num = 2
    for prop in properties:
        property_name = prop.get('property_name', '')
        units_detail = prop.get('units_detail', [])

        if units_detail:
            for unit in units_detail:
                ws.cell(row=row_num, column=1).value = property_name
                ws.cell(row=row_num, column=2).value = unit.get('unit_type', '')
                ws.cell(row=row_num, column=3).value = unit.get('square_feet', '')
                ws.cell(row=row_num, column=4).value = unit.get('rent', '')
                row_num += 1

    # Auto-adjust column widths
    for col_num in range(1, len(headers) + 1):
        column_letter = get_column_letter(col_num)
        max_length = 0
        for cell in ws[column_letter]:
            try:
                if len(str(cell.value)) > max_length:
                    max_length = len(str(cell.value))
            except:
                pass
        adjusted_width = min(max_length + 2, 50)
        ws.column_dimensions[column_letter].width = adjusted_width


def convert_json_to_xlsx(json_path: Path, xlsx_path: Path) -> None:
    """Convert JSON comparables data to XLSX format"""
    # Load JSON data
    data = load_json(json_path)
    properties = data.get('comparable_properties', [])

    if not properties:
        print("Warning: No properties found in JSON file")
        return

    # Create workbook
    wb = Workbook()

    # Create sheets
    create_properties_sheet(wb, properties)
    create_units_sheet(wb, properties)

    # Save workbook
    try:
        wb.save(xlsx_path)
        print(f"✅ Successfully created {xlsx_path}")
        print(f"   Properties: {len(properties)}")

        # Count units
        total_units = sum(len(prop.get('units_detail', [])) for prop in properties)
        if total_units > 0:
            print(f"   Unit details: {total_units}")
    except Exception as e:
        print(f"Error: Failed to save XLSX file - {e}")
        sys.exit(1)


def main():
    """Main entry point"""
    # Get script directory
    script_dir = Path(__file__).parent.parent

    # Define paths
    json_path = script_dir / "output" / "comparables_data.json"
    xlsx_path = script_dir / "output" / "comparables_data.xlsx"

    # Check if JSON file exists
    if not json_path.exists():
        print(f"Error: No JSON file found at {json_path}")
        print("Please run the PDF extraction first.")
        sys.exit(1)

    # Convert
    print(f"Converting {json_path} to XLSX...")
    convert_json_to_xlsx(json_path, xlsx_path)


if __name__ == "__main__":
    main()
