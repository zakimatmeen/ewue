n=int(input("Enter the number of rows"))
for i in range(1, 1+n):
    for j in range(n-i):
        print(" ", end="")
    for j in range (2*i-1):
        print("*", end="")
    print()    

# nicha wla nissa
for i in range(n-1, 0, -1):
    for j in range(n-i):
        print(" ", end="")
    for j in range(2*i-1):
        print("*", end="")
    print()
    
    