def change_int(list_01):
    list_01.append([1, 2, 3])   # 修改传入的列表
    print("函数内修改后的变量：", list_01)

list_01 = [10, 20, 30]
change_int(list_01)
print("函数外变量的值：", list_01)
