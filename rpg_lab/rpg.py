from pyfiglet import Figlet
from game import Game

def splash_screen():
    # Render the game title using the graffiti font.
    title_font = Figlet(font="graffiti")
    print(title_font.renderText("Doc's Quest"))
    print("A MADE YOU 100K GAME")
    print("Created by Jamaal Dockery")
    print("=" * 50)

# Start the game
def main():
    splash_screen()

    # Create a new game instance
    game = Game()

    # Run the main game loop
    game.run()

# Execute the program
if __name__ == "__main__":
    main()