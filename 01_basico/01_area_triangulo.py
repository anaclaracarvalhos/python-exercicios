import math

a = float(input("lado a: "))
b = float(input("lado b: "))
c = float(input("lado c: "))

if a + b <= c or a + c <= b or b + c <= a:
    print("os lados informados não formam um triângulo.")
else:
    s = (a + b + c) / 2  
    area = math.sqrt(s * (s - a) * (s - b) * (s - c))
    print(f"a área do triângulo é {area:.2f}")
