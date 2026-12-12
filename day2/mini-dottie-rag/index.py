import json

from KB import knowledge_base
from embeddings import embed

index = []

for doc in knowledge_base:
    index.append({
        "id": doc["id"],
        "text": doc["text"],
        "vector": embed(doc["text"])
    })

with open("index.json", "w", encoding="utf-8") as file:
    json.dump(index, file)

print(f"Indexed {len(index)} documents")