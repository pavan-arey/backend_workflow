import json

from embeddings import embed, cosine_similarity


def retrieve(question, k=2):
    with open("index.json", encoding="utf-8") as file:
        index = json.load(file)

    question_vector = embed(question)

    results = []

    for doc in index:
        score = cosine_similarity(
            question_vector,
            doc["vector"]
        )

        results.append({
            "id": doc["id"],
            "text": doc["text"],
            "score": score
        })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results[:k]

if __name__ == "__main__":
    print(retrieve("Where can I find Groundswell?"))