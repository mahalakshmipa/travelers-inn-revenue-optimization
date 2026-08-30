from sklearn.metrics import classification_report

def evaluate_model(model, X_test, y_test):
    print("\n=== 📊 Step 6: Evaluating Model ===")
    preds = model.predict(X_test)
    print(classification_report(y_test, preds))
