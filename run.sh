#!/bin/bash
set -e

echo "========================================================================="
echo "🔀 Launching Travelers Inn End-to-End Modeling Execution Driver"
echo "========================================================================="

python3 -c "
import src.extract as e
import src.preprocess as p
import src.feature_engineering as f
import src.train as t
import src.evaluate as ev

# 1. Secure Extraction
df = e.extract_data()

# 2. Harmonization and Casing Cleaning
df_clean = p.clean_and_harmonize(df)

# 3. Derive SLA Features
df_engineered = f.engineer_sla_features(df_clean)

# 4. Stratified Split
X_train, X_test, y_train, y_test = p.split_dataset(df_engineered)

# 5. Transform Columns Matrix
X_train_proc, X_test_proc, feat_names = f.transform_matrix(X_train, X_test)

# 6. Model Training and Scoring
model = t.train_model(X_train_proc, y_train)
ev.evaluate_model(model, X_test_proc, y_test)

print('\n🚀 SUCCESS: End-to-end pipeline model training execution finished cleanly!')
"
