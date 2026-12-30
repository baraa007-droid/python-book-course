# Chapter 13.5 - count each letter in a file retrieved from the Web
import urllib.request

def count_letters(s):
    counts = 26 * [0]
    for ch in s:
        if ch.isalpha():
            counts[ord(ch) - ord("a")] += 1
    return counts

def main():
    url = input("Enter a URL for a file: ").strip()
    infile = urllib.request.urlopen(url)
    s = infile.read().decode()
    counts = count_letters(s.lower())
    for i in range(len(counts)):
        if counts[i] != 0:
            print(chr(ord("a") + i), "appears", counts[i],
                  "time" if counts[i] == 1 else "times")

if __name__ == "__main__":
    main()
