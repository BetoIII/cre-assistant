# OM Comparables PDF to CSV - Claude Skill

A Claude skill for extracting comparable properties from commercial real estate Offering Memoranda (OM) PDFs to CSV format.

## Overview

This skill enables you to:

- **Extract** comparable property data from OM PDFs to CSV format using Claude's built-in PDF reading capabilities
- **Export** property data to CSV for use in Excel, Google Sheets, or any spreadsheet application
- **Validate** extracted data using Python validation script

## Quick Start

### 1. Install the Skill

Place this skill in your Claude skills directory:

```bash
# The skill should be at:
~/.claude/skills/om-comps-pdf-to-csv/
```

### 2. Extract Comparables from an OM PDF

In your Claude conversation:

```
@om-comps-pdf-to-csv Extract comparables from this OM: /path/to/offering_memorandum.pdf
```

Claude will:
- Read the PDF
- Find the comparables section
- Extract property data
- Save results to:
  - `output/comparables_data.json` (JSON format)
  - `output/comparables_data_properties.csv` (main property data)
  - `output/comparables_data_units.csv` (unit details)

### 3. View Results

Open the CSV files in Excel, Google Sheets, or any spreadsheet application to view and analyze your comparable properties.

## Directory Structure

```
om-comps-pdf-to-csv/
├── SKILL.md                        # Main skill instructions (loaded by Claude)
├── README.md                       # This file
├── output/                         # Data output directory
│   ├── comparables_data.json       # Latest extraction (REPLACED each run)
│   ├── comparables_data_properties.csv
│   └── comparables_data_units.csv
├── scripts/                        # Helper scripts
│   └── validate_data.py           # JSON validation script
└── resources/                      # Sample files and schemas
    ├── data_schema.json
    ├── sample_comparables_data.json
    ├── sample_comparables_data_properties.csv
    └── sample_comparables_data_units.csv
```

## How It Works

### Data Flow

1. **Extraction**: Claude reads OM PDFs and extracts comparable property data
2. **Storage**: Data is written to `output/comparables_data.json` (replaces previous data)
3. **CSV Export**: Data is converted to two CSV files (properties and units)
4. **User Analysis**: User opens CSV files in spreadsheet application

### Important Data Behavior

**Comparables Data (output/comparables_data.json)**:
- Contains ONLY the most recent extraction
- **REPLACED** completely each time you run an extraction
- If you need to preserve data, copy the JSON/CSV files to another location before running a new extraction

## Requirements

- **Python**: Version 3.7+ (for validation script only, optional)

## Usage Guide

### Basic Workflow

1. **Extract comparables** (in Claude):
   ```
   @om-comps-pdf-to-csv Extract comparables from /path/to/om.pdf
   ```

2. **View results**:
   - Open `output/comparables_data_properties.csv` in your spreadsheet application
   - Open `output/comparables_data_units.csv` for unit-level details

3. **Validate data** (optional):
   ```bash
   python3 scripts/validate_data.py
   ```

### Multiple PDFs

Extract from multiple PDFs in sequence:

```
@om-comps-pdf-to-csv Extract comparables from these OMs:
- /path/to/om1.pdf
- /path/to/om2.pdf
- /path/to/om3.pdf
```

Claude will process each PDF and combine results into a single set of output files.

### Validating Data

Run the validation script to check data integrity:

```bash
python3 scripts/validate_data.py
```

Output:
- ✅ Success: Shows property and document counts
- ❌ Errors: Lists specific validation issues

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

### CSV Output Files

**comparables_data_properties.csv** contains:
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

**comparables_data_units.csv** contains:
- Property Name
- Unit Type
- Square Feet
- Rent

## Troubleshooting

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
- Optional fields can be null/undefined
- Focus on required fields: property_name, full_address, property_type, source_document

### CSV File Issues

**Problem**: CSV file won't open properly

**Solutions**:
1. Ensure you're using a spreadsheet application (Excel, Google Sheets, etc.)
2. Check file encoding (should be UTF-8)
3. Verify file isn't corrupted by running validation: `python3 scripts/validate_data.py`

**Problem**: Special characters appear incorrectly

**Solution**:
- Open in Excel using "Data > From Text/CSV" and select UTF-8 encoding
- In Google Sheets, use "File > Import" and select UTF-8 encoding

## Data Schema Reference

See `resources/data_schema.json` for the complete JSON schema definition.

See `resources/sample_comparables_data.json` for example JSON output structure.

See `resources/sample_comparables_data_properties.csv` and `resources/sample_comparables_data_units.csv` for example CSV outputs.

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
- Focus on CSV output for spreadsheet analysis
- Removed comp set management (web UI dependent)
- Streamlined documentation

### v1.0.0 (Initial Release)

- Migrated from Goose recipe to Claude skill
- Included Next.js web application
- Added validation script
- Created comprehensive documentation
