import pandas as pd
def remove_rows_from_end(data, num_rows):
    """
    Removes the last `num_rows` rows from the DataFrame `data`.

    Parameters:
    - data (pd.DataFrame): The input DataFrame.
    - num_rows (int): The number of rows to remove from the end.

    Returns:
    - pd.DataFrame: A new DataFrame with the last `num_rows` rows removed.
    """
    if num_rows < 0:
        raise ValueError("num_rows must be a non-negative integer.")
    
    return data.iloc[:-num_rows] if num_rows > 0 else data.copy()
def sort_data(data, sort_by, ascending=True):
    """
    Sorts the DataFrame `data` based on the specified column.

    Parameters:
    - data (pd.DataFrame): The input DataFrame.
    - sort_by (str): The column name to sort by.
    - ascending (bool): Whether to sort in ascending order. Default is True.

    Returns:
    - pd.DataFrame: A new DataFrame sorted by the specified column.
    """
    if sort_by not in data.columns:
        raise ValueError(f"Column '{sort_by}' does not exist in the DataFrame.")
    
    return data.sort_values(by=sort_by, ascending=ascending).reset_index(drop=True)
def remove_rows_for_value_in_range(data, column_name, min_value, max_value):
    """
    Removes rows from the DataFrame `data` where the value in `column_name` is within the specified range.

    Parameters:
    - data (pd.DataFrame): The input DataFrame.
    - column_name (str): The column name to check for values.
    - min_value (float): The minimum value of the range (inclusive).
    - max_value (float): The maximum value of the range (inclusive).

    Returns:
    - pd.DataFrame: A new DataFrame with rows removed where the value in `column_name` is within the specified range.
    """
    if column_name not in data.columns:
        raise ValueError(f"Column '{column_name}' does not exist in the DataFrame.")
    
    return data[~data[column_name].between(min_value, max_value)].reset_index(drop=True)