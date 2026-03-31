from model import load_model

def train():
    model, tokenizer = load_model()
    print("Training started...")

if __name__ == "__main__":
    train()