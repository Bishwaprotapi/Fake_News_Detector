# model/evaluate.py

import os
import pandas as pd
import torch
from sklearn.metrics import accuracy_score, precision_recall_fscore_support
from transformers import BertTokenizer, BertForSequenceClassification
from utils.preprocess import clean_text

# -----------------------------
# PATH SETUP (ABSOLUTE)
# -----------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(BASE_DIR, ".."))

DATASET_PATH = os.path.join(PROJECT_ROOT, "data", "full_dataset.csv")
MODEL_PATH = os.path.join(PROJECT_ROOT, "model", "bert_model")

print("📄 Loading dataset from:", DATASET_PATH)
df = pd.read_csv(DATASET_PATH).sample(2000, random_state=42).reset_index(drop=True)

df["text"] = df["text"].astype(str).apply(clean_text)

# -----------------------------
# LOAD MODEL
# -----------------------------
device = torch.device("cpu")

tokenizer = BertTokenizer.from_pretrained(MODEL_PATH)
model = BertForSequenceClassification.from_pretrained(MODEL_PATH)
model.to(device)
model.eval()

# -----------------------------
# PREDICTION
# -----------------------------
y_true = []
y_pred = []

print("🔍 Evaluating model...")

for text, label in zip(df["text"], df["label"]):
    inputs = tokenizer(
        text,
        return_tensors="pt",
        truncation=True,
        padding=True,
        max_length=128
    ).to(device)

    with torch.no_grad():
        logits = model(**inputs).logits

    pred = torch.argmax(logits, dim=1).item()
    y_pred.append(pred)
    y_true.append(label)

# -----------------------------
# METRICS
# -----------------------------
acc = accuracy_score(y_true, y_pred)
precision, recall, f1, _ = precision_recall_fscore_support(
    y_true, y_pred, average="binary"
)

print("\n📊 Evaluation Results")
print("--------------------")
print(f"Accuracy : {acc:.4f}")
print(f"Precision: {precision:.4f}")
print(f"Recall   : {recall:.4f}")
print(f"F1-score : {f1:.4f}")