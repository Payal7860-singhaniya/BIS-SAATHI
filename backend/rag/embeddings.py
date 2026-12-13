import torch
import torch.nn.functional as F
from transformers import AutoTokenizer, AutoModel

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

tokenizer = None
model = None


def load_embedding_model():

    global tokenizer, model

    if model is None:

        print("Loading embedding model...")

        tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

        model = AutoModel.from_pretrained(MODEL_NAME)

        model.eval()

        print("Embedding model loaded successfully!")

    return model


def generate_embeddings(text_chunks):

    if not text_chunks:
        print("No text chunks provided!")
        return None

    embedding_model = load_embedding_model()

    inputs = tokenizer(
        text_chunks,
        padding=True,
        truncation=True,
        max_length=256,
        return_tensors="pt"
    )

    with torch.no_grad():

        outputs = embedding_model(**inputs)

        token_embeddings = outputs.last_hidden_state

        attention_mask = inputs["attention_mask"]

        mask = attention_mask.unsqueeze(-1).expand(
            token_embeddings.size()
        ).float()

        sum_embeddings = torch.sum(
            token_embeddings * mask, dim=1
        )

        sum_mask = torch.clamp(mask.sum(dim=1), min=1e-9)

        embeddings = sum_embeddings / sum_mask

        embeddings = F.normalize(embeddings, p=2, dim=1)

    return embeddings.numpy()


if __name__ == "__main__":

    sample_texts = [
        "BIS stands for Bureau of Indian Standards.",
        "BIS provides quality certification in India.",
        "Consumers can register complaints with BIS."
    ]

    vectors = generate_embeddings(sample_texts)

    if vectors is not None:

        print("\nEmbeddings generated successfully!")

        print("Number of vectors:", len(vectors))

        print("Vector dimensions:", vectors.shape)