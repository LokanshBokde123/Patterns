# Take input from user

rows = int(input("Enter the number of rows : "))
number = 1 # Initialize by 1

print("Floyd's Triangle : ")

for i in range(1, rows + 1):
    # Inner loop for number of columns
    for j in range(1, i + 1):
        # Display result
        print(number, end = " ")
        number += 1
    print()
