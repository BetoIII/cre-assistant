# OM Comparables PDF to JSON - Claude Skill

A Claude skill for extracting comparable properties from commercial real estate Offering Memoranda (OM) PDFs to JSON format.

## Overview

This skill enables you to:

- **Extract** comparable property data from OM PDFs to JSON format using Claude's built-in PDF reading capabilities
- **Export** property data to JSON for data processing, integration, or further analysis
- **Validate** extracted data using Python validation script

## Quick Start

### 1. Install the Skill

Place this skill in your Claude skills directory:

```bash
# The skill should be at:
~/.claude/skills/om-comps-pdf-to-json/
```

### 2. Extract Comparables from an OM PDF

In your Claude conversation:

```
@om-comps-pdf-to-json Extract comparables from this OM: /path/to/offering_memorandum.pdf
```

Claude will:
- Read the PDF
- Find the comparables section
- Extract property data
- Save results to `output/comparables_data.json`

### 3. View Results

Use the JSON file for data processing, integration, or analysis. The file contains structured property data in JSON format.

## Directory Structure

```
om-comps-pdf-to-json/
├── SKILL.md                    # Main skill instructions (loaded by Claude)
├── README.md                   # This file
├── output/                     # Data output directory
│   └── comparables_data.json   # Latest extraction (REPLACED each run)
├── scripts/                    # Helper scripts
│   └── validate_data.py       # JSON validation script
└── resources/                  # Sample files and schemas
    ├── data_schema.json
    └── sample_comparables_data.json
```

## How It Works

### Data Flow

1. **Extraction**: Claude reads OM PDFs and extracts comparable property data
2. **Storage**: Data is written to `output/comparables_data.json` (replaces previous data)
3. **User Analysis**: User processes JSON file for analysis or integration

### Important Data Behavior

**Comparables Data (output/comparables_data.json)**:
- Contains ONLY the most recent extraction
- **REPLACED** completely each time you run an extraction
- If you need to preserve data, copy the JSON file to another location before running a new extraction

## Requirements

- **Python**: Version 3.7+ (for validation script only, optional)

## Usage Guide

### Basic Workflow

1. **Extract comparables** (in Claude):
   ```
   @om-comps-pdf-to-json Extract comparables from /path/to/om.pdf
   ```

2. **View results**:
   - Open `output/comparables_data.json` in your preferred JSON viewer or text editor
   - Process the JSON file programmatically for integration

3. **Validate data** (optional):
   ```bash
   python3 scripts/validate_data.py
   ```

### Multiple PDFs

Extract from multiple PDFs in sequence:

```
@om-comps-pdf-to-json Extract comparables from these OMs:
- /path/to/om1.pdf
- /path/to/om2.pdf
- /path/to/om3.pdf
```

Claude will process each PDF and combine results into a single JSON output file.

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

### Example JSON Output

```json
{
  "comparable_properties": [
    {
      "property_name": "Example Apartments",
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
        }
      ],
      "notes": "Pool, Fitness Center",
      "source_document": "example_om.pdf"
    }
  ],
  "summary": {
    "total_properties": 1,
    "documents_processed": ["example_om.pdf"]
  }
}
```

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

### JSON File Issues

**Problem**: JSON file appears malformed

**Solutions**:
1. Run validation: `python3 scripts/validate_data.py`
2. Use a JSON validator or linter
3. Check file encoding (should be UTF-8)

**Problem**: Cannot parse JSON programmatically

**Solutions**:
- Ensure JSON is valid using validation script
- Check for special characters or encoding issues
- Verify file isn't corrupted or incomplete

## Data Schema Reference

See `resources/data_schema.json` for the complete JSON schema definition.

See `resources/sample_comparables_data.json` for example JSON output structure.

## Use Cases

### Data Integration

Parse the JSON output programmatically for integration with other systems:

```python
import json

with open('output/comparables_data.json', 'r') as f:
    data = json.load(f)

for prop in data['comparable_properties']:
    # Process each property
    print(f"{prop['property_name']}: {prop['full_address']}")
```

### Analysis

Use the JSON data for custom analysis:

```javascript
const fs = require('fs');
const data = JSON.parse(fs.readFileSync('output/comparables_data.json'));

const avgUnits = data.comparable_properties
  .filter(p => p.basic_info.total_units)
  .reduce((sum, p) => sum + p.basic_info.total_units, 0)
  / data.comparable_properties.length;

console.log(`Average units: ${avgUnits}`);
```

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
- Focus on JSON output for data integration
- Removed comp set management (web UI dependent)
- Streamlined documentation

### v1.0.0 (Initial Release)

- Migrated from Goose recipe to Claude skill
- Included Next.js web application
- Added validation script
- Created comprehensive documentation
