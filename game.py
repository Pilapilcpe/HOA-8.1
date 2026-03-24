import random
from character import character
from boss import boss
from swordsman import swordsman
from archer import archer
from magician import magician
from novice import novice


class Game:
    def __init__(self):
        self.player1_wins = 0
        self.player2_wins = 0
        self.player1 = None
        self.player2 = None
        self.novice_wins = 0 
    
    def display_main_menu(self):
        print("\n" + "="*50)
        print("MAIN MENU")
        print("="*50)
        print("1. Single Player")
        print("2. Player vs Player")
        print("3. View Win Stats")
        print("4. Exit")
        print("="*50)
    
    def cnovice(self, name):
        return Novice(name)
    
    def cswordsman(self, name):
        return Swordsman(name)
    
    def carcher(self, name):
        return Archer(name)
    
    def cmagician(self, name):
        return Magician(name)
    
    def get_role_selection(self, available_roles):
        print("\nAvailable roles:")
        for i, role in enumerate(available_roles, 1):
            print(f"{i}. {role}")
        
        while True:
            try:
                choice = int(input("Select your role (number): ")) - 1
                if 0 <= choice < len(available_roles):
                    return available_roles[choice]
                else:
                    print("Invalid choice! Please try again.")
            except ValueError:
                print("Please enter a valid number!")
    
    def singlep_setup(self):
        print("SINGLE PLAYER MODE")
        
        if self.novice_wins >= 2:
            print("You have enough wins! Choose your advanced role!")
            available_roles = ["swordsman", "archer", "magician"]
            role_name = self.get_role_selection(available_roles)
        else:
            print("Starting as novice...")
            role_name = "novice"
            print(f"novice wins needed for upgrade: {2 - self.novice_wins}/2")
        
        player_name = input("Enter your name: ")
        if role_name == "novice":
            self.player1 = self.create_novice(player_name)
        elif role_name == "swordsman":
            self.player1 = self.create_swordsman(player_name)
        elif role_name == "archer":
            self.player1 = self.create_archer(player_name)
        else:  # magician
            self.player1 = self.create_magician(player_name)
        