def predict_news(text):
    inputs = tokenizer(text, return_tensors="pt", truncation=True, padding=True)
    with torch.no_grad():
        logits = model(**inputs).logits
        probs = torch.softmax(logits, dim=1)

    fake_prob = probs[0][0].item()
    real_prob = probs[0][1].item()

    if fake_prob > 0.6:
        return "Fake News"
    else:
        return "Authentic News"