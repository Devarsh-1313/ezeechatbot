import requests

def get_embeddings(texts):
    embeddings = []

    for text in texts:
        res = requests.post(
            "http://localhost:11434/api/embeddings",
            json={"model": "nomic-embed-text", "prompt": text}
        )
        embeddings.append(res.json()["embedding"])

    return embeddings