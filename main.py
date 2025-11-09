import tkinter as tk
from game import Game

def main():
    """Main entry point for the AI Tic Tac Toe application"""
    root = tk.Tk()
    game = Game(root)
    root.mainloop()

if __name__ == "__main__":
    main()