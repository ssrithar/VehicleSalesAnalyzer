import pandas as pd
import sys
import py_linq

def analyze_vehicle_sales(csv_file):
    """
    Analyze vehicle sales data from a CSV file.
    
    Args:
        csv_file: Path to the CSV file containing vehicle sales data
    
    Returns:
        Tuple of (grouped DataFrame, cleaned DataFrame) or (None, None) on error
    """
    try:
        # Read the CSV file
        df = pd.read_csv(csv_file)
        
        # Validate required columns
        required_columns = ['Year', 'Make', 'Model', 'Selling Price']
        missing_columns = [col for col in required_columns if col not in df.columns]
        
        if missing_columns:
            print(f"Error: Missing required columns: {', '.join(missing_columns)}")
            return None, None
        
        # Remove any rows with missing values in key columns
        df_clean = df.dropna(subset=required_columns)
        
        # Group by Year, Make, and Model
        grouped = df_clean.groupby(['Year', 'Make', 'Model']).agg(
            Number_of_Vehicles=('Selling Price', 'count'),
            Average_Selling_Price=('Selling Price', 'mean')
        ).reset_index()
        
        # Round the average price to 2 decimal places
        grouped['Average_Selling_Price'] = grouped['Average_Selling_Price'].round(2)
        
        # Sort by Year, Make, and Model for better readability
        grouped = grouped.sort_values(['Year', 'Make', 'Model'])
        
        return grouped, df_clean
    
    except FileNotFoundError:
        print(f"Error: File '{csv_file}' not found.")
        return None, None
    except Exception as e:
        print(f"Error processing file: {str(e)}")
        return None, None

def main():
    # Default CSV file name
    csv_file = 'vehicle_sales.csv'
    
    # Allow user to specify a different file via command line argument
    if len(sys.argv) > 1:
        csv_file = sys.argv[1]
    
    print(f"Analyzing vehicle sales data from: {csv_file}")
    print("=" * 80)
    
    # Analyze the data
    results, df_clean = analyze_vehicle_sales(csv_file)
    
    if results is not None and df_clean is not None:
        print("\nVehicle Sales Analysis Results")
        print("=" * 80)
        print(f"\nTotal unique groups: {len(results)}")
        print(f"\nDetailed Statistics by Year, Make, and Model:")
        print("-" * 80)
        
        # Display the results in a formatted table
        print(results.to_string(index=False))
        
        # Additional summary statistics (computed from original data for accuracy)
        print("\n" + "=" * 80)
        print("Summary Statistics:")
        print("-" * 80)
        print(f"Total vehicles in dataset: {len(df_clean)}")
        print(f"Overall average selling price: ${df_clean['Selling Price'].mean():.2f}")
        print(f"Highest average price: ${df_clean['Selling Price'].max():.2f}")
        print(f"Lowest average price: ${df_clean['Selling Price'].min():.2f}")
        
        # Group by Year only (computed from original data for accuracy)
        print("\n" + "=" * 80)
        print("Summary by Year:")
        print("-" * 80)
        yearly_summary = df_clean.groupby('Year').agg(
            Total_Vehicles=('Selling Price', 'count'),
            Avg_Price=('Selling Price', 'mean')
        ).reset_index()
        yearly_summary['Avg_Price'] = yearly_summary['Avg_Price'].round(2)
        print(yearly_summary.to_string(index=False))

if __name__ == "__main__":
    main()
