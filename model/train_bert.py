import os
import pandas as pd
import torch
from torch.utils.data import Dataset, DataLoader
from transformers import BertTokenizer, BertForSequenceClassification
from utils.preprocess import clean_text

# ---------- ABSOLUTE PATHS ----------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(BASE_DIR, ".."))

DATASET_PATH = os.path.join(PROJECT_ROOT, "data", "full_dataset.csv")
SAVE_DIR = os.path.join(PROJECT_ROOT, "model", "bert_model")

os.makedirs(SAVE_DIR, exist_ok=True)

print("📄 Loading:", DATASET_PATH)
df = pd.read_csv(DATASET_PATH).sample(2000, random_state=42)
df["text"] = df["text"].apply(clean_text)

# ---------- MODEL ----------
tokenizer = BertTokenizer.from_pretrained("sagorsarker/bangla-bert-base")
model = BertForSequenceClassification.from_pretrained(
    "sagorsarker/bangla-bert-base",
    num_labels=2
)

class NewsDataset(Dataset):
    def __init__(self, texts, labels):
        self.enc = tokenizer(texts, padding=True, truncation=True, max_length=128)
        self.labels = labels

    def __getitem__(self, idx):
        item = {k: torch.tensor(v[idx]) for k, v in self.enc.items()}
        item["labels"] = torch.tensor(self.labels[idx])
        return item

    def __len__(self):
        return len(self.labels)

loader = DataLoader(
    NewsDataset(df["text"].tolist(), df["label"].tolist()),
    batch_size=2,
    shuffle=True
)

optimizer = torch.optim.AdamW(model.parameters(), lr=2e-5)

# ---------- TRAIN ----------
print("🚀 Training started...")
model.train()
for batch in loader:
    optimizer.zero_grad()
    loss = model(**batch).loss
    loss.backward()
    optimizer.step()

# ---------- SAVE (CREATES config.json) ----------
print("💾 Saving model...")
model.save_pretrained(SAVE_DIR, safe_serialization=False)
tokenizer.save_pretrained(SAVE_DIR)

print("✅ MODEL SAVED SUCCESSFULLY")
print("📁", SAVE_DIR)