import random
import string
from collections import Counter

def guess_game():
    number = random.randint(1, 100)
    attempts = 0
    max_attempts = 5
    score = 100
    best_score = 0

    print("Welcome to the Number Guessing Game!")
    print(f"Guess a number between 1 and 100. You have {max_attempts} attempts.")

    while attempts < max_attempts:
        try:
            guess = int(input("Enter your guess: "))
        except ValueError:
            print("Please enter a valid number!")
            continue

        attempts += 1
        remaining_attempts = max_attempts - attempts

        if guess < number:
            print("Too low!")
        elif guess > number:
            print("Too high!")
        else:
            print(f"Correct! The number was {number}.")
            print(f"You guessed it in {attempts} attempts. Your final score is: {score}")
            return

        print(f"Remaining attempts: {remaining_attempts}")
        score -= 10

    print(f"You ran out of attempts. The number was {number}.")
    print(f"Your final score is: {score}")
    best_score = max(best_score, score)

def word_counter():
    try:
        with open("sample.txt","r",encoding="utf-8") as file:
            text = file.read()
    except FileNotFoundError:
        print("File sample.txt not found! put it in same folder")
        return
    
    text = text.lower() #conversion to lower case
    text = text.translate(str.maketrans("", "", string.punctuation)) #remove punctuations
    words = text.split() #splits the text into words
    word_counts = Counter(words)

    # Show top 10 words
    print("\nTop 10 Most Common Words")
    print(f"{'Word':<20}{'Count':>8}")
    print("-" * 28)

    for word, count in word_counts.most_common(10):
        print(f"{word:<20}{count:>8}")

    # Show totals
    print(f"\nTotal words: {len(words)}")
    print(f"Unique words: {len(word_counts)}")


def main():
    print("\nSelect 1]Number Guessing game 2]Word Counter 3]Quit")
    choice = input("Enter your choice: ").strip()

    if(choice in ['1','2','3']):
        if choice=='1':
            guess_game()
        elif choice=='2':
            word_counter()
        else:
            return
    
if __name__ == "__main__":
        main()
        