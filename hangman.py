import random
words=['coding','python','intern','alpha','project']
word=random.choice(words)
guessed=["_"] * len(word)
attempts=6
use_letter = []

print("Welcome back to Hangman Game !")

while attempts>0 and "_" in guessed:
    print('\nword:'," ".join(guessed))
    print("used letter:",use_letter)

    guess=input("Guess a letter :").lower()

    if not guess or len(guess) !=1:
        print("please enterr only one letter")
        continue

    if guess in use_letter:
        print("this leter is already guessed")
        continue

    use_letter.append(guess)
    
    if guess in word :
        for i in range(len(word)):
            if word[i]==guess:
                guessed[i]=guess
        print("Correct guess")

    else:
        attempts -=1
        print("nhi yar wrong guess! Attempts left:",attempts)

if "_" not in guessed:
    print("Your won! word is:",word)
else:
    print("you lost! word was :",word)