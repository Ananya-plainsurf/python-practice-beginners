# indexing = accessing elements of a sequence using [] (indexing operator)
    # [start : end : step]

credit_card_num = "1234-5678-9012"

print(credit_card_num[0:5]) #1234-
print(credit_card_num[:8]) #1234-567
print(credit_card_num[-5:]) #-9012
print(credit_card_num[-5:len(credit_card_num)]) #-9012
print(credit_card_num[::2]) #13-6891
print(credit_card_num[::-1]) #2109-8765-4321