def decimal_to_binary():
    user_input=int(input("enter a number to find out its binary version: "))
    if user_input == 0:
        return "0"
    binary=[]
    while user_input > 0:
        remainder= user_input % 2
        binary.append(remainder)
        user_input = user_input // 2
    binary.reverse()
    binary_string=''.join(str(d)for d in binary)
    return binary_string
print(decimal_to_binary())
