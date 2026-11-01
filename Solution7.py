def digit_sum(n):
    total = 0
    temp = abs(n)

    while temp > 0:
        total += temp % 10
        temp //= 10
    return total

def revers_number(n):
    rev = 0
    temp = abs(n)

    while temp > 0:
        digit = temp % 10
        rev = rev * 10 + digit
        temp //= 10 
    return -rev if n < 0 else rev

def is_palindrome(n):
    if n < 0:
        return False
    return n == revers_number(n)

test_numbers = [2026, 12321, 9875]
for num in test_numbers:
    d_sum = digit_sum(num)
    rev_num = revers_number(num)
    pal = is_palindrome(num)
    print(f"{num}: digit sum = {d_sum}, reversed = {rev_num}, palindrome = {pal}")

palindrome_count = 0
for i in range(10, 999):
    if is_palindrome(i):
        palindrome_count += 1
print(f"Palindromes frome 10 to 999: {palindrome_count}")