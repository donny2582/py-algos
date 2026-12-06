sum = 0
for i in range(-5, 101, 7):
    sum = sum + 1
print(sum)

value = 100
sum = 0
while sum <3000:
    value -=20
    if value < 0: break
    sum += value
print(sum)
def F(x,y):
    k= 0
    for i in range(x, 0, -1):
        for j in range(y, 0, -1):
            k += 1
    return k
print(F(10, 5))

#目前的題意就是e^(-x^2)的展開式，前七項的總和
def fun(x):
    total = 0
    de = 1                  # 分母 i!，從 0! = 1 開始
    for i in range(0, 7):
        if i > 0:
            de = de * i     # 1!, 2!, 3!, ... 逐步乘上去
        total = total + (-1)**i * x**(i*2) / de
    return total

# x = float(input())
print(fun(2))

x = 2
total = 0
num = 1      # 分子 x^(2i)
den = 1      # 分母 i!
sign = 1     # 正負號
for i in range(0,7,1):
    if i > 0:
        num = num * x * x    # x^2, x^4, x^6, ...
        den = den * i        # 1!, 2!, 3!, ...
        sign = -sign         # +, -, +, -, ...
    total = total + sign * num / den
print(total)

x = 2  # 自行設定 x
total = 0
term = 1                          # 第 0 項：1
for i in range(0,7,1):
    if i > 0:
        term = term * (-x * x) / i   # 下一項 = 上一項 × (−x²) / i
    total = total + term
print(total)