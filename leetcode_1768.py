
s1 = "abcd"
s2 = "pqghjk"

def mergeAlternatively(s1, s2):
    result = [a + b for a, b in zip(s1, s2)]
    result.append(s1[len(s2):])
    result.append(s2[len(s1):])
    return "".join(result)

print(mergeAlternatively(s1, s2))