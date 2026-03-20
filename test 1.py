s, e = map(int, input().split())
a = 0
b = 1
n = []

while (a <= e):
    if (a >= s):
        n.append(a)
    a, b = b, a + b
    
if (n):
    print(*n)
else:
    print("В заданном диапазоне нет чисел Фибоначчи")
