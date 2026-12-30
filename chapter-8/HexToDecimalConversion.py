# Chapter 8.4 - converting hexadecimals to decimals
def hexCharToDecimal(ch):
    if "A" <= ch <= "F":
        return 10 + ord(ch) - ord("A")
    return ord(ch) - ord("0")

def hexToDecimal(hex):
    decimalValue = 0
    for ch in hex:
        if "A" <= ch <= "F" or "0" <= ch <= "9":
            decimalValue = decimalValue * 16 + hexCharToDecimal(ch)
        else:
            return None
    return decimalValue

def main():
    hex = input("Enter a hex number: ").strip()
    decimal = hexToDecimal(hex.upper())
    if decimal is None:
        print("Incorrect hex number")
    else:
        print("The decimal value for hex number", hex, "is", decimal)

if __name__ == "__main__":
    main()
