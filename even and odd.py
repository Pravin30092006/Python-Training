numbers=[12,7,9,20,5,8]
even=[0]
odd=[0]
for i in numbers:
    if i%2==0:
        even.append(i)
    else:
        odd.append(i)
print("Even numbers:", even[1:])
print("Odd numbers:", odd[1:])