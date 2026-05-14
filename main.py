from utils.data_processor import load_data, get_summary
from utils.report_generator import generate_pdf_report
from utils.visualizer import save_bar_chart, save_pie_chart
from config import OUTPUT_DIR, REPORT_TITLE
import os
from datetime import datetime

def get_latest_file(directory="data"):
    """Automatically find the most recent file in the data folder"""
    files = [f for f in os.listdir(directory) if os.path.isfile(os.path.join(directory, f))]
    
    if not files:
        raise FileNotFoundError(f"No files found in '{directory}' folder!")
    
    # Get the most recently modified file
    latest_file = max(files, key=lambda x: os.path.getmtime(os.path.join(directory, x)))
    return os.path.join(directory, latest_file)


def main():
    print("🚀 Starting Automated Report Generator...\n")
    
    try:
        # === AUTO DETECT FILE ===
        data_file = get_latest_file("data")
        print(f"📁 Using file: {data_file}\n")
        
        # Load data
        df = load_data(data_file)
        summary = get_summary(df)
        
        # Create output filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M")
        output_path = os.path.join(OUTPUT_DIR, f"report_{timestamp}.pdf")
        
        print("📊 Generating charts...")
        
        # Try to create charts safely (will skip if columns don't exist)
        try:
            # These may fail if your columns are different
            numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
            
            if len(numeric_cols) >= 1 and len(df.columns) >= 2:
                cat_col = df.columns[0]   # First column as category
                num_col = numeric_cols[-1] # Last numeric column
                
                save_bar_chart(df, cat_col, num_col, f"{num_col.replace('_', ' ').title()} by {cat_col}", "chart1.png")
        except:
            print("⚠️  Could not generate charts (column mismatch). Continuing...")
        
        # Generate PDF
        generate_pdf_report(
            dataframe=df,
            summary=summary,
            output_filename=output_path,
            title=REPORT_TITLE + " - " + datetime.now().strftime("%B %Y")
        )
        
        print(f"\n✅ Report generated successfully!")
        print(f"📍 Saved as: {output_path}")
        
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
