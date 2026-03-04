total = 0
num = int(input("PLease swipe the items over the QR scanner: "))

while num != 0:
    total += num
    num = int(input("Please swipe the items over the QR scanner: "))
print("Total: ", total)