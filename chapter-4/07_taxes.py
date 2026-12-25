# 4.10 Case study: computing taxes (single filer)
status = 0        # single filer
income = 10000
tax = 0
if status == 0:
    if income <= 8350:
        tax = income * 0.10
    elif income <= 33950:
        tax = 8350 * 0.10 + (income - 8350) * 0.15
    elif income <= 82250:
        tax = 8350 * 0.10 + (33950 - 8350) * 0.15 + (income - 33950) * 0.25
print("Tax is", format(tax, ".2f"))
