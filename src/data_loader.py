import pandas as pd

def Load_df(csv_path = "../data/faq_data_cleaned.csv"):
    df = pd.read_csv(csv_path)

    for col in ["question", "answer"]:
        df[col] = df[col].astype(str).str.strip()
        df.loc[df[col].isin(["", "nan", "NaN", "None", "null"]), col] = pd.NA

    df = df.dropna(subset=["question", "answer"]).drop_duplicates().reset_index(drop=True)
    df["row_id"] = df.index
    df["source_file"] = csv_path.split("/")[-1]
    return df