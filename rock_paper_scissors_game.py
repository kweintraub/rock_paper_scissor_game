"""
Create a Rock Paper Scissors game where the player inputs their choice
and plays  against a computer that randomly selects its move, 
with the game showing who won each round.
Add a score counter that tracks player and computer wins, 
and allow the game to continue until the player types “quit”.
"""
import random
import sys
import argparse
from typing import Optional, Sequence

# Try to import Tkinter; only catch ImportError so other exceptions surface
try:
    import tkinter as tk
except ImportError as e:
    tk = None
    # print to stderr so users know why GUI won't start
    print("Tkinter not available, GUI disabled:", e, file=sys.stderr)

# Module version for --version
__version__ = "0.1.0"

def get_computer_choice():
    return random.choice(['rock', 'paper', 'scissors'])

def determine_winner(player, computer):
    if player == computer:
        return 'tie'
    elif (player == 'rock' and computer == 'scissors') or \
        (player == 'paper' and computer == 'rock') or \
        (player == 'scissors' and computer == 'paper'):
        return 'player'
    else:
        return 'computer'
def main():
    player_score = 0
    computer_score = 0

    while True:
        # Defensive: ensure input returns a string before calling .lower()
        player_choice = (input("Enter rock, paper, scissors or quit to exit: ") or '').lower()
        if player_choice == 'quit':
            print("Thanks for playing!")
            break
        if player_choice in ['r', 'p', 's']:
            # Map short input to full word
            mapping = {'r': 'rock', 'p': 'paper', 's': 'scissors'}
            player_choice = mapping[player_choice]
        elif player_choice not in ['rock', 'paper', 'scissors']:
            print("Invalid choice. Please try again.")
            continue

        computer_choice = get_computer_choice()
        print(f"Computer chose: {computer_choice}")

        winner = determine_winner(player_choice, computer_choice)
        if winner == 'player':
            player_score += 1
            print("You win this round!")
        elif winner == 'computer':
            computer_score += 1
            print("Computer wins this round!")
        else:
            print("It's a tie!")

        print(f"Score - You: {player_score}, Computer: {computer_score}")
        print("-" * 20)
def run_gui():
    """Create and run the GUI. This is separate to allow safe try/except handling."""
    app = RockPaperScissorsGUI()
    app.run()


def parse_args(argv: Optional[Sequence[str]] = None) -> argparse.Namespace:
    """Parse command-line arguments.

    Parameters
    ----------
    argv:
        Optional sequence of arguments (e.g. for testing). If ``None``, uses
        the arguments from the environment (``sys.argv[1:]``).

    Returns
    -------
    argparse.Namespace
        Parsed arguments with attributes: ``cli`` (bool), ``verbose`` (int).
    """
    p = argparse.ArgumentParser(description='Rock Paper Scissors - CLI or GUI')
    # short alias -c for --cli makes interactive testing slightly faster
    p.add_argument('-c', '--cli', action='store_true', help='Force CLI mode (do not start GUI even if available)')
    # allow verbosity count (-v, -vv ...)
    p.add_argument('-v', '--verbose', action='count', default=0,
                help='Increase verbosity (use multiple times for more)')
    # version
    p.add_argument('--version', action='version', version=f'%(prog)s {__version__}')
    return p.parse_args(args=list(argv) if argv is not None else None)

class RockPaperScissorsGUI:
    """Simple Tkinter GUI wrapper around the existing game logic."""
    def __init__(self):
        if tk is None:
            raise RuntimeError("Tkinter is not available in this environment.")
        self.root = tk.Tk()
        self.root.title("Rock Paper Scissors")

        self.player_score = 0
        self.computer_score = 0

        # Frame for buttons
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(padx=10, pady=10)

        self.result_var = tk.StringVar(value="Make your choice!")
        self.score_var = tk.StringVar(value=self._score_text())

        tk.Button(btn_frame, text="Rock", width=10, command=lambda: self.play('rock')).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Paper", width=10, command=lambda: self.play('paper')).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="Scissors", width=10, command=lambda: self.play('scissors')).grid(row=0, column=2, padx=5)

        # Result and score
        tk.Label(self.root, textvariable=self.result_var, font=(None, 12)).pack(pady=(5,0))
        tk.Label(self.root, textvariable=self.score_var, font=(None, 10)).pack(pady=(2,10))

        # Control buttons
        ctrl_frame = tk.Frame(self.root)
        ctrl_frame.pack(padx=10, pady=(0,10))
        tk.Button(ctrl_frame, text="Restart", command=self.restart).grid(row=0, column=0, padx=5)
        tk.Button(ctrl_frame, text="Quit", command=self.root.quit).grid(row=0, column=1, padx=5)

    def _score_text(self):
        return f"Score - You: {self.player_score}, Computer: {self.computer_score}"

    def play(self, player_choice):
        computer_choice = get_computer_choice()
        winner = determine_winner(player_choice, computer_choice)
        if winner == 'player':
            self.player_score += 1
            text = f"You chose {player_choice}. Computer chose {computer_choice}. You win this round!"
        elif winner == 'computer':
            self.computer_score += 1
            text = f"You chose {player_choice}. Computer chose {computer_choice}. Computer wins this round!"
        else:
            text = f"You chose {player_choice}. Computer chose {computer_choice}. It's a tie!"

        self.result_var.set(text)
        self.score_var.set(self._score_text())

    def restart(self):
        self.player_score = 0
        self.computer_score = 0
        self.result_var.set("Make your choice!")
        self.score_var.set(self._score_text())

    def run(self):
        # Center the window a bit
        try:
            self.root.geometry('400x160')
        except Exception:
            pass
        self.root.mainloop()

if __name__ == "__main__":
    args = parse_args()
    # Prefer GUI if available and not explicitly forced to CLI
    if tk is not None and not getattr(args, 'cli', False):
        try:
            run_gui()
        except Exception as e:
            # If GUI fails to start for any reason, fall back to CLI
            print(f"GUI failed to start: {e}. Falling back to CLI.", file=sys.stderr)
            main()
    else:
        main()
