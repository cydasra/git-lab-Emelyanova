import math

# 6
h = float(input())
n = int((2.1 - 0.15)/h)
for x in range(n):
    y = x - 3 * math.cos(1.04 * x) ** 2
    print(x, y)

# 7
#1
#var1
sum1_1 = 1
for x in range(2, 16):
    sum1_1 *= x ** 2 + math.log(x, 2)
print(sum1_1)

#var2
sum1_2 = 1
x = 2
while x <= 15:
    sum1_2 *= x ** 2 + math.log(x, 2)
print(sum1_2)
#2
#var1
sum2_1 = 0
for n in range(1, 13):
    for m in range(1, 16):
        sum2_1 += (1 + (math.log(10, n)) ** (1 // m)) ** 2
print(sum2_1)

#var2
sum2_2 = 0
n,m = 1,1
while n <= 12:
    while m <= 15:
        sum2_2 += (1 + (math.log(10, n)) ** (1 // m)) ** 2
print(sum2_2)

# 8
