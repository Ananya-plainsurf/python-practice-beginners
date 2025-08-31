# You need to count how many times the number 4 appears in a list of numbers.

# Example

# Input: [1, 4, 6, 4, 7, 4, 9]

# Output: 3 (because 4 appears three times)


def give_output():

    list_input = [1, 4, 6, 4, 7, 4, 9, 96, 4, 3, 54, 7]
    sum = 0

    for item in list_input:
        if item == 4:
            sum += 1
    print(f"'4' appears {sum} times")


give_output()
