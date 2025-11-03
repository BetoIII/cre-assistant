#!/usr/bin/env python3
"""
Validate comparables_data.json against the expected schema.
Checks for required fields, data types, and structure.
"""

import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Tuple


def validate_basic_info(basic_info: Dict[str, Any], property_name: str) -> List[str]:
    """Validate the basic_info object for a property."""
    errors = []

    # Check required field
    if 'property_type' not in basic_info:
        errors.append(f"{property_name}: Missing required field 'property_type' in basic_info")
    elif not isinstance(basic_info['property_type'], str):
        errors.append(f"{property_name}: 'property_type' must be a string")

    # Check optional fields have correct types
    optional_int_fields = ['total_units', 'year_built', 'year_renovated']
    for field in optional_int_fields:
        if field in basic_info and basic_info[field] is not None:
            if not isinstance(basic_info[field], int):
                errors.append(f"{property_name}: '{field}' must be an integer or null")

    # Check optional numeric fields
    if 'total_square_feet' in basic_info and basic_info['total_square_feet'] is not None:
        if not isinstance(basic_info['total_square_feet'], (int, float)):
            errors.append(f"{property_name}: 'total_square_feet' must be a number or null")

    if 'occupancy_rate' in basic_info and basic_info['occupancy_rate'] is not None:
        if not isinstance(basic_info['occupancy_rate'], (int, float)):
            errors.append(f"{property_name}: 'occupancy_rate' must be a number or null")
        elif not (0 <= basic_info['occupancy_rate'] <= 100):
            errors.append(f"{property_name}: 'occupancy_rate' must be between 0 and 100")

    return errors


def validate_units_detail(units_detail: List[Dict[str, Any]], property_name: str) -> List[str]:
    """Validate the units_detail array for a property."""
    errors = []

    if not isinstance(units_detail, list):
        errors.append(f"{property_name}: 'units_detail' must be an array")
        return errors

    for idx, unit in enumerate(units_detail):
        if not isinstance(unit, dict):
            errors.append(f"{property_name}: units_detail[{idx}] must be an object")
            continue

        # Check required field
        if 'unit_type' not in unit:
            errors.append(f"{property_name}: units_detail[{idx}] missing required field 'unit_type'")
        elif not isinstance(unit['unit_type'], str):
            errors.append(f"{property_name}: units_detail[{idx}] 'unit_type' must be a string")

        # Check optional fields
        if 'square_feet' in unit and unit['square_feet'] is not None:
            if not isinstance(unit['square_feet'], (int, float)):
                errors.append(f"{property_name}: units_detail[{idx}] 'square_feet' must be a number or null")

        if 'rent' in unit and unit['rent'] is not None:
            if not isinstance(unit['rent'], str):
                errors.append(f"{property_name}: units_detail[{idx}] 'rent' must be a string or null")

    return errors


def validate_property(prop: Dict[str, Any], idx: int) -> List[str]:
    """Validate a single property object."""
    errors = []
    prop_identifier = prop.get('property_name', f"Property {idx}")

    # Check required fields
    required_fields = ['property_name', 'full_address', 'basic_info', 'source_document']
    for field in required_fields:
        if field not in prop:
            errors.append(f"{prop_identifier}: Missing required field '{field}'")
        elif field != 'basic_info' and not isinstance(prop[field], str):
            errors.append(f"{prop_identifier}: '{field}' must be a string")

    # Validate basic_info
    if 'basic_info' in prop:
        if not isinstance(prop['basic_info'], dict):
            errors.append(f"{prop_identifier}: 'basic_info' must be an object")
        else:
            errors.extend(validate_basic_info(prop['basic_info'], prop_identifier))

    # Validate optional fields
    if 'distance_from_subject' in prop and prop['distance_from_subject'] is not None:
        if not isinstance(prop['distance_from_subject'], str):
            errors.append(f"{prop_identifier}: 'distance_from_subject' must be a string or null")

    if 'notes' in prop and prop['notes'] is not None:
        if not isinstance(prop['notes'], str):
            errors.append(f"{prop_identifier}: 'notes' must be a string or null")

    # Validate units_detail
    if 'units_detail' in prop:
        if prop['units_detail'] is not None:
            errors.extend(validate_units_detail(prop['units_detail'], prop_identifier))

    return errors


def validate_summary(summary: Dict[str, Any]) -> List[str]:
    """Validate the summary object."""
    errors = []

    # Check required fields
    if 'total_properties' not in summary:
        errors.append("Summary: Missing required field 'total_properties'")
    elif not isinstance(summary['total_properties'], int):
        errors.append("Summary: 'total_properties' must be an integer")

    if 'documents_processed' not in summary:
        errors.append("Summary: Missing required field 'documents_processed'")
    elif not isinstance(summary['documents_processed'], list):
        errors.append("Summary: 'documents_processed' must be an array")
    else:
        for idx, doc in enumerate(summary['documents_processed']):
            if not isinstance(doc, str):
                errors.append(f"Summary: documents_processed[{idx}] must be a string")

    return errors


def validate_comparables_data(data: Dict[str, Any]) -> Tuple[bool, List[str]]:
    """Validate the entire comparables data structure."""
    errors = []

    # Check top-level structure
    if 'comparable_properties' not in data:
        errors.append("Missing required top-level field 'comparable_properties'")
        return False, errors

    if 'summary' not in data:
        errors.append("Missing required top-level field 'summary'")
        return False, errors

    # Validate comparable_properties
    if not isinstance(data['comparable_properties'], list):
        errors.append("'comparable_properties' must be an array")
    else:
        for idx, prop in enumerate(data['comparable_properties']):
            if not isinstance(prop, dict):
                errors.append(f"comparable_properties[{idx}] must be an object")
                continue
            errors.extend(validate_property(prop, idx))

    # Validate summary
    if not isinstance(data['summary'], dict):
        errors.append("'summary' must be an object")
    else:
        errors.extend(validate_summary(data['summary']))

    # Cross-validation: check if total_properties matches array length
    if isinstance(data.get('comparable_properties'), list) and isinstance(data.get('summary'), dict):
        if 'total_properties' in data['summary']:
            expected = data['summary']['total_properties']
            actual = len(data['comparable_properties'])
            if expected != actual:
                errors.append(f"Summary total_properties ({expected}) doesn't match actual count ({actual})")

    return len(errors) == 0, errors


def main():
    """Main validation function."""
    # Determine path to comparables_data.json
    script_dir = Path(__file__).parent
    skill_root = script_dir.parent
    data_file = skill_root / 'output' / 'comparables_data.json'

    print(f"Validating: {data_file}")
    print("-" * 60)

    # Check if file exists
    if not data_file.exists():
        print("❌ ERROR: comparables_data.json not found!")
        print(f"   Expected location: {data_file}")
        print("\n💡 Tip: Run the extraction workflow first to generate the data file.")
        return 1

    # Check if file is empty
    if data_file.stat().st_size == 0:
        print("❌ ERROR: comparables_data.json is empty!")
        return 1

    # Load and parse JSON
    try:
        with open(data_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        print(f"❌ ERROR: Invalid JSON format!")
        print(f"   {e}")
        return 1
    except Exception as e:
        print(f"❌ ERROR: Failed to read file!")
        print(f"   {e}")
        return 1

    # Validate data structure
    is_valid, errors = validate_comparables_data(data)

    if is_valid:
        print("✅ Validation successful!")
        print(f"\n📊 Summary:")
        print(f"   Properties: {len(data.get('comparable_properties', []))}")
        print(f"   Documents: {len(data.get('summary', {}).get('documents_processed', []))}")
        return 0
    else:
        print("❌ Validation failed!\n")
        print(f"Found {len(errors)} error(s):\n")
        for error in errors:
            print(f"  • {error}")
        print("\n💡 Tip: Fix these errors in the comparables_data.json file or re-run the extraction.")
        return 1


if __name__ == '__main__':
    sys.exit(main())
