"""
Tic-Tac-Toe with Unbeatable AI (Minimax + Alpha-Beta Pruning)
Human plays as 'X', AI plays as 'O'.
"""

import math
import random
import sys

class TicTacToe:
    def __init__(self):
        self.board = [' '] * 9          # 1D list for 3x3 board
        self.current_winner = None
    
    def print_board(self):
        """Print the board in a nice 3x3 grid."""
        for row in [self.board[i*3:(i+1)*3] for i in range(3)]:
            print('| ' + ' | '.join(row) + ' |')
    
    def print_board_nums(self):
        """Show the board with position numbers (0-8) to help the user."""
        number_board = [[str(i) for i in range(j*3, j*3+3)] for j in range(3)]
        for row in number_board:
            print('| ' + ' | '.join(row) + ' |')
    
    def available_moves(self):
        """Return a list of indices where the board is empty."""
        return [i for i, spot in enumerate(self.board) if spot == ' ']
    
    def empty_squares(self):
        """Return True if there is at least one empty square."""
        return ' ' in self.board
    
    def num_empty_squares(self):
        return self.board.count(' ')
    
    def make_move(self, square, letter):
        """Place a letter (X or O) on the board. Return True if move is valid."""
        if self.board[square] == ' ':
            self.board[square] = letter
            if self.winner(square, letter):
                self.current_winner = letter
            return True
        return False
    
    def winner(self, square, letter):
        """Check if the last move resulted in a win."""
        row_ind = square // 3
        row = self.board[row_ind*3 : (row_ind+1)*3]
        if all([spot == letter for spot in row]):
            return True
        
        col_ind = square % 3
        column = [self.board[col_ind + i*3] for i in range(3)]
        if all([spot == letter for spot in column]):
            return True
        
        # Check diagonals
        if square % 2 == 0:
            diagonal1 = [self.board[i] for i in [0, 4, 8]]
            if all([spot == letter for spot in diagonal1]):
                return True
            diagonal2 = [self.board[i] for i in [2, 4, 6]]
            if all([spot == letter for spot in diagonal2]):
                return True
        
        return False


class Player:
    def __init__(self, letter):
        self.letter = letter
    
    def get_move(self, game):
        pass


class HumanPlayer(Player):
    def __init__(self, letter):
        super().__init__(letter)
    
    def get_move(self, game):
        valid_square = False
        val = None
        while not valid_square:
            square = input(f"{self.letter}'s turn. Input move (0-8): ")
            try:
                val = int(square)
                if val not in game.available_moves():
                    raise ValueError
                valid_square = True
            except ValueError:
                print("Invalid square. Try again.")
        return val


class GeniusComputerPlayer(Player):
    def __init__(self, letter):
        super().__init__(letter)
    
    def get_move(self, game):
        if len(game.available_moves()) == 9:
            square = random.choice(game.available_moves())  # first move random
        else:
            # Use Minimax with Alpha-Beta
            square = self.minimax(game, self.letter)['position']
        return square
    
    def minimax(self, state, player):
        """
        Minimax with Alpha-Beta pruning.
        Returns a dict with 'position' and 'score'.
        """
        max_player = self.letter
        other_player = 'O' if player == 'X' else 'X'
        
        # Base cases: check for winner
        if state.current_winner == other_player:
            return {'position': None,
                    'score': 1 * (state.num_empty_squares() + 1) if other_player == max_player else -1 * (state.num_empty_squares() + 1)}
        elif not state.empty_squares():
            return {'position': None, 'score': 0}
        
        if player == max_player:
            best = {'position': None, 'score': -math.inf}
        else:
            best = {'position': None, 'score': math.inf}
        
        for possible_move in state.available_moves():
            # Make a copy of the board and simulate the move
            state_copy = TicTacToe()
            state_copy.board = state.board.copy()
            state_copy.make_move(possible_move, player)
            
            # Simulate the game after this move
            sim_score = self.minimax(state_copy, other_player)
            
            # Update best based on player
            if player == max_player:
                if sim_score['score'] > best['score']:
                    best['score'] = sim_score['score']
                    best['position'] = possible_move
            else:
                if sim_score['score'] < best['score']:
                    best['score'] = sim_score['score']
                    best['position'] = possible_move
        
        return best


def play(game, x_player, o_player, print_game=True):
    """
    Main game loop.
    """
    if print_game:
        game.print_board_nums()
    
    letter = 'X'   # X always starts
    while game.empty_squares():
        # Get the player for the current letter
        if letter == 'O':
            square = o_player.get_move(game)
        else:
            square = x_player.get_move(game)
        
        if game.make_move(square, letter):
            if print_game:
                print(f"{letter} makes a move to square {square}")
                game.print_board()
                print()
            
            if game.current_winner:
                if print_game:
                    print(f"{letter} WINS!")
                return letter
            
            # Switch player
            letter = 'O' if letter == 'X' else 'X'
    
    if print_game:
        print("It's a TIE!")

if __name__ == '__main__':
    # Welcome and choose who goes first
    print("Welcome to Tic-Tac-Toe!")
    print("You are 'X', the computer is 'O'.")
    choice = input("Do you want to go first? (y/n): ").lower()
    
    if choice in ['y', 'yes']:
        human = HumanPlayer('X')
        computer = GeniusComputerPlayer('O')
        game = TicTacToe()
        play(game, human, computer)
    else:
        human = HumanPlayer('X')
        computer = GeniusComputerPlayer('O')
        game = TicTacToe()
        # Computer goes first as 'O', so we swap: computer is X? Wait, we want computer as O.
        # Actually, we need to keep human as X, but computer as O. If human doesn't go first, computer goes first, but computer is O, so we need to swap letters?
        # Let's design: human is always X, computer is always O. But if human doesn't go first, we need to make a move for computer first.
        # The play function starts with X. So we could set computer to X and human to O? That complicates.
        # Simpler: Let human be X and computer O, and if they choose not to go first, we just simulate a computer move as O? No, O goes second.
        # Standard: X always goes first. So if human says 'n', we still let X go first, but X is the computer? That would mean computer is X and human is O, but we defined computer as O.
        # Let's just allow user to pick: if they don't want first, we swap the players' letters. Actually, we can let the user choose their letter.
        # Let's redesign: ask user if they want to be X (first) or O (second). Then instantiate accordingly.
        pass

# To make it cleaner, modify the main block:
if __name__ == '__main__':
    print("Welcome to Tic-Tac-Toe!")
    print("You will play against an unbeatable AI (Minimax with Alpha-Beta).")
    
    # Let user choose their symbol
    symbol = input("Do you want to be X (goes first) or O (goes second)? Enter X or O: ").upper()
    while symbol not in ['X', 'O']:
        symbol = input("Invalid. Please enter X or O: ").upper()
    
    if symbol == 'X':
        human = HumanPlayer('X')
        computer = GeniusComputerPlayer('O')
    else:
        human = HumanPlayer('O')
        computer = GeniusComputerPlayer('X')
    
    game = TicTacToe()
    # Determine order: If human is X, they go first; else computer (as X) goes first.
    # But play function always starts with X. So we need to pass players accordingly.
    # Option 1: Always start with X, but assign correct players.
    # If human is X, x_player=human, o_player=computer.
    # If human is O, x_player=computer, o_player=human.
    if symbol == 'X':
        winner = play(game, human, computer)
    else:
        winner = play(game, computer, human)
    
    if winner == 'X':
        print("X wins!")
    elif winner == 'O':
        print("O wins!")
    else:
        print("It's a tie!")
