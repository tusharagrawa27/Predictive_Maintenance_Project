import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Data load karo (Make sure 'final_data.csv' tumhare folder mein ho)
df = pd.read_csv('final_data.csv')

# Thoda sa safai abhi bhi zaruri hai (Negative torque hata dete hain agar bacha ho to)
df_clean = df[df['Torque_Nm'] >= 0].copy()

# Style set karte hain taaki graphs professional dikhein
sns.set_style("whitegrid")

#Correlation Matrix 
plt.figure(figsize=(10, 6))
# Sirf numbers wale columns lenge
numeric_cols = df_clean.select_dtypes(include=['float64', 'int64'])
sns.heatmap(numeric_cols.corr(), annot=True, cmap='coolwarm', fmt=".2f")
plt.title("Correlation Heatmap: What Causes Failure?")
plt.show()

# Tool Wear vs Failure (Box Plot) 
plt.figure(figsize=(8, 5))
sns.boxplot(x='Failure_Label', y='Tool_wear_min', data=df_clean, palette='Set2')
plt.title("Tool Wear: Normal Machines (0) vs Failed Machines (1)")
plt.xlabel("Machine Status (0 = OK, 1 = Failed)")
plt.ylabel("Tool Wear (minutes)")
plt.show()

#RPM vs Temperature (Scatter Plot)
plt.figure(figsize=(10, 6))
sns.scatterplot(x='Rotational_speed_rpm', y='Process_temperature_K', 
                hue='Failure_Label', data=df_clean, palette='viridis', alpha=0.6)
# Ek threshold line bhi draw kar dete hain (315 K)
plt.axhline(y=315, color='red', linestyle='--', label='Danger Threshold (315 K)')
plt.title("Operating Zones: RPM vs Temperature")
plt.legend()
plt.show()