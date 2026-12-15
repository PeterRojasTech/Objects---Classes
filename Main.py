from Character import Character

nova = Character("Nova", "warrior", 20)
ember = Character("Ember", "mage", 25)
ash = Character("Ash", "archer", 15)

characters = [nova, ember, ash]

#-----------------------------------------------------------------------------------------

def show_character_list():
    print()
    for i, character in enumerate(characters):
        print(f"{i + 1}. {character.name}")
    print()

def get_character_index(message):
    choice = input(message)
    if choice == "1" or choice == "2" or choice == "3":
        return int(choice) - 1
    else:
        return -1

playing = True

while playing == True:
    print()
    print("ADVENTURE ARENA")
    print()
    print("1. View all characters")
    print("2. Attack another character")
    print("3. Use a potion")
    print("4. Train a character")
    print("5. Rest a character")
    print("6. Edit a character's profile")
    print("7. Exit")
    option = input("Choose an option: ")

    if option == "1":
        for character in characters:
            character.show_info()

    elif option == "2":
        show_character_list()
        attacker_index = get_character_index("Choose an attacker: ")
        if attacker_index == -1:
            print("Error: invalid character number.")
        else:
            target_index = get_character_index("Choose a target: ")
            print()
            if target_index == -1:
                print("Error: invalid character number.")
            elif attacker_index == target_index:
                print("Error: a character cannot attack itself.")
            else:
                characters[attacker_index].attack(characters[target_index])

    elif option == "3":
        show_character_list()
        index = get_character_index("Choose a character: ")
        if index == -1:
            print("Error: invalid character number.")
        else:
            characters[index].use_potion()

    elif option == "4":
        show_character_list()
        index = get_character_index("Choose a character: ")
        if index == -1:
            print("Error: invalid character number.")
        else:
            characters[index].train()

    elif option == "5":
        show_character_list()
        index = get_character_index("Choose a character: ")
        if index == -1:
            print("Error: invalid character number.")
        else:
            characters[index].rest()

    elif option == "6":
        show_character_list()
        index = get_character_index("Choose a character: ")
        if index == -1:
            print("Error: invalid character number.")
        else:
            selected = characters[index]
            print()
            print("EDIT CHARACTER PROFILE")
            print()
            print("1. Change name")
            print("2. Change role")
            print("3. Change attack power")
            print("4. Return to main menu")
            edit_option = input("Choose an option: ")

            if edit_option == "1":
                new_name = input("Enter a new name: ")
                selected.change_name(new_name)
            elif edit_option == "2":
                new_role = input("Enter a new role (warrior, mage, or archer): ")
                selected.change_role(new_role)
            elif edit_option == "3":
                power_input = input("Enter a new attack power (1-50): ")
                # Check the input is a whole number from 1 to 50 before using int()
                is_whole_number = False
                for i in range(1, 51):
                    if power_input == str(i):
                        is_whole_number = True
                if is_whole_number == True:
                    selected.change_attack_power(int(power_input))
                else:
                    print("Error: attack power must be a whole number from 1 to 50. Attack power was not changed.")
            elif edit_option == "4":
                print("Returning to main menu.")
            else:
                print("Error: invalid option.")

    elif option == "7":
        print("Thanks for playing Adventure Arena! Goodbye!")
        playing = False

    else:
        print("Error: invalid option. Please choose 1-7.") 


