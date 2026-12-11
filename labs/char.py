from collections import Counter, defaultdict
import json

text = "the theory is that the thing is there"
model = defaultdict(Counter)
for a, b, c in zip(text, text[1:], text[2:]):
    model[a + b][c] += 1

print(json.dumps(model, indent=4))
print(model["th"])
print(model["th"].most_common(1))

