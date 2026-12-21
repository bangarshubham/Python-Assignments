# Write a program which accept one character and checks whether it is vowel or consonant.
# Input : a
# Output : Vowel

def ChkVowel(ch):
    if(ch == 'a' or ch == 'e' or ch == 'i' or ch == 'o' or ch == 'u'):
        return True
    else:
        return False


def main():
    ch = input("Enter a character : ")

    ch = ch.lower()  # To handle the capital case 

    Ans = ChkVowel(ch)

    if(Ans == True):
        print("Vowel")
    else:
        print("Consonant")

if __name__ == "__main__":
    main()