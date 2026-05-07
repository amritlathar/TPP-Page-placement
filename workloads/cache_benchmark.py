from collections import OrderedDict

cache = OrderedDict()

for i in range(100000):

    key = i % 50

    cache[key] = i

    if len(cache) > 50:

        cache.popitem(last=False)

print("Cache benchmark completed")