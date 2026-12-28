# 4. Crypt-Arithmetic problem: SEND + MORE = MONEY
from itertools import permutations


def solve(word1, word2, result):
    letters = sorted(set(word1 + word2 + result))
    if len(letters) > 10:
        return None
    # Weight of each letter in: word1 + word2 - result = 0
    weights = dict.fromkeys(letters, 0)
    for word, sign in ((word1, 1), (word2, 1), (result, -1)):
        for power, ch in enumerate(reversed(word)):
            weights[ch] += sign * 10 ** power
    weight_list = [weights[ch] for ch in letters]
    leading = {letters.index(w[0]) for w in (word1, word2, result)}

    for digits in permutations(range(10), len(letters)):
        if any(digits[i] == 0 for i in leading):
            continue                    # first digit cannot be zero
        if sum(w * d for w, d in zip(weight_list, digits)) == 0:
            return dict(zip(letters, digits))
    return None


a, b, c = "SEND", "MORE", "MONEY"
print(a, "+", b, "=", c)
answer = solve(a, b, c)
if answer is None:
    print("No solution")
else:
    print(answer)
    value = lambda word: "".join(str(answer[ch]) for ch in word)
    print(value(a), "+", value(b), "=", value(c))
