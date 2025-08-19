import random

# spins the slot machine 
def spin_slots(tokens):
    # spin 3 random numbers 
    slot1 = random.randint(0,9)
    slot2 = random.randint(0,9)
    slot3 = random.randint(0,9)
    
    # print the slot machine
    print(" ")
    print("(*)_ _*_ _(*)")
    print(" ,_, ,_, ,_,")
    print(" |" + str(slot1) + "| |" + str(slot2) + "| |" + str(slot3) + "|" + "  " + "*")
    print(" '-' '-' '-' / " )
    print(" /-_-_-_-_-\[] ")

    # check for Jackpot or match 
    if (slot1 == slot2 ==slot3):
        print("[ JACKPOT! ]")
        tokens += 10
    else:
        if (slot1 == slot2) or (slot1 == slot3) or (slot2 == slot3): 
            print("[ Nice Match! ]")
            tokens += 3
        
    # subtract one token
    tokens -= 1
    print("You now have", tokens, "tokens left")
    print(" ")

    return tokens

# run the program
def main():
    # get starting tokens and check value
    int_is_valid = False
    while not int_is_valid:
        try:
            tokens = input("how many tokens are you starting with?")
            tokens = int(tokens)
            int_is_valid = tokens > 0 
        except ValueError:
            print("Please input an integer greater than 0")
        
    # spin slots until user quits 
    user_input = input("Press carriage return to spin the slots, or type any other character to quit.")
    while user_input == "":
        if tokens < 1:
            print("Sorry, you are out of tokens")
            quit()
        tokens = spin_slots(tokens)
        user_input = input("Press carriage return to spin the slots, or type any other character to quit.")
    quit()

# starts the program
main() 
