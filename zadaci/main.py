import calculator as calc

a = int(input("Unesi prvi broj: "))
b = int(input("Unesi drugi broj: "))

res1 = calc.add(a, b)
res2 = calc.subtract(a, b)
res3 = calc.multiply(a, b)
res4 = calc.divide(a, b)

print("Sabiranje:", res1)
print("Oduzimanje:", res2)
print("Množenje:", res3)
print("Dijeljenje:", res4)