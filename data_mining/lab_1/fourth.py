students = [
    ("Amit",85),
    ("Rita",78),
    ("John",90),
]
for name, marks in students:
        if marks>= 80:
                print(f"{name} scored {marks} marks.")
        else:
                print(f"{name} didn't pass the exam.")
        
        