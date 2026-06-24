import pandas as pd


def load_raw_data(file):
    return pd.read_csv(
        f"https://raw.githubusercontent.com/dicodingacademy/dicoding_dataset/main/DicodingCollection/{file}"
    )


def print_duplicate_count(df):
    """
    Print the total number of duplicate rows in a pandas DataFrame.

    Parameters
    ----------
    df : pandas.DataFrame
        The DataFrame to inspect.
    """
    print("Total number of duplicate rows:", df.duplicated().sum())
