import random

class LudoGame:
    def __init__(self):
        # Simplified board: 0 to 51 are common tracks
        self.player_positions = {"Player 1": [0], "Player 2": [0]}
        self.finish_line = 52
        self.current_turn = "Player 1"

    def roll_dice(self):
        return random.randint(1, 6)

    def move_player(self, player, roll):
        # Current position of the first token
        current_pos = self.player_positions[player][0]
        new_pos = current_pos + roll

        if new_pos > self.finish_line:
            print(f" {player} needs a {self.finish_line - current_pos} to win. Stay put!")
        else:
            self.player_positions[player][0] = new_pos
            print(f" {player} moved to square {new_pos}")

        if new_pos == self.finish_line:
            return True
        return False

    def play(self):
        print("--- Welcome to CLI Ludo ---")
        game_over = False
        
        while not game_over:
            input(f"\n{self.current_turn}'s turn. Press Enter to roll...")
            roll = self.roll_dice()
            print(f" 🎲 You rolled a {roll}!")

            if self.move_player(self.current_turn, roll):
                print(f" 🎉 {self.current_turn} WINS!")
                game_over = True
            else:
                # Switch turns
                self.current_turn = "Player 2" if self.current_turn == "Player 1" else "Player 1"

if __name__ == "__main__":
    game = LudoGame()
    game.play()