import csv
import io
from typing import List, Dict, Any
import logging

logger = logging.getLogger(__name__)


def export_to_csv(data: List[Dict[str, Any]], filename: str = "export.csv") -> str:
    """
    Export data to CSV format
    
    Args:
        data: List of dictionaries containing the data
        filename: Name for the CSV file
        
    Returns:
        CSV content as string
    """
    if not data:
        return ""
    
    # Create CSV content
    output = io.StringIO()
    
    # Get headers from first row
    headers = list(data[0].keys())
    
    writer = csv.DictWriter(output, fieldnames=headers)
    writer.writeheader()
    
    for row in data:
        # Handle nested objects and arrays by converting to string
        processed_row = {}
        for key, value in row.items():
            if isinstance(value, (dict, list)):
                processed_row[key] = str(value)
            elif value is None:
                processed_row[key] = ""
            else:
                processed_row[key] = value
        writer.writerow(processed_row)
    
    csv_content = output.getvalue()
    output.close()
    
    logger.info(f"Generated CSV with {len(data)} rows and {len(headers)} columns")
    return csv_content