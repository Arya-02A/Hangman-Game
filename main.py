import random
import hangman_words
import stages 

lives = 6

word = random.choice(hangman_words.word_list)

print(stages.logo)

placeholder = ""
word_length = len(word)
for _ in range(word_length):
    placeholder += "_ "
print(f"\nThe word to Guess : {placeholder}")

game_over = False
correct_letters = []

while not game_over:
    guess = input("\nGuess The Letter : ").lower()

    display = ""

    for letter in word:
        if letter == guess:
            display += letter
            correct_letters.append(guess)
        elif letter in correct_letters:
            display += letter
        else:
            display += " _ "

    print(f"Word : {display}")

    if guess not in word:
        lives -= 1
        print(stages.stages[lives])
        if lives == 0:
            game_over = True
            print(f"\n********************** It Was '{word}' YOU LOSE. **************************")
    else:
        print(stages.stages[lives])

    print(f"\n******************* {lives} out of 6 lives remaining. ********************")

    if "_ " not in display:
        game_over = True
        print("\n================================================================= YOU WIN!! =================================================================\n")

