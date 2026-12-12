from retrieve import retrieve

test_cases = [
    ("Where can I find Groundswell?", "KB-001"),
    ("my zoom app keeps crashing", "KB-002"),
    ("My VPN is not connecting", "KB-003"),
    ("How do I install a printer?", "KB-004"),
    ("How do I request application access?", "KB-005")
]

hits = 0

for question, expected_id in test_cases:
    results = retrieve(question, k=2)

    retrieved_ids = [
        doc["id"] for doc in results
    ]

    passed = expected_id in retrieved_ids

    if passed:
        hits += 1

    print(
        question,
        retrieved_ids,
        "PASS" if passed else "FAIL"
    )

print("Hit Rate@2:", hits / len(test_cases))