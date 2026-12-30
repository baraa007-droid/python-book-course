# Chapter 15.4/15.5 - palindrome check: substring version and helper version

def is_palindrome_substring(s):
    if len(s) <= 1:
        return True
    if s[0] != s[-1]:
        return False
    return is_palindrome_substring(s[1:-1])


def is_palindrome(s):
    return _helper(s, 0, len(s) - 1)


def _helper(s, low, high):
    if high <= low:
        return True
    if s[low] != s[high]:
        return False
    return _helper(s, low + 1, high - 1)


def main():
    for word in ["moon", "noon", "a", "aba", "ab", "abcba"]:
        print(word, is_palindrome(word), is_palindrome_substring(word))


if __name__ == "__main__":
    main()
