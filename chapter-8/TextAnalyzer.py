# Chapter 8 project - small text analyzer
def analyze(text):
    t = text.strip()
    words = t.count(" ") + 1 if t else 0
    digits = sum(1 for ch in t if ch.isdigit())
    letters = sum(1 for ch in t if ch.isalpha())
    return words, letters, digits

if __name__ == "__main__":
    print(analyze("  Python 3 is fun  "))
