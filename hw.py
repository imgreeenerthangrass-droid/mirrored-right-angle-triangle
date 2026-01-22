n = int(input("Enter the height of the triangle: "))

for i in range(1, n + 1):
    spaces = n - i
    stars = i
    print(" " * spaces + "*" * stars)