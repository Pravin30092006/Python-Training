def dash_join(s):
    result = ""
    for i in range(len(s)):
        result += s[i]
        if i < len(s) - 1:
            result += "-"
    return result
print(dash_join("abc"))
print(dash_join("python"))
print(dash_join("a"))