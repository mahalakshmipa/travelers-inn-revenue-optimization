from sklearn.ensemble import RandomForestClassifier

def train_model(X_train, y_train):
    print("\n=== 🤖 Step 5: Training Model ===")
    model = RandomForestClassifier(class_weight='balanced', random_state=42)
    model.fit(X_train, y_train)
    print("✅ Model trained successfully.")
    return model
