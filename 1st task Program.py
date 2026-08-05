import random

def hangman_game():
    
    words_list = ["python", "code", "alpha", "game", "learn"]
    
    
    word_to_guess = random.choice(words_list)
    guessed_letters = []
    
    incorrect_guesses = 0
    max_incorrect = 6
    
    print("Welcome to Hangman Game by CodeAlpha!")
    print("-" * 40)
    
    while incorrect_guesses < max_incorrect:
        
        display_word = ""
        for letter in word_to_guess:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "
                
        print(f"\nWord: {display_word.strip()}")
        print(f"Incorrect guesses left: {max_incorrect - incorrect_guesses}")
       
        if "_" not in display_word:
            print("\nCongratulations! You won the game! 🎉")
            break
            
        # input for user
        guess = input("Guess a letter: ").lower()
        
        # Validation
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single valid alphabet letter.")
            continue
            
        if guess in guessed_letters:
            print("You already guessed that letter. Try a different one.")
            continue
            
        guessed_letters.append(guess)
        
        
        if guess in word_to_guess:
            print(f"Good job! '{guess}' is in the word.")
        else:
            incorrect_guesses += 1
            print(f"Wrong guess! '{guess}' is not in the word.")
            
    else:
        
        print(f"\nGame Over! You lost. The correct word was '{word_to_guess}'. 😢")

if __name__ == "__main__":
    hangman_game()
