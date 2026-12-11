from collections import Counter, defaultdict
import json

text = "i like tea . i like coffee . i like tea . you like tea ."
words = text.split()
model = defaultdict(Counter)
for a, b in zip(words, words[1:]):
    model[a][b] += 1

print(words)
print('\n')
print(words[1:])
print('\n')
print(zip(words, words[1:]))
print('\n')
print(json.dumps(model, indent=4))
print('\n')
print(model["like"])

total = sum(model["like"].values())

print(model["like"]["tea"] / total)
print(model["like"]["zebra"] / total)


