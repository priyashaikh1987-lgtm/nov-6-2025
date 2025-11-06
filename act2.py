num = int(input("enter the number: "))
temp = num
numlen = 0
while temp > 0:
    numlen = numlen + 1
    temp = int(temp / 10)
if numlen >= 4:
    numlen = int (numlen / 2)
    chk = 0
    while num > 0:
        rem = num % 10
        if chk == numlen:
            mid1 = rem
        elif chk == (numlen - 1):
            mid2 = rem
        num = int(num / 10)
        chk = chk + 1
    product = mid1 * mid2
    print(product)
else:
    print("it is not 4 or more than 4 diget number ")