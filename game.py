import tkinter as tk
from tkinter import messagebox
from board import Board
from ai import AI

class Game:
    """Main game controller that manages game flow and UI"""
    
    def __init__(self, root):
        self.root = root
        self.setup_window()
        self.ai = AI()
        self.board = None
        self.game_active = False
        self.setup_ui()
        self.start_new_game()
    
    def setup_window(self):
        """Configure the main window"""
        self.root.title("AI Tic Tac Toe")
        self.root.configure(bg='#BBDEFB')
        
        # Make window responsive and centered
        self.root.geometry("500x600")
        self.root.minsize(400, 500)
        
        # Center window on screen
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
    
    def setup_ui(self):
        """Initialize the game UI components"""
        # Header frame
        header_frame = tk.Frame(self.root, bg='#1E88E5', padx=20, pady=10)
        header_frame.pack(fill='x')
        
        # Title
        title_label = tk.Label(
            header_frame,
            text="AI Tic Tac Toe",
            font=('Arial', 24, 'bold'),
            fg='white',
            bg='#1E88E5'
        )
        title_label.pack(pady=5)
        
        # Status label
        self.status_label = tk.Label(
            header_frame,
            text="Your turn (X)",
            font=('Arial', 14),
            fg='white',
            bg='#1E88E5'
        )
        self.status_label.pack(pady=5)
        
        # Board will be created in start_new_game
        
        # Control frame
        control_frame = tk.Frame(self.root, bg='#BBDEFB', padx=20, pady=20)
        control_frame.pack(fill='x')
        
        # Restart button
        self.restart_btn = tk.Button(
            control_frame,
            text="New Game",
            font=('Arial', 12, 'bold'),
            bg='#FF6B6B',
            fg='white',
            relief='raised',
            bd=2,
            padx=20,
            pady=10,
            command=self.start_new_game
        )
        self.restart_btn.pack(pady=10)
    
    def start_new_game(self):
        """Start a new game"""
        if self.board:
            self.board.frame.destroy()
        
        self.board = Board(self.root, self)
        self.game_active = True
        self.update_status("Your turn (X)")
    
    def cell_clicked(self, row, col):
        """Handle cell click from human player"""
        if not self.game_active or self.board.state[row][col] != '':
            return
        
        # Human makes move
        self.board.update_cell(row, col, 'X')
        
        # Check if human won
        if self.board.check_winner('X'):
            self.game_over("You win! 🎉")
            return
        
        # Check for draw
        if self.board.is_full():
            self.game_over("It's a draw! 🤝")
            return
        
        # AI's turn
        self.update_status("AI thinking...")
        self.root.update()  # Update UI immediately
        
        # Schedule AI move after a short delay for better UX
        self.root.after(500, self.ai_move)
    
    def ai_move(self):
        """Handle AI's move"""
        if not self.game_active:
            return
        
        ai_move = self.ai.get_move(self.board)
        if ai_move:
            row, col = ai_move
            self.board.update_cell(row, col, 'O')
            
            # Check if AI won
            if self.board.check_winner('O'):
                self.game_over("AI wins! 🤖")
                return
            
            # Check for draw
            if self.board.is_full():
                self.game_over("It's a draw! 🤝")
                return
            
            self.update_status("Your turn (X)")
    
    def game_over(self, message):
        """Handle game over state"""
        self.game_active = False
        self.update_status(message)
        self.board.disable_all()
        
        # Show message box
        messagebox.showinfo("Game Over", message)
    
    def update_status(self, message):
        """Update the status label"""
        self.status_label.config(text=message)