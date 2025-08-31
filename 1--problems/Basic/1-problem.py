# Write a Python program to print the following string in a specific format (see the output).
# Sample String : "Twinkle, twinkle, little star, How I wonder what you are! Up above the world so high, Like a diamond in the sky. Twinkle, twinkle, little star, How I wonder what you are"
# Output :

# Twinkle, twinkle, little star,
# 	How I wonder what you are!
# 		Up above the world so high,
# 		Like a diamond in the sky.
# Twinkle, twinkle, little star,
# 	How I wonder what you are


def main():
    text = (
        "Twinkle, twinkle, little star,\n"
        "\tHow I wonder what you are!\n"
        "\t\tUp above the world so high,\n"
        "\t\t\tLike a diamond in the sky.\n"
        "Twinkle, twinkle, little star,\n"
        "\tHow I wonder what you are!\n"
    )
    print(text)
    print("----------------------different way of writing ------------------------")
    text = """Twinkle, twinkle, little star,"
    "How I wonder what you are!"
            "Up above the world so high,"
                "Like a diamond in the sky."
    "Twinkle, twinkle, little star,"
        "How I wonder what you are!"""
    print(text)


if __name__ == "__main__":
    main()
