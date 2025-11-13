"""Unit tests for data loader."""

import pytest
import pandas as pd
from pathlib import Path
from src.training.data_loader import load_data, split_data


def test_load_data_csv(tmp_path):
    """Test loading CSV data."""
    # Create test CSV
    df = pd.DataFrame({'feature1': [1, 2, 3], 'feature2': [4, 5, 6], 'target': [0, 1, 0]})
    csv_path = tmp_path / "test.csv"
    df.to_csv(csv_path, index=False)
    
    # Load data
    loaded_df = load_data(csv_path)
    
    assert len(loaded_df) == 3
    assert len(loaded_df.columns) == 3


def test_split_data():
    """Test data splitting."""
    df = pd.DataFrame({
        'feature1': [1, 2, 3, 4, 5],
        'feature2': [6, 7, 8, 9, 10],
        'target': [0, 1, 0, 1, 0]
    })
    
    X_train, X_test, y_train, y_test = split_data(df, 'target', test_size=0.4, random_state=42)
    
    assert len(X_train) == 3
    assert len(X_test) == 2
    assert len(y_train) == 3
    assert len(y_test) == 2

