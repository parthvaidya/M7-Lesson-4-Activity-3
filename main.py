n = int(input("Enter a number: "))

total = 0
count = 1

while count <= n:
    total += count
    count += 1

print(f"The sum of the first {n} natural numbers is {total}")