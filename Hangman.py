import os
import random
import hangman_art
import hangman_words

print(hangman_art.logo)

word_list = [hangman_words.word_list]

chosen_word = random.choice(hangman_words.word_list)

word_length = len(chosen_word)

end_of_game = False

lives = 6

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')
display = []

for _ in range(word_length):
    display += "_"

while not end_of_game:
    guess = input("Guess a letter: ").lower()
    clear()
    if guess in display:
        print(f"You guessed, {guess} already")

    
    for position in range(word_length):
        letter = chosen_word[position]
        
        if letter == guess:
            display[position] = letter

    
    if guess not in chosen_word:
        print(f"You chose {guess}, that's not in the word. You lose a life.")
        lives -= 1
        if lives == 0:
            end_of_game = True
            print(f"The word was {chosen_word}, You lose")

    
    print(f"{' '.join(display)}")

   
    if "_" not in display:
        end_of_game = True
        print("You win.")

    
    print(hangman_art.stages[lives])