positive = 0
negative = 0

for i in range(2):
    num = int(input("Enter a number: "))

    if num > 0:
        positive = positive + 1
    else:
        negative = negative + 1

print("Positive count:", positive)
print("Negative count:", negative)
print("Program ended")
