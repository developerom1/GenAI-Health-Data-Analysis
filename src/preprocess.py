import pandas as pd
import numpy as np
import os

def load_datasets():
    """Load the two health datasets."""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(base_dir)
    df1 = pd.read_csv(os.path.join(project_root, 'data', 'health_dataset1.csv'))
    df2 = pd.read_csv(os.path.join(project_root, 'data', 'health_dataset2.csv'))
    return df1, df2

def preprocess_dataset1(df):
    """Preprocess Health Dataset 1: Handle missing values, data types."""
    # Handle missing values (fill with mean for numeric, mode for categorical)
    for col in df.columns:
        if df[col].dtype in ['float64', 'int64']:
            df[col].fillna(df[col].mean(), inplace=True)
        else:
            df[col].fillna(df[col].mode()[0], inplace=True)
    # Ensure correct data types
    df['Patient_Number'] = df['Patient_Number'].astype(int)
    df['Blood_Pressure_Abnormality'] = df['Blood_Pressure_Abnormality'].astype(int)
    df['Sex'] = df['Sex'].astype(int)
    df['Pregnancy'] = df['Pregnancy'].astype(int)
    df['Smoking'] = df['Smoking'].astype(int)
    df['Level_of_Stress'] = df['Level_of_Stress'].astype(int)
    df['Chronic_kidney_disease'] = df['Chronic_kidney_disease'].astype(int)
    df['Adrenal_and_thyroid_disorders'] = df['Adrenal_and_thyroid_disorders'].astype(int)
    return df

def preprocess_dataset2(df):
    """Preprocess Health Dataset 2: Handle missing values, data types."""
    # Handle missing values
    df.fillna(df.mean(numeric_only=True), inplace=True)
    # Ensure correct data types
    df['Patient_Number'] = df['Patient_Number'].astype(int)
    df['Day_Number'] = df['Day_Number'].astype(int)
    df['Physical_activity'] = df['Physical_activity'].astype(float)
    return df
