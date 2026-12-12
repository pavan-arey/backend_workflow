import requests
import math

def embed(text):
    response = requests.post("http://localhost:11434/api/embed",
                             json = {
                                 "model":"embeddinggemma",
                                 "input":text
                             },
                             timeout = 60)

    response.raise_for_status()
    return response.json()["embeddings"][0]


import math

def cosine_similarity(a, b):
    if len(a) != len(b):
        raise ValueError("Vector dimensions must match")

    dot_product = sum(x * y for x, y in zip(a, b))

    magnitude_a = math.sqrt(sum(x * x for x in a))
    magnitude_b = math.sqrt(sum(y * y for y in b))

    if magnitude_a == 0 or magnitude_b == 0:
        raise ValueError("Zero-length vector")

    return dot_product / (magnitude_a * magnitude_b)


if __name__ == "__main__":
    vector = embed("How do I reset my password?")

    print("Dimensions:", len(vector))
    print("First 10 values:", vector[:10])
    assert math.isclose(
        cosine_similarity([1, 0], [1, 0]), 1.0
    )

    assert math.isclose(
        cosine_similarity([1, 0], [0, 1]), 0.0
    )