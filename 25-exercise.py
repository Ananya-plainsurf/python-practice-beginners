# encrypt and decrypt

import random
import string

chars = " " + string.ascii_letters + string.digits + string.punctuation
chars = list(chars)
key = chars.copy()

random.shuffle(key)

# print(f"chars: {chars}")
# print(f"keys: {key}")

# encrypt
plain_text = input("Enter to encrypt: ")
cypher_text = ""

for text in plain_text:
    index = chars.index(text)
    cypher_text += key[index]
print("--------------------------------")
print(f"Original text is: {plain_text}")
print(f"Encrypted text is: {cypher_text}")
print("--------------------------------")


# de-encrypt
cypher_text = input("Enter to encrypt: ")
plain_text = ""

for text in cypher_text:
    index = key.index(text)
    plain_text += chars[index]
print("--------------------------------")
print(f"Original text is: {cypher_text}")
print(f"De-encrypted text is: {plain_text}")
print("--------------------------------")
