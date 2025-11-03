# Vehicle Sales Data Analyzer

## Overview
A Python program that analyzes vehicle sales data from CSV files. The program reads sales data containing Year, Make, Model, and Selling Price, then computes grouped statistics including the number of vehicles and average selling prices.

## Project Purpose
This tool helps analyze vehicle sales patterns by:
- Grouping sales data by Year, Make, and Model
- Computing the count of vehicles in each group
- Calculating average selling prices for each group
- Providing summary statistics by year

## Current State
The project is fully functional with:
- Main analysis script (`analyze_sales.py`)
- Sample CSV data file (`vehicle_sales.csv`)
- Workflow configured to run the analyzer

## Recent Changes
- **2025-11-03**: Added py-linq implementation
  - Added `analyze_with_py_linq` function using LINQ-style operators
  - Integrated py-linq analysis into main program output
  - Both pandas and py-linq implementations produce identical results
  - Updated README with implementation details
- **2025-10-27**: Initial project creation
  - Created `analyze_sales.py` with pandas-based data analysis
  - Added sample CSV file with 18 vehicle records
  - Configured workflow for easy execution
  - Added error handling and data validation

## Project Architecture

### Files
- `analyze_sales.py`: Main Python script that performs the analysis
- `vehicle_sales.csv`: Sample CSV file with vehicle sales data
- `pyproject.toml` & `uv.lock`: Python dependency management
- `.pythonlibs/`: Virtual environment directory (auto-managed)

### Dependencies
- Python 3.11
- pandas 2.3.3
- numpy 2.3.4 (pandas dependency)
- py-linq 1.4.0

### How It Works

The analyzer provides two implementations for computing statistics:

**Pandas Implementation (`analyze_vehicle_sales`):**
1. Reads CSV file with required columns: Year, Make, Model, Selling Price
2. Validates data and removes any rows with missing values
3. Groups data by Year, Make, and Model using pandas groupby
4. Computes number of vehicles and average selling price per group
5. Returns a DataFrame with sorted results

**py-linq Implementation (`analyze_with_py_linq`):**
1. Reads the same CSV data
2. Converts DataFrame to list of dictionaries
3. Uses LINQ-style functional operators:
   - `group_by` to group by Year, Make, and Model
   - `select` to compute count and average price
   - `order_by` to sort results
4. Returns a list of dictionaries with identical results

Both implementations produce the same output, demonstrating different approaches to data analysis in Python.

## Usage

### Basic Usage
Run the program with the default CSV file:
```bash
python analyze_sales.py
```

### Custom CSV File
Analyze a different CSV file:
```bash
python analyze_sales.py your_sales_data.csv
```

### CSV File Format
Your CSV file must contain these columns:
- `Year`: The year of sale (e.g., 2020, 2021)
- `Make`: Vehicle manufacturer (e.g., Toyota, Honda, Ford)
- `Model`: Vehicle model (e.g., Camry, Civic, F-150)
- `Selling Price`: The sale price (numeric value)

Example CSV format:
```csv
Year,Make,Model,Selling Price
2020,Toyota,Camry,24500
2020,Honda,Accord,26000
```

## Features
- **Data Validation**: Checks for required columns and handles missing data
- **Grouped Analysis**: Computes statistics by Year, Make, and Model
- **Summary Statistics**: Shows overall metrics and yearly summaries
- **Error Handling**: Graceful handling of file errors and data issues
- **Flexible Input**: Accept custom CSV files via command line argument
- **Formatted Output**: Clear, tabular display of results

## Output
The program displays:
1. Detailed statistics for each Year/Make/Model group
2. Total unique groups analyzed
3. Overall summary statistics (total vehicles, average prices, min/max)
4. Year-by-year summary with total vehicles and average prices

## User Preferences
None specified yet.
