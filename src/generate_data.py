import pandas as pd
import numpy as np

# Generate Health Dataset 1 (N=2000)
np.random.seed(42)
n1 = 2000

data1 = {
    'Patient_Number': range(1, n1+1),
    'Blood_Pressure_Abnormality': np.random.choice([0, 1], n1),
    'Level_of_Hemoglobin': np.random.uniform(10, 18, n1).round(2),
    'Genetic_Pedigree_Coefficient': np.random.uniform(0, 1, n1).round(3),
    'Age': np.random.randint(18, 80, n1),
    'BMI': np.random.uniform(15, 40, n1).round(1),
    'Sex': np.random.choice([0, 1], n1),
    'Pregnancy': np.random.choice([0, 1], n1),
    'Smoking': np.random.choice([0, 1], n1),
    'salt_content_in_the_diet': np.random.uniform(1000, 10000, n1).round(0),
    'alcohol_consumption_per_day': np.random.uniform(0, 500, n1).round(0),
    'Level_of_Stress': np.random.choice([1, 2, 3], n1),
    'Chronic_kidney_disease': np.random.choice([0, 1], n1),
    'Adrenal_and_thyroid_disorders': np.random.choice([0, 1], n1)
}

df1 = pd.DataFrame(data1)
# df1.to_csv('../data/health_dataset1.csv', index=False)  # Already created

# Generate Health Dataset 2 (N=20000)
n2 = 20000
patients = range(1, n1+1)  # Assuming patients from dataset1
days_per_patient = n2 // n1  # Approx 10 days per patient

data2 = []
for patient in patients:
    for day in range(1, days_per_patient + 1):
        data2.append({
            'Patient_Number': patient,
            'Day_Number': day,
            'Physical_activity': np.random.randint(0, 20000)  # steps per day
        })

df2 = pd.DataFrame(data2)
df2.to_csv('data/health_dataset2.csv', index=False)

print("Sample datasets generated successfully.")
