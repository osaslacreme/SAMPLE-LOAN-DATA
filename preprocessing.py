# preprocessing.py
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.model_selection import train_test_split
import joblib
from typing import Tuple, Union, List, Optional

def load_loan_data(filepath: str) -> pd.DataFrame:
    """Load and preprocess loan data from CSV file."""
    df = pd.read_csv(filepath)
    df = df.drop('Loan_ID', axis=1, errors='ignore')
    df['Dependents'] = df['Dependents'].replace('3+', '3').fillna('0').astype(int)
    return df

def create_preprocessing_pipeline() -> ColumnTransformer:
    """Create a preprocessing pipeline for loan data."""
    numeric_features = ['ApplicantIncome', 'CoapplicantIncome', 'LoanAmount', 
                       'Loan_Amount_Term', 'Credit_History']
    categorical_features = ['Gender', 'Married', 'Dependents', 
                           'Education', 'Self_Employed', 'Property_Area']
    
    numeric_transformer = Pipeline(steps=[
        ('imputer', SimpleImputer(strategy='median')),
        ('scaler', StandardScaler())])
    
    categorical_transformer = Pipeline(steps=[
        ('imputer', SimpleImputer(strategy='most_frequent')),
        ('onehot', OneHotEncoder(handle_unknown='ignore'))])
    
    preprocessor = ColumnTransformer(
        transformers=[
            ('num', numeric_transformer, numeric_features),
            ('cat', categorical_transformer, categorical_features)])
    
    return preprocessor

def split_data(df: pd.DataFrame, target: str = 'Loan_Status', 
               test_size: float = 0.2, random_state: int = 42) -> Tuple:
    """Split data into features and target, then into train/test sets."""
    X = df.drop(target, axis=1)
    y = df[target]
    return train_test_split(X, y, test_size=test_size, random_state=random_state)

def save_preprocessor(preprocessor: ColumnTransformer, filepath: str) -> None:
    """Save the preprocessor to disk."""
    joblib.dump(preprocessor, filepath)

def load_preprocessor(filepath: str) -> ColumnTransformer:
    """Load a preprocessor from disk."""
    return joblib.load(filepath)