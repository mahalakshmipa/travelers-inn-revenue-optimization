import pandas as pd
from sklearn.model_selection import train_test_split

def clean_and_harmonize(df):
    print("\n=== ⚙️ Step 2: Running Type Corrections & Outlier Filters ===")
    df['lead_time'] = pd.to_numeric(df['lead_time'], errors='coerce').fillna(0).astype('int64')
    df['adr'] = pd.to_numeric(df['adr'], errors='coerce').fillna(0.0).astype('float64')
    df['is_canceled'] = pd.to_numeric(df['is_canceled'], errors='coerce').fillna(0).astype('int64')
    
    # Structural outlier outlier filtering bounds
    df = df[(df['lead_time'] >= 0) & (df['lead_time'] <= 730)]
    df = df[df['adr'] <= df['adr'].quantile(0.99)]
    
    print("\n=== 🧹 Step 3: Categorical String Harmonization ===")
    target_text_cols = ['hotel', 'customer_type', 'distribution_channel']
    for col in target_text_cols:
        if col in df.columns:
            df[col] = df[col].astype(str).str.upper().str.strip()
            
            invalid_patterns = ['-', 'NULL', 'N/A', 'NA', 'UNDEFINED', '']
            df[col] = df[col].replace(invalid_patterns, 'UNKNOWN')
            
            if col == 'customer_type':
                df[col] = df[col].replace({'TRANSIANT': 'TRANSIENT', 'TRANSIENT-PARTY': 'TRANSIENT_PARTY'})
                
    print(f"Cleaned unique customer types: {df['customer_type'].unique().tolist()}")
    print(f"Cleaned unique channels: {df['distribution_channel'].unique().tolist()}")
    return df

def split_dataset(df):
    y = df['is_canceled'].astype('int64')
    feature_cols = ['lead_time', 'is_short_notice_booking', 'adr', 'hotel', 'customer_type', 'distribution_channel']
    X = df[feature_cols]
    
    # 80/20 Stratified Train-Test split definition
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=42
    )
    return X_train, X_test, y_train, y_test
