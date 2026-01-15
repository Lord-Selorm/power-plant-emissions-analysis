"""
Data utilities for power plant emissions analysis.
"""

import pandas as pd
import numpy as np
from typing import List, Dict, Tuple


def load_emissions_data(filepath: str) -> pd.DataFrame:
    """
    Load and preprocess emissions data.
    
    Args:
        filepath: Path to the CSV file
        
    Returns:
        Preprocessed DataFrame with datetime columns
    """
    df = pd.read_csv(filepath)
    df['date'] = pd.to_datetime(df['date'])
    return df


def calculate_emission_metrics(df: pd.DataFrame) -> Dict:
    """
    Calculate key emission metrics.
    
    Args:
        df: Emissions DataFrame
        
    Returns:
        Dictionary with calculated metrics
    """
    emission_cols = ['emissions_co2', 'emissions_nox', 'emissions_so2']
    
    metrics = {
        'total_emissions': df[emission_cols].sum().to_dict(),
        'mean_emissions': df[emission_cols].mean().to_dict(),
        'median_emissions': df[emission_cols].median().to_dict(),
        'std_emissions': df[emission_cols].std().to_dict(),
        'max_emissions': df[emission_cols].max().to_dict(),
        'min_emissions': df[emission_cols].min().to_dict(),
    }
    
    return metrics


def get_top_emitters(df: pd.DataFrame, n: int = 5) -> pd.DataFrame:
    """
    Get top emitting plants by total emissions.
    
    Args:
        df: Emissions DataFrame
        n: Number of top emitters to return
        
    Returns:
        DataFrame with top emitters
    """
    emission_cols = ['emissions_co2', 'emissions_nox', 'emissions_so2']
    df_copy = df.copy()
    df_copy['total_emissions'] = df_copy[emission_cols].sum(axis=1)
    
    return df_copy.nlargest(n, 'total_emissions')


def calculate_emission_intensity(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate emission intensity ratios.
    
    Args:
        df: Emissions DataFrame
        
    Returns:
        DataFrame with emission intensity columns
    """
    df_copy = df.copy()
    
    # Calculate ratios (NOx and SO2 per unit of CO2)
    df_copy['nox_per_co2'] = df_copy['emissions_nox'] / df_copy['emissions_co2']
    df_copy['so2_per_co2'] = df_copy['emissions_so2'] / df_copy['emissions_co2']
    
    return df_copy


def detect_outliers(df: pd.DataFrame, column: str, method: str = 'iqr') -> pd.DataFrame:
    """
    Detect outliers in emission data.
    
    Args:
        df: Emissions DataFrame
        column: Column to check for outliers
        method: Method to use ('iqr' or 'zscore')
        
    Returns:
        DataFrame with outlier flag
    """
    df_copy = df.copy()
    
    if method == 'iqr':
        Q1 = df_copy[column].quantile(0.25)
        Q3 = df_copy[column].quantile(0.75)
        IQR = Q3 - Q1
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR
        df_copy['is_outlier'] = (df_copy[column] < lower_bound) | (df_copy[column] > upper_bound)
    
    elif method == 'zscore':
        z_scores = np.abs((df_copy[column] - df_copy[column].mean()) / df_copy[column].std())
        df_copy['is_outlier'] = z_scores > 3
    
    return df_copy


def create_time_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Create time-based features for analysis.
    
    Args:
        df: DataFrame with date column
        
    Returns:
        DataFrame with additional time features
    """
    df_copy = df.copy()
    
    df_copy['year'] = df_copy['date'].dt.year
    df_copy['month'] = df_copy['date'].dt.month
    df_copy['day'] = df_copy['date'].dt.day
    df_copy['day_of_week'] = df_copy['date'].dt.dayofweek
    df_copy['quarter'] = df_copy['date'].dt.quarter
    
    return df_copy


def aggregate_by_period(df: pd.DataFrame, period: str = 'M') -> pd.DataFrame:
    """
    Aggregate emissions by time period.
    
    Args:
        df: Emissions DataFrame
        period: Period for aggregation ('D', 'W', 'M', 'Q', 'Y')
        
    Returns:
        Aggregated DataFrame
    """
    emission_cols = ['emissions_co2', 'emissions_nox', 'emissions_so2']
    
    df_copy = df.copy().set_index('date')
    aggregated = df_copy[emission_cols].resample(period).sum()
    
    return aggregated.reset_index()


if __name__ == "__main__":
    # Example usage
    filepath = "../data/raw/power_plant_gas_emissions.csv"
    df = load_emissions_data(filepath)
    
    print("Data loaded successfully!")
    print(f"Shape: {df.shape}")
    print(f"Date range: {df['date'].min()} to {df['date'].max()}")
    
    metrics = calculate_emission_metrics(df)
    print("\nEmission Metrics:")
    for key, values in metrics.items():
        print(f"{key}: {values}")
