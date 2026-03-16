"""Burrows-Wheeler Transform — reversible text transform for compression."""
def transform(s):
    s = s + "\x00"
    rotations = sorted(s[i:] + s[:i] for i in range(len(s)))
    bwt = "".join(r[-1] for r in rotations)
    return bwt

def inverse(bwt):
    table = [""] * len(bwt)
    for _ in range(len(bwt)):
        table = sorted(bwt[i] + table[i] for i in range(len(bwt)))
    for row in table:
        if row.endswith("\x00"):
            return row[:-1]

if __name__ == "__main__":
    text = "banana"
    bwt = transform(text)
    print(f"Original: {text}")
    print(f"BWT: {repr(bwt)}")
    restored = inverse(bwt)
    print(f"Inverse: {restored}")
    assert restored == text
    assert inverse(transform("abracadabra")) == "abracadabra"
    print("All tests passed!")
