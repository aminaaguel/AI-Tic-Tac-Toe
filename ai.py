import random

class AI:
    """AI player using Minimax algorithm with Alpha-Beta pruning"""
    
    def __init__(self, symbol='O'):
        self.symbol = symbol  # AI plays as 'O'
        self.human_symbol = 'X' if symbol == 'O' else 'O'
    
    def get_move(self, board):
        """Get the best move for AI using Minimax"""
        print("AI thinking...")
        
        # If board is empty, make a random corner move for variety
        if self.is_board_empty(board):
            return random.choice([(0, 0), (0, 2), (2, 0), (2, 2)])
        
        # Use Minimax to find best move
        best_score = float('-inf')
        best_move = None
        
        for move in board.get_empty_positions():
            row, col = move
            # Make the move
            board.state[row][col] = self.symbol
            
            # Calculate score for this move
            score = self.minimax(board, 0, False, float('-inf'), float('inf'))
            
            # Undo the move
            board.state[row][col] = ''
            
            # Update best move
            if score > best_score:
                best_score = score
                best_move = move
        
        print(f"AI chooses: {best_move}")
        return best_move
    
    def is_board_empty(self, board):
        """Check if board is completely empty"""
        return all(board.state[row][col] == '' for row in range(3) for col in range(3))
    
    def minimax(self, board, depth, is_maximizing, alpha, beta):
        """
        Minimax algorithm with Alpha-Beta pruning
        
        Parameters:
        - board: current board state
        - depth: current depth in game tree
        - is_maximizing: True if maximizing (AI's turn), False if minimizing (human's turn)
        - alpha: best value maximizer can guarantee
        - beta: best value minimizer can guarantee
        
        Returns:
        - score: numerical evaluation of board position
        """
        
        # Base cases: check for terminal states
        if board.check_winner(self.symbol):
            return 10 - depth  # Prefer faster wins
        elif board.check_winner(self.human_symbol):
            return depth - 10  # Prefer slower losses
        elif board.is_full():
            return 0  # Draw
        
        if is_maximizing:
            # AI's turn - maximize score
            max_score = float('-inf')
            
            for move in board.get_empty_positions():
                row, col = move
                board.state[row][col] = self.symbol
                
                score = self.minimax(board, depth + 1, False, alpha, beta)
                board.state[row][col] = ''
                
                max_score = max(score, max_score)
                alpha = max(alpha, score)
                
                # Alpha-Beta pruning
                if beta <= alpha:
                    break
            
            return max_score
        
        else:
            # Human's turn - minimize score
            min_score = float('inf')
            
            for move in board.get_empty_positions():
                row, col = move
                board.state[row][col] = self.human_symbol
                
                score = self.minimax(board, depth + 1, True, alpha, beta)
                board.state[row][col] = ''
                
                min_score = min(score, min_score)
                beta = min(beta, score)
                
                # Alpha-Beta pruning
                if beta <= alpha:
                    break
            
            return min_score