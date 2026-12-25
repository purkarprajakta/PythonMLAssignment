#Program which accept one character and check if it is vowel or consonant

def ChkVowelConsonant(ch):

  if (ch in "aeiou" or ch in "AEIOU"):
     return True
  else: 
     return False



def main():
    Char = input("Enter the character :")
    Result = ChkVowelConsonant(Char)
    if Result == True:
       print("Vowel")
    else:
       print("Consonant")
   

if __name__ == "__main__":
    main()
