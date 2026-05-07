cache = {}

for i in range(100000):

    key = i % 100

    cache[key] = i

print("Web benchmark completed")