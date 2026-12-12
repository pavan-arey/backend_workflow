from embeddings import embed, cosine_similarity

question = embed("i forgot my password")

documents = [
    "Instructions for resetting your password",
    "How to recover access to your account",
    "How to install a printer",
    "where do i find groundswell"
]

for doc in documents:
    vector = embed(doc)
    score = cosine_similarity(question, vector)
    print(round(score,4), doc)