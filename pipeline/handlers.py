import pandas as pd
import numpy as np
from .base_handler import Handler

class DropUnnamedColumnHandler(Handler):
    """Drop columns with names like 'Unnamed: ...'."""
    def _process(self, df: pd.DataFrame):
        return df.loc[:, ~df.columns.str.contains('^Unnamed')]

class EncodeGenderHandler(Handler):
    """Split 'Пол, возраст' into separate 'Пол' column and encode to 0/1.

    If column doesn't exist, method is a no-op.
    """
    def _process(self, df: pd.DataFrame):
        if 'Пол, возраст' in df.columns:
            df['Пол'] = df['Пол, возраст'].str.split(',').str[0]
            df['Пол'] = df['Пол'].map({'Мужской': 0, 'Женский': 1})
        return df

class SalaryHandler(Handler):
    """Clean and cast salary column 'ЗП' to numeric. Missing -> 0.

    Consider better imputation depending on downstream analysis.
    """
    def _process(self, df: pd.DataFrame):
        if 'ЗП' in df.columns:
            df['ЗП'] = pd.to_numeric(df['ЗП'], errors='coerce').fillna(0)
        return df

class FeatureTargetSplitHandler(Handler):
    """Final handler: split numeric features into X and target y.


    Returns tuple (x, y) where x is numeric feature matrix and y is target vector.
    """
    def _process(self, df: pd.DataFrame):
        x = df.drop(columns=['ЗП'], errors='ignore').select_dtypes(include=[np.number]).to_numpy()
        y = df['ЗП'].to_numpy() if 'ЗП' in df.columns else np.zeros(len(df))
        return x, y
