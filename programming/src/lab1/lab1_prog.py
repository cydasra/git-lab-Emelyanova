#1
a, b, c, d = int(input()), int(input()), int(input()), int(input())
if c - a >= 2 and d - b >= 2:
    print('ВОЙДЕТ')
else:
    print('НЕ ВОЙДЕТ')

#2
a, b = int(input()), int(input())
c, d = int(input()), int(input())
e, f = int(input()), int(input())

# 1. Бьёт ли конь (h) поле (e, f)
h_attacks = 0

if abs(e - c) == 1 and abs(f - d) == 2:
    h_attacks = 1
if abs(e - c) == 2 and abs(f - d) == 1:
    h_attacks = 1

# 2. Может ли ферзь (f) пойти на (e, f)
f_can = 0

if (a, b) != (e, f):
    if a == e:                      # по горизонтали
        f_can = 1
    elif b == f:                    # по вертикали
        f_can = 1
    elif abs(a - e) == abs(b - f):  # по диагонали
        f_can = 1

# 3. Итоговый ответ
if f_can == 1 and h_attacks == 0:
    print('ДА')
else:
    print('НЕТ')