import hashlib

def content_hash(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()

print(content_hash("Groundswell access"))
print(content_hash("Groundswell access"))
print(content_hash("Groundswell access updated"))