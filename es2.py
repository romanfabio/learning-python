# Palindrome Checker
def is_palindrome(s):
    i = 0
    while i < len(s)/2 +1:
        if s[i] != s[-i-1]:
            return False
        i = i+1
    return True


print(is_palindrome("otto"));
print(is_palindrome("temp"));