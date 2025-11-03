# Sample XLSX File

To generate a sample XLSX file, run the following commands:

```bash
# First, ensure sample_comparables_data.json exists in this directory
# Then, from the skill root directory:
python3 scripts/json_to_xlsx.py
```

This will create `output/comparables_data.xlsx` with:

## Sheet 1: Properties
- Property Name
- Full Address
- Property Type
- Total Units
- Total Square Feet
- Year Built
- Year Renovated
- Occupancy Rate
- Distance from Subject
- Notes
- Source Document

## Sheet 2: Units
- Property Name
- Unit Type
- Square Feet
- Rent

The Excel file will have styled headers (blue background, white text) and auto-adjusted column widths.

## Alternative: Manually Create Sample

You can also create a sample XLSX file by:
1. Running a PDF extraction with `@om-comps-pdf-to-xls`
2. The script will automatically generate the .xlsx file
3. Copy `output/comparables_data.xlsx` to `resources/sample_comparables_data.xlsx`
