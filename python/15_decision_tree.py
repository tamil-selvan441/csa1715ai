# 15. Decision Tree using the ID3 algorithm (Play Tennis data set)
from collections import Counter
from math import log2

FEATURES = ["Outlook", "Temperature", "Humidity", "Wind"]
DATA = [
    ["Sunny", "Hot", "High", "Weak", "No"],
    ["Sunny", "Hot", "High", "Strong", "No"],
    ["Overcast", "Hot", "High", "Weak", "Yes"],
    ["Rain", "Mild", "High", "Weak", "Yes"],
    ["Rain", "Cool", "Normal", "Weak", "Yes"],
    ["Rain", "Cool", "Normal", "Strong", "No"],
    ["Overcast", "Cool", "Normal", "Strong", "Yes"],
    ["Sunny", "Mild", "High", "Weak", "No"],
    ["Sunny", "Cool", "Normal", "Weak", "Yes"],
    ["Rain", "Mild", "Normal", "Weak", "Yes"],
    ["Sunny", "Mild", "Normal", "Strong", "Yes"],
    ["Overcast", "Mild", "High", "Strong", "Yes"],
    ["Overcast", "Hot", "Normal", "Weak", "Yes"],
    ["Rain", "Mild", "High", "Strong", "No"],
]


def entropy(rows):
    counts = Counter(row[-1] for row in rows)
    return -sum(n / len(rows) * log2(n / len(rows)) for n in counts.values())


def split(rows, col):
    groups = {}
    for row in rows:
        groups.setdefault(row[col], []).append(row)
    return groups


def information_gain(rows, col):
    remainder = sum(len(g) / len(rows) * entropy(g)
                    for g in split(rows, col).values())
    return entropy(rows) - remainder


def build(rows, cols):
    labels = Counter(row[-1] for row in rows)
    if len(labels) == 1 or not cols:
        return labels.most_common(1)[0][0]
    best = max(cols, key=lambda c: information_gain(rows, c))
    remaining = [c for c in cols if c != best]
    return {"col": best,
            "branches": {value: build(group, remaining)
                         for value, group in split(rows, best).items()}}


def show(tree, indent=""):
    if isinstance(tree, str):
        print(indent + "->", tree)
        return
    for value, branch in tree["branches"].items():
        print(f"{indent}{FEATURES[tree['col']]} = {value}")
        show(branch, indent + "    ")


def predict(tree, sample):
    while not isinstance(tree, str):
        tree = tree["branches"].get(sample[tree["col"]], "Unknown")
    return tree


tree = build(DATA, list(range(len(FEATURES))))
print("Decision Tree:")
show(tree)
sample = ["Sunny", "Cool", "High", "Strong"]
print("\nSample:", sample)
print("Play Tennis?", predict(tree, sample))
