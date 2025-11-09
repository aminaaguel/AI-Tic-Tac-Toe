import tkinter as tk
from tkinter import messagebox

class Board:
    """Handles the Tic Tac Toe board state and GUI representation"""
    
    def __init__(self, parent, game_controller):
        self.parent = parent
        self.game_controller = game_controller
        self.size = 3  # 3x3 grid
        self.cells = {}  # Stores button widgets
        self.state = [['' for _ in range(self.size)] for _ in range(self.size)]
        self.setup_ui()
    
    def setup_ui(self):
        """Initialize the board GUI"""
        # Main frame for the board
        self.frame = tk.Frame(self.parent, bg='#BBDEFB', padx=20, pady=20)
        self.frame.pack(expand=True, fill='both')
        
        # Grid frame for buttons
        self.grid_frame = tk.Frame(self.frame, bg='#1E88E5')
        self.grid_frame.pack(expand=True)
        
        # Create 3x3 grid of buttons
        for row in range(self.size):
            for col in range(self.size):
                cell = tk.Button(
                    self.grid_frame,
                    text='',
                    font=('Arial', 24, 'bold'),
                    width=4,
                    height=2,
                    bg='#FFFFFF',
                    fg='#1E88E5',
                    relief='raised',
                    bd=3,
                    command=lambda r=row, c=col: self.game_controller.cell_clicked(r, c)
                )
                cell.grid(row=row, column=col, padx=2, pady=2, sticky='nsew')
                self.cells[(row, col)] = cell
                
                # Configure grid weights for responsiveness
                self.grid_frame.grid_rowconfigure(row, weight=1)
                self.grid_frame.grid_columnconfigure(col, weight=1)
    
    def reset(self):
        """Reset the board to empty state"""
        self.state = [['' for _ in range(self.size)] for _ in range(self.size)]
        for (row, col), cell in self.cells.items():
            cell.config(text='', bg='#FFFFFF', state='normal')
    
    def update_cell(self, row, col, symbol):
        """Update a specific cell with player/AI symbol"""
        self.state[row][col] = symbol
        color = '#FF6B6B' if symbol == 'X' else '#4ECDC4'  # Red for player, Teal for AI
        self.cells[(row, col)].config(text=symbol, fg=color, state='disabled')
    
    def disable_all(self):
        """Disable all cells (after game ends)"""
        for cell in self.cells.values():
            cell.config(state='disabled')
    
    def get_empty_positions(self):
        """Get list of all empty positions on the board"""
        empty = []
        for row in range(self.size):
            for col in range(self.size):
                if self.state[row][col] == '':
                    empty.append((row, col))
        return empty
    
    def is_full(self):
        """Check if board is completely filled"""
        return all(self.state[row][col] != '' for row in range(self.size) for col in range(self.size))
    
    def check_winner(self, symbol):
        """Check if the given symbol has won the game"""
        # Check rows
        for row in range(self.size):
            if all(self.state[row][col] == symbol for col in range(self.size)):
                return True
        
        # Check columns
        for col in range(self.size):
            if all(self.state[row][col] == symbol for row in range(self.size)):
                return True
        
        # Check diagonals
        if all(self.state[i][i] == symbol for i in range(self.size)):
            return True
        if all(self.state[i][self.size-1-i] == symbol for i in range(self.size)):
            return True
        
        return False