import random
a = []
for i in range(100):
    a.append(random.randint(1, 100))
print(a)


acc = 0
for i in range(100):
    if a[i] / 2 == a[i] // 2:
        acc += a[i]
print(acc)