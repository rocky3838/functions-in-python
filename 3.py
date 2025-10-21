def ispalindrome(string):
    left  = 0
    right = len(string) - 1

    while left <= right:
        if not string[left] == string[right]:
            return False
        left  += 1
        right -= 1
    return True

print(ispalindrome("0000maa1m1aam0000")) 


