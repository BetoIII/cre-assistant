---
name: om-comps-pdf-to-xls
description: Extract comparable properties from commercial real estate Offering Memoranda PDFs to Excel (.xlsx) format. Use when user needs to analyze market comparables or export property data from OM documents to Excel.
---

# OM Comparables PDF to XLS

Extract comparable properties and unit data from Offering Memorandum (OM) PDFs to Excel (.xlsx) format for commercial real estate analysis.

## When to Use This Skill

Use this skill when the user needs to:

- Extract comparable properties from OM PDFs to Excel (.xlsx) format
- Analyze market comparables for real estate properties in spreadsheets
- Export property data to Excel with formatted sheets

## Important Data Behavior

**Each extraction REPLACES previous data** in `output/comparables_data.json`. This file always contains only the latest extraction.

## PDF Extraction Workflow

When the user provides OM PDF files for extraction, follow these steps:

### Step 1: Read the PDF

Use the built-in Read tool to read the PDF content. Ask the user for the PDF file path if not provided.

### Step 2: Locate Comparables Section

Search for sections labeled:

- "Market Comparables"
- "Competitive Set"
- "Comparable Properties"
- "Market Analysis"
- "Rent Comparables"
- "Market Survey"

**Skip the subject property** (the property being marketed in the OM).

### Step 3: Extract Required Data

For each comparable property, extract these **required fields**:

- `property_name`: Name of the property
- `full_address`: Complete address as a single string (e.g., "123 Main St, Austin, TX 78701")
- `basic_info` (object):
  - `property_type` (REQUIRED): "Multifamily", "Office", "Retail", "Industrial", etc.
  - `total_units`: Number of units (if shown)
  - `total_square_feet`: Total SF (if shown)
  - `year_built`: Construction year (if shown)
  - `year_renovated`: Renovation year (if shown)
  - `occupancy_rate`: Percentage 0-100 (if shown)
- `source_document`: Filename of the PDF

### Step 4: Extract Optional Data (if easily visible)

- `distance_from_subject`: Distance from subject property (e.g., "0.5 miles", "2 blocks")
- `units_detail` (array of objects):
  - `unit_type`: "Studio", "1BR/1BA", "2BR/2BA", etc.
  - `square_feet`: Unit SF (if shown)
  - `rent`: As shown in document (e.g., "$1,500/month", "$25/sf/year")
- `notes`: Additional information (amenities, special features, etc.)

**Focus on core fields first.** Only add optional fields if clearly visible. Don't spend time searching for missing data.

### Step 5: Create JSON and Excel Output

First, write the extracted data to `output/comparables_data.json` with this structure:

```json
{
  "comparable_properties": [
    {
      "property_name": "Example Property",
      "full_address": "123 Main St, Austin, TX 78701",
      "basic_info": {
        "property_type": "Multifamily",
        "total_units": 180,
        "total_square_feet": 165000,
        "year_built": 2019,
        "occupancy_rate": 95
      },
      "distance_from_subject": "1.2 miles",
      "units_detail": [
        {
          "unit_type": "Studio",
          "square_feet": 550,
          "rent": "$1,200/month"
        },
        {
          "unit_type": "1BR/1BA",
          "square_feet": 725,
          "rent": "$1,450/month"
        }
      ],
      "notes": "Pool, Fitness Center, Pet Friendly",
      "source_document": "example_om.pdf"
    }
  ],
  "summary": {
    "total_properties": 1,
    "documents_processed": ["example_om.pdf"]
  }
}
```

**Important**: COMPLETELY REPLACE the existing file contents. Do not merge with existing data.

Then, run the Python script to convert JSON to Excel format:

```bash
python3 scripts/json_to_xlsx.py
```

This will create `output/comparables_data.xlsx` with two sheets:
1. **Properties** - Main property data with styled headers
2. **Units** - Unit-by-unit details

The script requires the `openpyxl` library. If not installed:
```bash
pip install openpyxl
```

### Step 6: Completion Message

After successful extraction, display this message:

```
✅ Comparables extraction complete!
📊 Data saved to:
   - output/comparables_data.json
   - output/comparables_data.xlsx

Open the Excel file to view and analyze your comparable properties.
```

## Data Files and Structure

```
om-comps-pdf-to-xls/
├── output/
│   ├── comparables_data.json    (Latest extraction - REPLACED each run)
│   └── comparables_data.xlsx    (Excel export)
├── scripts/
│   ├── validate_data.py         (Validation helper)
│   └── json_to_xlsx.py          (Excel conversion script)
└── resources/                   (Sample files and schema)
```

## Validation Script

Use the validation script to check data integrity:

```bash
python3 scripts/validate_data.py
```

This checks:

- JSON structure validity
- Required fields present
- Data types correct
- Schema compliance

## Troubleshooting

### Excel Conversion Issues

**Error**: openpyxl not installed

```bash
pip install openpyxl
```

**Error**: Script fails to create Excel file

- Verify `output/comparables_data.json` exists and is valid
- Run validation: `python3 scripts/validate_data.py`
- Check file permissions on output directory

### PDF Extraction Issues

**No comparables found**:

- Check if PDF has a comparables section with keywords mentioned above
- Try searching the PDF for "comparable", "competitive", "market"
- Some OMs may not include comparable properties

**Missing data fields**:

- This is normal - not all OMs include all fields
- Extract what's available, leave optional fields as null/undefined
- Focus on required fields: property_name, full_address, property_type, source_document

## Data Schema Reference

See `resources/data_schema.json` for the complete JSON schema definition.

See `resources/sample_comparables_data.json` for example output structure.

## Workflow Summary

1. **User provides** OM PDF(s) to Claude
2. **Claude extracts** comparables and writes to output/comparables_data.json
3. **Claude runs** json_to_xlsx.py to generate Excel file
4. **User opens** Excel file to view and analyze comparables
5. **Repeat** for new OMs (previous data will be replaced)

## Example Usage

**User**: "Extract comparables from this OM PDF: /Users/me/Downloads/property_om.pdf"

**Claude**:

1. Reads the PDF
2. Locates comparables section
3. Extracts property data
4. Writes to output/comparables_data.json
5. Runs json_to_xlsx.py script
6. Shows completion message

**User**: Opens output/comparables_data.xlsx in Excel for analysis
