import pickle
from pathlib import Path

from encounter import Encounter
from player_character import PlayerCharacter

# Keep the save file in rpg_lab, even if the game runs from another folder.
SAVE_FILE = Path(__file__).with_name("save_game.pkl")

class Game:
    # Manage the player, encounters, and main menu.

    def __init__(self):
        self.player_character = PlayerCharacter()
        self.encounters = []

    def display_menu(self):
        print("\n--- RPG Main Menu ---")
        print("1. Random Encounter")
        print("2. Player Stats")
        print("3. Save Game")
        print("4. Load Game")
        print("5. Quit")

    def display_player_stats(self):
        player = self.player_character

        print("\n--- Player Stats ---")
        print("Name:", player.name)
        print("Level:", player.level)
        print("Strength:", player.state["strength"])
        print("Dexterity:", player.state["dexterity"])
        print("Hit Points:", player.hit_points)
        print("Armor Class:", player.armor_class)
        print("Equipped Item:", player.equipped_item)

    def random_encounter(self):
        # The supplied Encounter supports levels 1 through 3.
        difficulty = min(self.player_character.level, 3)
        encounter = Encounter(difficulty)
        self.encounters.append(encounter)
        encounter.start(self.player_character)

    def action(self):
        # Handle one menu choice and return whether the game should continue.   
        selection = input("Select an option: ").strip()

        match selection:
            case "1":
                self.random_encounter()
            case "2":
                self.display_player_stats()
            case "3":
                self.save()
            case "4":
                self.load()
            case "5":
                return False
            case _:
                print("Invalid selection.")

        return True

    def save(self):
        # Pickle preserves the player and the weapon objects in their inventory.
        try:
            with SAVE_FILE.open("wb") as file:
                pickle.dump(self.player_character, file)
        except (OSError, pickle.PicklingError):
            print("Could not save the game.")
            return

        print("Game saved successfully!")

    def load(self):
        # Only load a save file created by your own game.
        try:
            with SAVE_FILE.open("rb") as file:
                player = pickle.load(file)
        except FileNotFoundError:
            print("No saved game found.")
            return
        except (OSError, pickle.UnpicklingError, EOFError, ImportError, AttributeError):
            print("Could not read the saved game.")
            return

        if not isinstance(player, PlayerCharacter):
            print("Invalid save file.")
            return

        self.player_character = player
        print("Game loaded successfully!")

    def run(self):
        while True:
            self.display_menu()
            if not self.action():
                break

        print("Thanks for playing!")