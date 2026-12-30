import math
#1
x = float(input())
if x < 1:
    y = math.atan(1 / (x - 1))
elif x > 1:
    y = abs(math.cos(((x - 3 ) ** 2 ) / (x ** 2 + 10)))
else:
    y = math.log(math.e, (8 * x ** 2 + x + 3))
print(y)

#2
a = float(input('Введите a: '))
b = float(input('Введите b: '))
x = float(input('Введите x: '))
z = math.log(math.e, abs(b * (x ** 2)))
if x < a:
    y = 2.8 * math.sin(a * x) ** 2 - b * (x ** 3) * z
elif x > b ** 2:
    y = math.exp(2.5 * a * x) + z * a * b * x
else:
    y = z * math.cos(a * x + b) ** 2 + math.log(math.e, z)
print('Значение z: ', z)
print('Значение y: ', y)