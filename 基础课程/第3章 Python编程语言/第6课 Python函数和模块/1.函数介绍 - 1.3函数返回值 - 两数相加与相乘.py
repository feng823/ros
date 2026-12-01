# 函数定义
def calculate(x, y):
    print('x+y=', x + y)
    print('x*y=', x * y)
    return x + y, x * y

# 函数调用
a, b = calculate(y=1, x=2)
print(a, b)
