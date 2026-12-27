# Chapter 6 - scope of variables (6.9)
globalVar = 1

def f1():
    localVar = 2
    print(globalVar, localVar)

f1()
print(globalVar)
# print(localVar)  # NameError: local variable is out of scope

x = 1
def f2():
    x = 2  # local x shadows the global x
    print("inside:", x)

f2()
print("outside:", x)
