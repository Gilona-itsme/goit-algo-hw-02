def check_balance(expression):
    new_stack = []
    my_dict = {')': '(', '}': '{', ']': '['}

    opening = set(my_dict.values())

    for char in expression:
        if char not in '(){}[]':
            continue
        if char in opening:
            new_stack.append(char)
        elif char in my_dict:
            if not new_stack:
                return f"{expression}: asymmetrically"
            top_element = new_stack.pop()
            if my_dict[char] != top_element:
                return f"{expression}: asymmetrically"
            

    return f"{expression}: symmetrically" if not new_stack else f"{expression}: asymmetrically"

print("( ){[ 1 ]( 1 + 3 )( ){ }}:", check_balance("( ){[ 1 ]( 1 + 3 )( ){ }}"))
print("( 23 ( 2 - 3);:", check_balance("( 23 ( 2 - 3);"))
print("( 11 }:", check_balance("( 11 }"))


