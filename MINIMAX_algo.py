"""Minimax Algorithm.

Implements the Minimax decision rule on a Tic-Tac-Toe game.
Uses a helper decorator to count the number of recursive states explored.
"""

from typing import Any, List, Optional, Tuple


class TicTacToe:
    """Tic-Tac-Toe game engine to play moves, check for winners, and undo moves."""
    
    LINES: Tuple[Tuple[int, int, int], ...] = (
        (0, 1, 2), (3, 4, 5), (6, 7, 8),   # rows
        (0, 3, 6), (1, 4, 7), (2, 5, 8),   # cols
        (0, 4, 8), (2, 4, 6),              # diagonals
    )

    def __init__(self) -> None:
        self.board: List[str] = [" "] * 9

    def available_moves(self) -> List[int]:
        return [i for i, cell in enumerate(self.board) if cell == " "]

    def make_move(self, pos: int, player: str) -> None:
        self.board[pos] = player

    def undo_move(self, pos: int) -> None:
        self.board[pos] = " "

    def winner(self) -> Optional[str]:
        for a, b, c in self.LINES:
            if self.board[a] != " " and self.board[a] == self.board[b] == self.board[c]:
                return self.board[a]
        return None

    def is_full(self) -> bool:
        return " " not in self.board

    def print_board(self) -> None:
        rows = [" | ".join(self.board[i:i + 3]) for i in (0, 3, 6)]
        print(("\n" + "-" * 9 + "\n").join(rows))


def count_calls(func: Any) -> Any:
    """Decorator that counts recursive calls, so we can compare how many
    nodes Minimax vs. Alpha-Beta actually visit for the same position."""
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        wrapper.calls += 1
        return func(*args, **kwargs)
    wrapper.calls = 0
    return wrapper


@count_calls
def minimax(game: TicTacToe, depth: int, is_maximizing: bool, ai: str, human: str) -> int:
    """Recursive minimax function.
    
    Returns evaluation score for a state:
      - 10 - depth: reward faster wins for AI.
      - depth - 10: penalize earlier losses for AI.
      - 0: draw or draw-potential state.
    """
    winner = game.winner()
    if winner == ai:
        return 10 - depth       # reward faster wins
    if winner == human:
        return depth - 10       # penalize earlier losses
    if game.is_full():
        return 0

    if is_maximizing:
        best = float("-inf")
        for move in game.available_moves():
            game.make_move(move, ai)
            score = minimax(game, depth + 1, False, ai, human)
            game.undo_move(move)
            if score > best:
                best = score
        return int(best)
    else:
        best = float("inf")
        for move in game.available_moves():
            game.make_move(move, human)
            score = minimax(game, depth + 1, True, ai, human)
            game.undo_move(move)
            if score < best:
                best = score
        return int(best)


def best_move_minimax(game: TicTacToe, ai: str, human: str) -> Tuple[Optional[int], int]:
    """Find the best move for the AI using plain Minimax."""
    best_score = float("-inf")
    best_move = None
    minimax.calls = 0  # reset call counter
    
    for move in game.available_moves():
        game.make_move(move, ai)
        score = minimax(game, 0, False, ai, human)
        game.undo_move(move)
        if score > best_score:
            best_score = score
            best_move = move
            
    return best_move, int(best_score)


if __name__ == "__main__":
    print("Tic-Tac-Toe Minimax Demonstration (X = AI, O = Human)")
    print("Finding the best first move on an empty board:")
    game = TicTacToe()
    game.print_board()
    
    move, score = best_move_minimax(game, ai="X", human="O")
    print(f"\nBest move: {move} (score: {score})")
    print(f"Total minimax calls/states visited: {minimax.calls}")
