import pandas as pd
import os

DATA_DIR = "data"

files = {
    "Authentic-48K.csv": 1,
    "LabeledAuthentic-7K.csv": 1,
    "Fake-1K.csv": 0,
    "LabeledFake-1K.csv": 0,
}

def get_text_col(df):
    for c in df.columns:
        if c.lower() in ["text", "content", "news", "article"]:
            return c
    return df.columns[0]

dfs = []
for file, label in files.items():
    df = pd.read_csv(os.path.join(DATA_DIR, file))
    col = get_text_col(df)
    df = df[[col]]
    df.columns = ["text"]
    df["label"] = label
    dfs.append(df)

final_df = pd.concat(dfs).sample(frac=1, random_state=42)
final_df.to_csv(os.path.join(DATA_DIR, "full_dataset.csv"), index=False)

print("✅ full_dataset.csv created")