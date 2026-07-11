"""Minimax with Alpha-Beta Pruning.

Implements minimax with alpha-beta pruning to search fewer states.
Imports TicTacToe and utility methods from MINIMAX_algo for code reuse.
"""

from typing import Any, Optional, Tuple
from MINIMAX_algo import TicTacToe, count_calls, minimax, best_move_minimax


@count_calls
def minimax_alpha_beta(
    game: TicTacToe,
    depth: int,
    alpha: float,
    beta: float,
    is_maximizing: bool,
    ai: str,
    human: str,
) -> int:
    """Minimax with Alpha-Beta Pruning.
    
    alpha: the best value that the maximizing player is currently assured of.
    beta: the best value that the minimizing player is currently assured of.
    """
    winner = game.winner()
    if winner == ai:
        return 10 - depth
    if winner == human:
        return depth - 10
    if game.is_full():
        return 0

    if is_maximizing:
        best = float("-inf")
        for move in game.available_moves():
            game.make_move(move, ai)
            score = minimax_alpha_beta(game, depth + 1, alpha, beta, False, ai, human)
            game.undo_move(move)
            best = max(best, score)
            alpha = max(alpha, best)
            if beta <= alpha:
                break  # Beta cutoff
        return int(best)
    else:
        best = float("inf")
        for move in game.available_moves():
            game.make_move(move, human)
            score = minimax_alpha_beta(game, depth + 1, alpha, beta, True, ai, human)
            game.undo_move(move)
            best = min(best, score)
            beta = min(beta, best)
            if beta <= alpha:
                break  # Alpha cutoff
        return int(best)


def best_move_alpha_beta(game: TicTacToe, ai: str, human: str) -> Tuple[Optional[int], int]:
    """Find the best move for the AI using Minimax with Alpha-Beta Pruning."""
    best_score = float("-inf")
    best_move = None
    minimax_alpha_beta.calls = 0  # reset call counter
    alpha = float("-inf")
    beta = float("inf")
    
    for move in game.available_moves():
        game.make_move(move, ai)
        score = minimax_alpha_beta(game, 0, alpha, beta, False, ai, human)
        game.undo_move(move)
        if score > best_score:
            best_score = score
            best_move = move
        alpha = max(alpha, best_score)
            
    return best_move, int(best_score)


if __name__ == "__main__":
    print("Tic-Tac-Toe Minimax with Alpha-Beta Pruning Demonstration")
    print("Comparing Minimax vs. Alpha-Beta Pruning on an empty board...\n")
    
    # Run Alpha-Beta
    game_ab = TicTacToe()
    move_ab, score_ab = best_move_alpha_beta(game_ab, ai="X", human="O")
    
    # Run Plain Minimax for comparison
    game_m = TicTacToe()
    move_m, score_m = best_move_minimax(game_m, ai="X", human="O")
    
    print("--- Results ---")
    print(f"Minimax     -> best move: {move_m}, score: {score_m}, nodes explored: {minimax.calls}")
    print(f"Alpha-Beta  -> best move: {move_ab}, score: {score_ab}, nodes explored: {minimax_alpha_beta.calls}")
    
    reduction = (minimax.calls - minimax_alpha_beta.calls) / minimax.calls * 100
    print(f"\nReduction in search space: {reduction:.2f}% (saved {minimax.calls - minimax_alpha_beta.calls} states)")
