# Part A

#Cnverts string "7" into integer 7 and adds it to float 3.5, resulting in float 10.5.
a = int("7") + 3.5

#Converts integer 10 into string "10". Multipying a string by 3 repeats the string 3 times.
b = str(10) * 3

#An empty string "" evaluate to False, whereas a string containing a space " " is non-empty, evaluating to True
c = bool(""), bool(" ")

#Removes the decimal part (.99), keeping only the whole number 3.
d = int(3.99)

#Reads scientific text "1e3" (1 x 10^3) as a decimal number 1000.0
e = float("1e3")

#True becomes 1, and "2.5" beacomes decimal 2.5. Added together, they make 3.5
f = int(True) + float("2.5")

#Rounds to the nearest even number. 2.5 goes to 2, 3.5 gose to 4.
g = round(2.5), round(3.5)

#Division (/) in Python always returns a decimal type (floaat), even if it divides evenly (5.0)
h = type(10 / 2)

print("\nA    :", a)
print("B    :", b)
print("C    :", c)
print("D    :", d)
print("E    :", e)
print("F    :", f)
print("G    :", g)
print("H    :", h, "\n")


#Part B

def safe_int(text):
    text = text.strip()
    if text.lstrip("-").isdigit():
        return int(text)
    try:
        return int(float(text))
    except ValueError:
        return None

for sample in ["42", "-8", "3.9", "abc", ""]:
    print(repr(sample), "->", safe_int(sample))


#Part C

def main():
    value1 = input("\nEnter the first number: ")
    value2 = input("Enter the second number: ")

    num1 = safe_int(value1)
    num2 = safe_int(value2)
    
    if num1 is not None and num2 is not None:
        total = num1 + num2
        print(f"The sum of {num1} and {num2} is: {total}")
    else:
        print(f"Friendly message: One or both of the inputs are not a valid number! Please try again.\n")
if __name__ == "__main__":
    main()