def clean_name(name):
    name = name.strip()
    name = name.title()
    return name
print(clean_name(" asha kumar "))
print(clean_name("RAVI"))