class student:
    def __init__(self,name,regno,department):
        self.name=name
        self.regno=regno
        self.department=department
s1=student("Alice",101,"BME")
s2=student("Bob",102,"IT")
s3=student("Nancy",103,"MECH")
print("Name:",s1.name)
print("Reg No:",s1.regno)
print("Department:",s1.department)
print("Name:",s2.name)
print("Reg No:",s2.regno)
print("Department:",s2.department)
print("Name:",s3.name)
print("Reg No:",s3.regno)
print("Department:",s3.department)
search = int(input("Enter Reg No to search: "))

for s in students:
    if s.regno == search:
        print("Name:", s.name)
        print("Reg No:", s.regno)
        print("Department:", s.department)
        break
else:
    print("Student not found")