from random_number import luo_satunnainen_luku
#luo_satunnainen_luku() funktiota

#number of tries that user can guess the number 
guess_chances = 5

guess_number_counter = 0


print ("Arvotaan luku väliltä 1-20...")
created_number = luo_satunnainen_luku()
print("Guess the radom number that was created between numbers 1-20", )
random_number_to_guess = input()

print(f" {guess_chances} chances to guess the number")
print(f"This is the create number look : {created_number}")

while guess_number_counter < guess_chances:
    random_number_to_guess = int(random_number_to_guess)
    if random_number_to_guess == created_number:
        print("Congratulations! You guessed the number!")
        break
    elif created_number > random_number_to_guess:
        print("The created number is higher than your guess.")
    else:
        print("The created number is lower than your guess.")
    
    print("Wrong guess, try again!")
    guess_number_counter += 1
    if guess_chances - guess_number_counter == 0:
        print("No more chances left!")            
        break
    print(f"You have {guess_chances - guess_number_counter} chances left")
    random_number_to_guess = input()
        
if guess_number_counter == guess_chances:
    print(f"Game over! The number was {created_number}")    
    