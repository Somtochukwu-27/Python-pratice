import random

print("Choose a number from 1 to 100. You have seven tries.")
num = random.randint(1, 100)

for attempt in range(7):
    chosen = int(input("Choose a number: "))

    if chosen > num:
        print(chosen, "is greater than the number")
    elif chosen < num:
        print(chosen, "is less than the number")
    else:
        print("You got the number correct. ", chosen, " is the correct answer!")
        break  # Stops the loop immediately because they won
else:
    # This 'else' runs ONLY if the loop finishes all 7 tries without hitting 'break'
    print("Out of tries! The correct number was", num)
