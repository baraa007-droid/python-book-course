# Chapter 6 - positional and keyword arguments (6.5)
def nPrintln(message, n):
    for i in range(n):
        print(message)

nPrintln('a', 3)                 # positional
nPrintln(n=2, message='good')    # keyword, any order
