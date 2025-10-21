num = [4,8,6]
for i in range(len(num)):
    for j in range(len(num) - 1 - i):
        if num[j] > num[j + 1]:
            num[j], num[j+1] = num[j+1],num[j]
print(num)   
    