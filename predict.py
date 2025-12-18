from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.metrics import accuracy_score
import pandas as pd

# 1. Data Setup
df = pd.read_csv('final_data_v2.csv')
df_clean = df[df['Torque_Nm'] >= 0].copy()
X = df_clean[['Air_temperature_K', 'Process_temperature_K', 'Rotational_speed_rpm', 'Torque_Nm', 'Tool_wear_min']]
# Aur puchenge: "Batao fail hogi ya nahi
y = df_clean['Failure_Label']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
clf = DecisionTreeClassifier(max_depth=3, random_state=42)
clf.fit(X_train, y_train)

# 5. Result Dekhte hain
y_pred = clf.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print(f"Model Accuracy: {accuracy*100:.2f}%")
print("-" * 30)
rules = export_text(clf, feature_names=list(X.columns))
print("Machine Learning Rules (Decision Logic):")
print(rules)