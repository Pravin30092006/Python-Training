python_club = ["Asha", "Ravi", "Meena", "Karan"]
ai_club = ["Meena", "Divya", "Ravi"]
both_clubs = []
for i in python_club:
    if i in ai_club:
        both_clubs.append(i)
print("Students in both clubs:", both_clubs)