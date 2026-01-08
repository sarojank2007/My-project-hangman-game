# ...existing code...
import random

def play_hangman():
    words = ['python', 'planet', 'guitar', 'banana', 'coffee']
    word = random.choice(words)
    revealed = ['_' for _ in word]
    guessed = set()
    max_incorrect = 6
    incorrect = 0

    print("Welcome to Hangman! Guess the word one letter at a time.")
    while incorrect < max_incorrect and '_' in revealed:
        print("\nWord: " + ' '.join(revealed))
        print("Guessed: " + (', '.join(sorted(guessed)) if guessed else "(none)"))
        print(f"Incorrect guesses left: {max_incorrect - incorrect}")
        guess = input("Guess a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue
        if guess in guessed:
            print("You already guessed that letter.")
            continue

        guessed.add(guess)
        if guess in word:
            for i, ch in enumerate(word):
                if ch == guess:
                    revealed[i] = guess
            print("Good guess!")
        else:
            incorrect += 1
            print("Wrong guess.")

    if '_' not in revealed:
        print("\nYou won! The word was:", word)
    else:
        print("\nYou lost. The word was:", word)

if __name__ == "__main__":
    play_hangman()