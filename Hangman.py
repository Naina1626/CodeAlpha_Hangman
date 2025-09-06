import random

def hangman():
    words = ["python", "program", "hangman", "code", "alpha"]
    word = random.choice(words)

    guessed_letters = []  
    attempts = 6          
    word_completion = ["_"] * len(word)  

    print(" Welcome to Hangman!")
    print("Guess the word:", " ".join(word_completion))

    while attempts > 0 and "_" in word_completion:
        guess = input("\nEnter a letter: ").lower()
        if guess in guessed_letters:
            print("⚠️ You already guessed that letter.")
            continue

        guessed_letters.append(guess)
        if guess in word:
            for i, letter in enumerate(word):
                if letter == guess:
                    word_completion[i] = guess
            print("✅ Correct guess!")
        else:
            attempts -= 1
            print("❌ Wrong guess! Attempts left:", attempts)
        print("Word:", " ".join(word_completion))
        print("Guessed letters:", " ".join(guessed_letters))
    if "_" not in word_completion:
        print("\n🎉 Congratulations! You guessed the word:", word)
    else:
        print("\n💀 Game Over! The word was:", word)
if __name__ == "__main__":
    hangman()
