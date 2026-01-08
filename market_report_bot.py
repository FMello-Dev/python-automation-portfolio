import requests
import pandas as pd
import time
from datetime import datetime

# Configuration: List of currency pairs to monitor
currency_pairs = ["USD-BRL", "EUR-BRL", "BTC-BRL", "ARS-BRL", "GBP-BRL"]
data_list = []

print("🚀 Starting market scan...\n")

# Iterate through each currency pair
for pair in currency_pairs:
    url = f"https://economia.awesomeapi.com.br/last/{pair}"
    
    try:
        # Fetch data from API
        response = requests.get(url)
        response.raise_for_status() # Raises HTTPError for bad responses (4xx or 5xx)
        content = response.json()
        
        # Parse response: The key is dynamic (e.g., USDBRL without hyphen)
        json_key = pair.replace("-", "")
        bid_value = float(content[json_key]['bid'])
        
        print(f"✅ Fetched {pair}: R$ {bid_value}")
        
        # Append structured data to the list
        data_list.append({
            "Currency": pair,
            "Current_Rate": bid_value,
            "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })
        
    except Exception as e:
        print(f"❌ Error fetching {pair}: {e}")
    
    # Pause to respect API rate limits
    time.sleep(1)

# Convert list to DataFrame
df_final = pd.DataFrame(data_list)

print("\n📊 Data Preview:")
print(df_final)

# Export to Excel with formatting
output_filename = "Market_Report.xlsx"
print(f"\n💾 Saving formatted report to '{output_filename}'...")

with pd.ExcelWriter(output_filename, engine='openpyxl') as writer:
    # Write data to 'Currencies' sheet
    df_final.to_excel(writer, sheet_name='Currencies', index=False)
    
    # Adjust column widths for better readability
    worksheet = writer.sheets['Currencies']
    worksheet.column_dimensions['A'].width = 15  # Currency
    worksheet.column_dimensions['B'].width = 20  # Rate
    worksheet.column_dimensions['C'].width = 25  # Timestamp

print("✅ Report generated successfully!")