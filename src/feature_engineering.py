import pandas as pd
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer

def engineer_sla_features(df):
    print("\n=== 🛠️ Step 4: Structuring Matrix & Feature Engineering ===")
    # Derived operational rules vector matching operational buffer rules
    df['is_short_notice_booking'] = (df['lead_time'] <= 3).astype(int)
    return df

def transform_matrix(X_train, X_test):
    num_features = ['lead_time', 'adr']
    cat_features = ['hotel', 'customer_type', 'distribution_channel']
    passthrough_features = ['is_short_notice_booking']

    # Matrix preprocessor architecture 
    preprocessor = ColumnTransformer(
        transformers=[
            ('num', StandardScaler(), num_features),
            ('cat', OneHotEncoder(drop='first', handle_unknown='ignore', sparse_output=False), cat_features),
            ('pass', 'passthrough', passthrough_features)
        ])
    
    # Execute transformations fits
    X_train_proc = preprocessor.fit_transform(X_train)
    X_test_proc = preprocessor.transform(X_test)
    
    # Feature name mapping reconstruction
    cat_encoder = preprocessor.named_transformers_['cat']
    encoded_cat_names = cat_encoder.get_feature_names_out(cat_features)
    all_feature_names = num_features + list(encoded_cat_names) + passthrough_features
    
    print("\n" + "="*50 + "\n✅ FEATURE PIPELINE COMPLETION METRICS\n" + "="*50)
    print(f"Optimized Matrix Features Count: {len(all_feature_names)} (Reduced from 77 down to a compact space)")
    print(f"Processed training dimensions: {X_train_proc.shape}")
    print(f"Final Input Column Features List:\n{all_feature_names}")
    
    return X_train_proc, X_test_proc, all_feature_names
