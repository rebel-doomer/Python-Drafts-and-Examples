print("Escape Room -- 2026")

def main():
    print("There's a sore bump on your head as you awaken.")
    print("It is freezing cold out. There is a seemingly abandoned house in front of you in this forest. Anything is better than freezing to death in the cold night outdoors...\n")

    # 1. Track player progress
    inventory = []
    escaped = False

    # 2. Keep the game going until they escape
    while not escaped:
        print("\nYou are standing on the porch. You see a [door], a rusty [mailbox], and a [mat].")
        choice = input("What do you inspect? ").lower().strip()

        # 3. React to what the player typed
        if choice == "mat":
            if "brass key" not in inventory:
                print("You lift the frozen welcome mat. A small brass key is hidden underneath! You pocket it.")
                inventory.append("brass key")
            else:
                print("Just dirt and frost under here now.")

        elif choice == "mailbox":
            print("You pry open the creaky mailbox. Inside is a torn note that reads: 'DON'T TRUST THE BASEMENT.'")

        elif choice == "door":
            if "brass key" in inventory:
                print("You slide the brass key into the deadbolt. *Click.* You push the door open and step inside out of the freezing wind!")
                escaped = True  # Ends the loop!
            else:
                print("It's locked tight. You need a key.")

        elif choice == "inventory":
            print("Your pockets:", inventory)

        else:
            print("You stand around shivering. Try typing 'door', 'mailbox', or 'mat'.")

    print("\n--- PART 1 COMPLETE: You made it inside the house! ---")

main()
