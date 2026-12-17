# Take input

print("Half Pyramid Pattern Of Stars (*) : ")
n = int(input("Enter The Number Of Rows : "))

# outer loop to handle number of rows

for i in range(n):
    # inner loop to handle number of columns
    for j in range(i+1):
        # display result
        print("* ", end = "")
    print()