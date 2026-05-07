import random

embeddings = [0] * 1000000

for _ in range(500000):

    idx = random.randint(0, 999999)

    embeddings[idx] += 1

print("Ads benchmark completed")