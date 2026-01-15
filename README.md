# Power Plant Gas Emissions Analysis

## Overview
This project analyzes gas emissions (CO2, NOx, SO2) from power plants to identify patterns, trends, and environmental impact metrics.

## Data Structure
- **Source**: `data/raw/power_plant_gas_emissions.csv`
- **Columns**: plant_id, plant_name, emissions_co2, emissions_nox, emissions_so2, date
- **Format**: Daily emissions data per power plant

## Project Structure
```
├── data/
│   └── raw/                    # Raw data with provenance
├── notebooks/
│   └── emissions_analysis.ipynb # Main analysis notebook
├── scripts/
│   └── prepare_raw_data.py     # Data preparation utility
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## Objectives
1. Analyze emission patterns across power plants
2. Identify high-emission facilities
3. Compare emission types (CO2 vs NOx vs SO2)
4. Generate visualizations for reporting
5. Calculate emission reduction metrics

## Setup
```bash
pip install -r requirements.txt
jupyter notebook notebooks/emissions_analysis.ipynb
```

## Data Processing
Raw data is processed using `prepare_raw_data.py` which generates:
- SHA256 checksums for data integrity
- Metadata with acquisition date and structure
- Documentation files

## Analysis Components
- Statistical summary of emissions
- Time series analysis
- Comparative analysis between plants
- Emission correlation studies
- Visualization dashboards
