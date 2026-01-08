num = input("Enter a number: ")
i = 0
count = 0
while i < len(num):
    if num[i].isdigit():
        count += 1
    i += 1
    print("Number of digits", count)