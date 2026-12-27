# Chapter 6 - generating random ASCII characters (6.12)
# This module can be imported by other programs.
from random import randint

def getRandomCharacter(ch1, ch2):
    return chr(randint(ord(ch1), ord(ch2)))

def getRandomLowerCaseLetter():
    return getRandomCharacter('a', 'z')

def getRandomUpperCaseLetter():
    return getRandomCharacter('A', 'Z')

def getRandomDigitCharacter():
    return getRandomCharacter('0', '9')

def getRandomASCIICharacter():
    return chr(randint(0, 127))

if __name__ == "__main__":
    for i in range(50):
        print(getRandomLowerCaseLetter(), end="")
        if (i + 1) % 25 == 0:
            print()
