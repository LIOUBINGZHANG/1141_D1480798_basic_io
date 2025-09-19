a = list(map(int, input("請輸入三個數字（空格分隔）：").split()))
total = a[0] + a[1] + a[2]
mean = total / 3

print(f"數值總和式{total}")
print(f"數值平均式{mean}")