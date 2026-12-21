# Write a program which accept one number and check whether it is palindrome or not .
# Input : 121
# Output : Palindrome

def ChkPalindrome(Value):
    temp = Value

    rev = 0
    
    while(temp > 0):
        digit = temp % 10
        rev = rev * 10 + digit
        temp = temp // 10

    if(Value == rev):
        return True
    else:
        return False

def main():
    No = int(input("Enter a number : "))

    Ans = ChkPalindrome(No)

    if(Ans == True):
        print("Palindrome")
    else:
        print("Not Palindrome")

if __name__  == "__main__":
    main()