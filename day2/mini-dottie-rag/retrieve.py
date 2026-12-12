from KB import knowledge_base
from embeddings import embed, cosine_similarity

'''
for doc in knowledge_base:
    print(doc['text'])
'''

embeddings = {}
for doc in knowledge_base:
    embeddings[doc['id']] = embed(doc['text'])

#print(embeddings)

question_embed = embed("Where can I find Groundswell?")
for doc_id, text in embeddings.items():
    print(doc_id, cosine_similarity(question_embed,text))


'''
print(retrieve("I forgot my password"))

print(retrieve("How do I connect a printer?"))
'''