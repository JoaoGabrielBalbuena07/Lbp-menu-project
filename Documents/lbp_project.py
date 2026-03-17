#Primeiro projeto python

player = {
    "username": "",
    "levels_created": 0,
    "followers": 0,
    "level_names": []
}

#Função para mostrar o menu
def menu_screen(): 
    print("Pick an option:\n1 - Log in\n2 - Show user stats\n3 - Add levels to account\n4 - Exit")

#Lógica principal
print("Welcome to a LBP inspired, simple python Log in menu!")
menu_screen()
option = 0
while option !=4:
    option = int(input())
    if option == 1:
        player["username"] = input("Type in your username:")
        player["followers"] = int(input("Amount of followers:"))
        menu_screen()
    elif option == 2:
        player["levels_created"] = len(player["level_names"])
        print(player)
        menu_screen()
    elif option == 3:
        player["level_names"].append(input("Type the level name:"))
        menu_screen()
    elif option == 4:
        print("Quiting game...")
    else:
        print("Invalid operation!")
        menu_screen()
