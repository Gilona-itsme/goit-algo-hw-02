from collections import deque

def is_palindrome_line(string):
   ## normalize_string = "".join(string.lower().split())
    normalize_string = string.replace(" ", "").lower()

    new_queue = deque(normalize_string)

    while len(new_queue) > 1:
        if new_queue.popleft() != new_queue.pop():
            return False
    return True



print(is_palindrome_line(""))
print(is_palindrome_line("hello"))
print(is_palindrome_line("радар"))
print(is_palindrome_line("{({[()]})}"))