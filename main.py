def process(text):
    result = ""
    for i, ch in enumerate(text):
        if i % 2 == 0:
            result += ch.upper()
        else:
            result += ch.lower()
    return result

if __name__ == "__main__":
    import sys
    line = sys.stdin.readline().strip()
    print(process(line))