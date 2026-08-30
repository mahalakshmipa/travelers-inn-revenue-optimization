import os
import sqlite3
import pandas as pd

def extract_data(db_path=r'C:\MahaLakshmi\AIAP_Assessment\data\hotel.db'):
    print("\n=== 🗄️ Step 1: Connecting and Extracting Data ===")
    if not os.path.exists(db_path):
        raise FileNotFoundError("dataset not exist")
        
    conn = sqlite3.connect(db_path)
    df = pd.read_sql_query("SELECT * FROM bookings", conn)
    conn.close()
    print(f"✅ Extracted {df.shape[0]} records with {df.shape[1]} columns successfully.")
    return df