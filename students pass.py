students=[12, 7, 9, 20, 5, 8]
passed=[0]
failed=[0]
for i in students:
    if i>=10:
        passed.append(i)
    else:
        failed.append(i)
print("Students passed:", passed[1:])
print("Students failed:", failed[1:])
