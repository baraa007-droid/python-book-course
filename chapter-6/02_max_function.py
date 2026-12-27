# Chapter 6 - defining and calling max (6.2-6.3)
def max(num1, num2):
    if num1 > num2:
        result = num1
    else:
        result = num2
    return result

def main():
    i, j = 5, 2
    k = max(i, j)
    print("The larger number of", i, "and", j, "is", k)

main()
