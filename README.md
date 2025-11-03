# Vehicle Sales Data Analyzer

A Python program that analyzes vehicle sales data from CSV files, computing grouped statistics by Year, Make, and Model.

## Features

- **Data Aggregation**: Groups vehicle sales data by Year, Make, and Model
- **Statistical Analysis**: Computes vehicle counts and average selling prices for each group
- **Comprehensive Reporting**: Provides overall summaries and year-by-year breakdowns
- **Robust Error Handling**: Gracefully handles missing files, invalid columns, and data issues
- **Flexible Input**: Accepts custom CSV files via command line arguments

## Requirements

- Python 3.11+
- pandas 2.3.3+
- py-linq 1.4.0+

## Installation

The project uses `uv` for dependency management. Dependencies are automatically managed through the `pyproject.toml` file.

To install dependencies manually:
```bash
pip install pandas py-linq
```

## Implementation

The project provides two implementations for computing statistics:

1. **Pandas Implementation** (`analyze_vehicle_sales`): Uses pandas DataFrame operations for efficient data analysis
2. **py-linq Implementation** (`analyze_with_py_linq`): Uses LINQ-style operators for functional data processing

Both methods produce identical results and are demonstrated in the program output.

## Usage

### Basic Usage

Run the analyzer with the included sample data:
```bash
python analyze_sales.py
```

### Analyze Custom Data

To analyze your own CSV file:
```bash
python analyze_sales.py your_sales_data.csv
```

### CSV File Format

Your CSV file must contain the following columns:
- **Year**: The year of sale (e.g., 2020, 2021, 2022)
- **Make**: Vehicle manufacturer (e.g., Toyota, Honda, Ford)
- **Model**: Vehicle model (e.g., Camry, Civic, F-150)
- **Selling Price**: The sale price as a numeric value

Example CSV format:
```csv
Year,Make,Model,Selling Price
2020,Toyota,Camry,24500
2020,Honda,Accord,26000
2021,Ford,F-150,42000
```

## Output

The program generates a detailed analysis including:

1. **Grouped Statistics**: Number of vehicles and average selling price for each Year/Make/Model combination
2. **Overall Summary**: 
   - Total vehicles in dataset
   - Overall average selling price
   - Highest and lowest average prices
3. **Yearly Summary**: Total vehicles and average prices by year

### Sample Output

```
Vehicle Sales Analysis Results
================================================================================
Total unique groups: 16

Detailed Statistics by Year, Make, and Model:
--------------------------------------------------------------------------------
 Year      Make     Model  Number_of_Vehicles  Average_Selling_Price
 2020     Honda    Accord                   1                26000.0
 2020     Honda     Civic                   1                22000.0
 2020    Toyota     Camry                   2                24150.0
 ...

================================================================================
Summary Statistics:
--------------------------------------------------------------------------------
Total vehicles in dataset: 18
Overall average selling price: $29616.67
Highest average price: $45000.00
Lowest average price: $21000.00

================================================================================
Summary by Year:
--------------------------------------------------------------------------------
 Year  Total_Vehicles  Avg_Price
 2020               4    24075.0
 2021               4    24375.0
 2022               5    31960.0
 2023               5    35900.0
```

## Project Structure

```
.
├── analyze_sales.py      # Main analysis program
├── vehicle_sales.csv     # Sample data file
├── pyproject.toml        # Python project configuration
├── uv.lock              # Dependency lock file
├── replit.md            # Project documentation
└── README.md            # This file
```

## Error Handling

The program includes comprehensive error handling for:
- **Missing files**: Clear error message when CSV file is not found
- **Missing columns**: Validation of required columns with informative error messages
- **Invalid data**: Automatic removal of rows with missing values in key columns
- **Empty datasets**: Graceful handling of empty or filtered data

## Example Data

The project includes `vehicle_sales.csv` with 18 sample vehicle sales records across different years (2020-2023), makes (Toyota, Honda, Ford, Chevrolet), and models.

## Contributing

Feel free to submit issues or pull requests to improve the analyzer.

## License

This project is open source and available for educational and commercial use.
