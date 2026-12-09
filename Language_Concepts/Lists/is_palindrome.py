# Add palindrome checker using two pointers
def is_palindrome(s:str):
    s = s.lower()
    start = 0
    end = len(s)-1
    while start <= end:
        if s[start] != s[end]:
            return False
        start += 1
        end -=1

    return True

inp = input("Enter any string : ")
print(is_palindrome(inp))