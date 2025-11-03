# OM Comparables PDF to XLS - Claude Skill

A Claude skill for extracting comparable properties from commercial real estate Offering Memoranda (OM) PDFs to Excel (.xlsx) format.

## Overview

This skill enables you to:

- **Extract** comparable property data from OM PDFs to Excel format using Claude's built-in PDF reading capabilities
- **Export** property data to Excel (.xlsx) with formatted sheets for analysis in Excel or Google Sheets
- **Validate** extracted data using Python validation script

## Quick Start

### 1. Install the Skill

Place this skill in your Claude skills directory:

```bash
# The skill should be at:
~/.claude/skills/om-comps-pdf-to-xls/
```

### 2. Install Python Dependencies

The Excel export requires the `openpyxl` library:

```bash
pip install openpyxl
```

### 3. Extract Comparables from an OM PDF

In your Claude conversation:

```
@om-comps-pdf-to-xls Extract comparables from this OM: /path/to/offering_memorandum.pdf
```

Claude will:
- Read the PDF
- Find the comparables section
- Extract property data
- Save results to:
  - `output/comparables_data.json` (JSON format)
  - `output/comparables_data.xlsx` (Excel format with two sheets)

### 4. View Results

Open the Excel file in Excel, Google Sheets, or any spreadsheet application to view and analyze your comparable properties.

## Directory Structure

```
om-comps-pdf-to-xls/
├── SKILL.md                    # Main skill instructions (loaded by Claude)
├── README.md                   # This file
├── output/                     # Data output directory
│   ├── comparables_data.json   # Latest extraction (REPLACED each run)
│   └── comparables_data.xlsx   # Excel export with formatted sheets
├── scripts/                    # Helper scripts
│   ├── validate_data.py       # JSON validation script
│   └── json_to_xlsx.py        # Excel conversion script
└── resources/                  # Sample files and schemas
    ├── data_schema.json
    └── sample_comparables_data.json
```

## How It Works

### Data Flow

1. **Extraction**: Claude reads OM PDFs and extracts comparable property data
2. **Storage**: Data is written to `output/comparables_data.json` (replaces previous data)
3. **Excel Export**: Python script converts JSON to Excel format with two sheets
4. **User Analysis**: User opens Excel file in spreadsheet application

### Important Data Behavior

**Comparables Data (output/comparables_data.json)**:
- Contains ONLY the most recent extraction
- **REPLACED** completely each time you run an extraction
- If you need to preserve data, copy the JSON/Excel files to another location before running a new extraction

## Requirements

- **Python**: Version 3.7+
- **openpyxl**: Python library for Excel file generation (`pip install openpyxl`)

## Usage Guide

### Basic Workflow

1. **Extract comparables** (in Claude):
   ```
   @om-comps-pdf-to-xls Extract comparables from /path/to/om.pdf
   ```

2. **View results**:
   - Open `output/comparables_data.xlsx` in Excel or Google Sheets
   - Review the **Properties** sheet for main property data
   - Review the **Units** sheet for unit-level details

3. **Validate data** (optional):
   ```bash
   python3 scripts/validate_data.py
   ```

### Multiple PDFs

Extract from multiple PDFs in sequence:

```
@om-comps-pdf-to-xls Extract comparables from these OMs:
- /path/to/om1.pdf
- /path/to/om2.pdf
- /path/to/om3.pdf
```

Claude will process each PDF and combine results into a single Excel file.

### Excel File Structure

The generated Excel file contains two sheets:

**Sheet 1: Properties**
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

**Sheet 2: Units**
- Property Name
- Unit Type
- Square Feet
- Rent

Both sheets include styled headers and are formatted for easy analysis.

### Validating Data

Run the validation script to check data integrity:

```bash
python3 scripts/validate_data.py
```

Output:
- ✅ Success: Shows property and document counts
- ❌ Errors: Lists specific validation issues

### Manual Excel Conversion

If needed, you can manually convert JSON to Excel:

```bash
python3 scripts/json_to_xlsx.py
```

This reads `output/comparables_data.json` and generates `output/comparables_data.xlsx`.

## Data Schema

### Comparables Data Structure

```typescript
{
  comparable_properties: Array<{
    property_name: string;              // Required
    full_address: string;               // Required
    basic_info: {                       // Required object
      property_type: string;            // Required
      total_units?: number;             // Optional
      total_square_feet?: number;       // Optional
      year_built?: number;              // Optional
      year_renovated?: number;          // Optional
      occupancy_rate?: number;          // Optional (0-100)
    };
    distance_from_subject?: string;     // Optional
    units_detail?: Array<{              // Optional array
      unit_type: string;                // Required if array present
      square_feet?: number;             // Optional
      rent?: string;                    // Optional (e.g., "$1,500/month")
    }>;
    notes?: string;                     // Optional
    source_document: string;            // Required
  }>;
  summary: {                            // Required object
    total_properties: number;           // Required
    documents_processed: string[];      // Required
  };
}
```

## Troubleshooting

### Excel Conversion Issues

**Problem**: openpyxl not installed

**Solution**:
```bash
pip install openpyxl
```

**Problem**: Script fails to create Excel file

**Solutions**:
- Verify `output/comparables_data.json` exists and is valid
- Run validation: `python3 scripts/validate_data.py`
- Check file permissions on output directory
- Ensure openpyxl is installed: `pip list | grep openpyxl`

**Problem**: Excel file appears corrupted

**Solutions**:
- Re-run the conversion script: `python3 scripts/json_to_xlsx.py`
- Verify JSON data is valid: `python3 scripts/validate_data.py`
- Check disk space and file permissions

### PDF Extraction Issues

**Problem**: No comparables found in PDF

**Possible causes**:
- PDF doesn't have a comparables section
- Section uses different terminology
- Text is in images/scanned document

**Solutions**:
- Check for sections like "Market Analysis", "Competitive Set", etc.
- Try asking Claude to search for "comparable" or "competitive" in the PDF
- For scanned PDFs, OCR may be needed first

**Problem**: Missing data fields

**Notes**:
- Not all OMs include all fields - this is normal
- Claude will extract what's available
- Optional fields can be null/undefined in JSON and blank in Excel
- Focus on required fields: property_name, full_address, property_type, source_document

### Excel File Issues

**Problem**: Excel file won't open

**Solutions**:
1. Ensure you're using Excel 2007+ or a compatible spreadsheet application
2. Try opening in Google Sheets (File > Import)
3. Verify file isn't corrupted: check file size > 0 bytes
4. Re-run conversion: `python3 scripts/json_to_xlsx.py`

**Problem**: Special characters appear incorrectly

**Solution**:
- Excel should automatically handle UTF-8 encoding
- If issues persist, re-run the conversion script
- Verify JSON data is properly encoded

## Data Schema Reference

See `resources/data_schema.json` for the complete JSON schema definition.

See `resources/sample_comparables_data.json` for example JSON output structure.

## Use Cases

### Real Estate Analysis

- Compare properties across multiple submarkets
- Analyze unit mix and pricing trends
- Create comp sets for appraisal reports
- Build market analysis presentations

### Data Export

- Export to Excel for inclusion in reports
- Share with team members via spreadsheet
- Import into CRM or property management systems
- Create charts and visualizations in Excel

## Contributing

To improve this skill:

1. **Report issues**: Open an issue with details and error messages
2. **Suggest features**: Describe use case and expected behavior
3. **Submit improvements**: Fork, modify, and submit a pull request

## Support

For issues or questions:

1. Check this README's Troubleshooting section
2. Review SKILL.md for usage instructions
3. Check Claude Code documentation: https://docs.claude.com

## Changelog

### v2.0.0 (Simplified Release)

- Removed web server/Next.js dependencies
- Simplified to pure extraction tool
- Focus on Excel output via Python script
- Removed comp set management (web UI dependent)
- Streamlined documentation
- Retained json_to_xlsx.py conversion script

### v1.0.0 (Initial Release)

- Migrated from Goose recipe to Claude skill
- Included Next.js web application
- Added validation and conversion scripts
- Created comprehensive documentation
