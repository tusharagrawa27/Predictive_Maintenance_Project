import pandas as pd
import numpy as np

df = pd.read_csv('machine_sensor_data.csv')

df['Air_temperature_K'] = df['Air_temperature_K'].fillna(method='ffill')
# to check which colulm have null values
print("null values in cols ",df.isnull().sum())
# df.to_csv('machine_sensor_data.csv')
# to check is value above 2000 dgree celcious
print("max temp of processes ",df['Process_temperature_K'].max())
# to check how much is the max rpm
print("max value of rpm ",df['Rotational_speed_rpm'].max())
# finding row no of that row
print("row no of 50k rpm \n",df.loc[(df.Rotational_speed_rpm == 50000)])
df.loc[10 ,'Rotational_speed_rpm'] = df['Rotational_speed_rpm'].mean()
print(df.loc[10,'Rotational_speed_rpm'])

condition_good_rpm = df['Rotational_speed_rpm'] < 10000  # Safety buffer (let's say 10k max limit)
condition_positive_torque = df['Torque_Nm'] >= 0
df_clean = df[condition_good_rpm & condition_positive_torque].copy()
print(df_clean.head(20))
df_clean.to_csv('final_data_v2.csv', index=False)
print("Data Cleaned and Saved Successfully.")