n = 10
num = [0, 1]
[num.append(num[-1] + num[-2]) for _ in range(n - 2)]
print(num)

