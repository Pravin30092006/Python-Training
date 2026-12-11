def count_char(s, ch):
    count = 0
    for i in s:
        if i == ch:
            count += 1
    return count
print(count_char("banana", "a"))
print(count_char("hello", "z"))
print(count_char("Banana", "b"))