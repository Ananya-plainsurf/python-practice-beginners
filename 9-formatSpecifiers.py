# format specifiers = {value: flags} format a value based on what 
                        # flags are inserted

# .(number)f = round to that many decimal places (fixed point)
# :(number) = allocate that many spaces
# :03 = allocate and zero pad that many spaces
# :< = left justify
# :> = right justify
# :^ = center align
# :+ = use a plus sign to indicate positive value 
# := = place sign to leftmost position
# : = insert a space before positive number
# :, = comma separator

price1 = 231.123313
price2 = -2312.12
price3 = 98900.89

print(f"format specifier for price 1: {price1:.3f}")
print(f"format specifier for price 2: {price2:.3f}")
print(f"format specifier for price 3: {price3:.3f}")
# format specifier for price 1: 231.123
# format specifier for price 2: -2312.120
# format specifier for price 3: 98900.890
print("----------------------------------------")
print(f"format specifier for price 1: {price1:10}")
print(f"format specifier for price 2: {price2:10}")
print(f"format specifier for price 3: {price3:10}")
# format specifier for price 1: 231.123313
# format specifier for price 2:   -2312.12
# format specifier for price 3:   98900.89
print("----------------------------------------")
print(f"format specifier for price 1: {price1:010}")
print(f"format specifier for price 2: {price2:010}")
print(f"format specifier for price 3: {price3:010}")
# format specifier for price 1: 231.123313
# format specifier for price 2: -002312.12
# format specifier for price 3: 0098900.89
print("----------------------------------------")
print(f"format specifier for price 1: {price1:>010}")
print(f"format specifier for price 2: {price2:>010}")
print(f"format specifier for price 3: {price3:>010}")
# format specifier for price 1: 231.123313
# format specifier for price 2: 00-2312.12
# format specifier for price 3: 0098900.89
print("----------------------------------------")
print(f"format specifier for price 1: {price1:<010}")
print(f"format specifier for price 2: {price2:<010}")
print(f"format specifier for price 3: {price3:<010}")
# format specifier for price 1: 231.123313
# format specifier for price 2: -2312.1200
# format specifier for price 3: 98900.8900
print("----------------------------------------")
print(f"format specifier for price 1: {price1:+,}")
print(f"format specifier for price 2: {price2:+,}")
print(f"format specifier for price 3: {price3:+,}")
# format specifier for price 1: +231.123313
# format specifier for price 2: -2,312.12
# format specifier for price 3: +98,900.89