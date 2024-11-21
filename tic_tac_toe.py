"""
Tic Tac Toe - Classic two-player game
Play against a friend on the same computer!
"""


def print_board(board):
    """Print the current game board"""
    print("\n")
    for i in range(3):
        row = []
        for j in range(3):
            cell = board[i * 3 + j]
            row.append(cell if cell else ' ')
        print(f" {row[0]} | {row[1]} | {row[2]} ")
        if i < 2:
            print("---+---+---")
    print("\n")


def check_winner(board, player):
    """Check if the current player has won"""
    # Check rows
    for i in range(3):
        if board[i * 3] == board[i * 3 + 1] == board[i * 3 + 2] == player:
            return True
    
    # Check columns
    for i in range(3):
        if board[i] == board[i + 3] == board[i + 6] == player:
            return True
    
    # Check diagonals
    if board[0] == board[4] == board[8] == player:
        return True
    if board[2] == board[4] == board[6] == player:
        return True
    
    return False


def is_full(board):
    """Check if the board is full (draw)"""
    return all(cell is not None for cell in board)


def tic_tac_toe():
    """Main Tic Tac Toe game"""
    board = [None] * 9
    players = ['X', 'O']
    current_player = 0
    
    print("=" * 40)
    print("TIC TAC TOE")
    print("=" * 40)
    print("Enter a number 1-9 to place your mark\n")
    print(" 1 | 2 | 3 ")
    print("---+---+---")
    print(" 4 | 5 | 6 ")
    print("---+---+---")
    print(" 7 | 8 | 9 ")
    print()
    
    # Main game loop
    while True:
        print_board(board)
        player = players[current_player]
        
        # Get valid move
        while True:
            try:
                move = int(input(f"Player {player}, enter your move (1-9): ")) - 1
                if move < 0 or move > 8:
                    print("Please enter a number between 1 and 9!")
                    continue
                if board[move] is not None:
                    print("That spot is already taken!")
                    continue
                break
            except ValueError:
                print("Please enter a valid number!")
        
        # Make the move
        board[move] = player
        
        # Check for win
        if check_winner(board, player):
            print_board(board)
            print(f"Congratulations! Player {player} wins!")
            break
        
        # Check for draw
        if is_full(board):
            print_board(board)
            print("It's a draw!")
            break
        
        # Switch player
        current_player = 1 - current_player


if __name__ == "__main__":
    tic_tac_toe()
