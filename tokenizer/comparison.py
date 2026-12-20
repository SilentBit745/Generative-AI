
from transformers import AutoTokenizer

text = input("Enter a sentence: ")

models = {
    "BPE": "gpt2",
    "WordPiece": "bert-base-uncased",
    "SentencePiece": "xlm-roberta-base"
}

for name, model_name in models.items():
    print("\n" + "=" * 40)
    print(name)
    print("=" * 40)

    tokenizer = AutoTokenizer.from_pretrained(model_name)

    tokens = tokenizer.tokenize(text)

    print("Tokens:", tokens)
    print("Token count:", len(tokens))
