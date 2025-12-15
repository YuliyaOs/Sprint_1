
def digit_root(num):
    count = 0
    for n in str(num):
        count += int(n)
    num = count
    while num > 9:
        num = digit_root(num)
    return num


num = 88888888

print(digit_root(num))
