import pandas as pd

def load_and_split_data(file_path):
    """
    Load the dataset from a CSV file and split it into control and variant groups based on the 'contact' column.

    Parameters:
    file_path (str): The path to the CSV file.

    Returns:
    pd.DataFrame: The cleaned DataFrame with an additional 'converted' column.
    pd.DataFrame: The control group DataFrame (contact == 'telephone').
    pd.DataFrame: The variant group DataFrame (contact == 'cellular').
    """
    # Load the dataset
    df = pd.read_csv(file_path)

    
    df_clean = df.dropna(subset=['contact', 'deposit'])


    df_clean['converted'] = df_clean['deposit'].apply(lambda x: 1 if x == 'yes' else 0)


    control_group = df_clean[df_clean['contact'] == 'telephone']
    variant_group = df_clean[df_clean['contact'] == 'cellular']

    return df_clean, control_group, variant_group