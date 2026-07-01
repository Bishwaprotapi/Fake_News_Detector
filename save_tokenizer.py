from transformers import BertTokenizer
import os

MODEL_NAME = "sagorsarker/bangla-bert-base"
SAVE_PATH = os.path.join("model", "bert_model")

os.makedirs(SAVE_PATH, exist_ok=True)

tokenizer = BertTokenizer.from_pretrained(MODEL_NAME)
tokenizer.save_pretrained(SAVE_PATH)

print("✅ Tokenizer saved successfully to:", SAVE_PATH)