
name = "Eliza"
age1 = 20
age2 = "20"
major = "Financial Engineering" 
gpa = 3.5
is_scholar = True

print("=" * 20)
print(f"Name        :   {name}")
print(f"Age1         :   {age1}")
print(f"Age2        :   {age2}")
print(f"Major       :   {major}")
print(f"GPA         :   {gpa:.2f}")
print(f"Scholar     :   {is_scholar}")
print("=" * 20)
for value in (name, age1, age2, major, gpa, is_scholar):
    print(repr(value), "->", type(value).__name__)
