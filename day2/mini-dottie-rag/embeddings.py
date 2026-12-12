import requests

def embed(text):
    response = requests.post("http://localhost:11434/api/embed",
                             json = {
                                 "model":"embeddinggemma",
                                 "input":text
                             },
                             timeout = 60)

    response.raise_for_status()
    return response.json()["embeddings"][0]

if __name__ == "__main__":
    vector = embed("How do I reset my password?")

    print("Dimensions:", len(vector))
    print("First 10 values:", vector[:10])