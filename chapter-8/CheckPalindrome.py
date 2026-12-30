# Chapter 8.3 - checking palindromes
def isPalindrome(s):
    low, high = 0, len(s) - 1
    while low < high:
        if s[low] != s[high]:
            return False
        low += 1
        high -= 1
    return True

def main():
    s = input("Enter a string: ").strip()
    if isPalindrome(s):
        print(s, "is a palindrome")
    else:
        print(s, "is not a palindrome")

if __name__ == "__main__":
    main()
