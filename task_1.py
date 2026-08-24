# Part 1
try:
    number = int(input("Enter the number: "))
    if number > 7:
        print("Hello")
except ValueError:
    print("The number must be an integer")


# Part 2
expected_name = "John"
name = input("Enter the name: ")

if name == expected_name:
    print(f"Hello, {expected_name}")
else:
    print("There is no such name")


# Part 3
try:
    num_array = list(map(int, input("Enter numeric array (space-separated numbers): ").split()))
    multiples_of_3 = [x for x in num_array if x % 3 == 0]
    print(*multiples_of_3)
except ValueError:
    print("Array must contain only integers separated by spaces")
