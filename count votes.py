votes=['A','B','A','C','A','B']
count=0
for i in votes:
    if i=='A':
        count=count+1
        print("votes of A:", count)