# Predictive_Maintenance_Project
Optimizing heavy machinery maintenance using Data Analytics, Python, and Root Cause Analysis.
About The Project Bridging Mechanical Engineering & Data Science

As a Mechanical Engineer, I’ve always believed that machines 'talk' to us through vibrations and heat before they actually break down. In this project, I wanted to translate that mechanical language into data to solve a critical production problem: Unexpected Machine Breakdowns.

Using a dataset of 2,000+ sensor readings, I built a system to predict equipment failure before it disrupts production. This project simulates a "Smart Factory" environment where data drives supply chain decisions.

Key Technical Achievements

Data Forensics: Engineered a robust cleaning pipeline using Pandas to handle null values via forward-fill logic and removed physical outliers (e.g., impossible RPM spikes), ensuring high data integrity.

Root Cause Analysis (EDA): Conducted a deep-dive analysis using Seaborn. Visualized the physics of failure and identified a critical threshold: machines operating above 320 Kelvin showed a drastic increase in failure rates.

The 'Digital Brain': Developed a Decision Tree Classifier that learned to flag risky patterns automatically, predicting machine failure with 98.25% accuracy.

Supply Chain Automation: Designed a logic flow that triggers an automatic order for spare parts/coolants the moment a machine enters the 'Danger Zone,' enabling Just-in-Time (JIT) maintenance.
