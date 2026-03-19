"""
General Rock-Paper-Scissors functionality.

This module provides basic functions for simulating rock-paper-scissors games,
including single-round and multi-round evaluations.

Functions:
- rps(move1, move2): Determines the winner of a single round.
- rps_n_rounds(seq1, seq2): Simulates multiple rounds and prints the results.

Move encoding:
- 'r' = rock
- 'p' = paper
- 's' = scissors
"""


# Mapping of which move beats which (note that "value beats key", not vice versa)
beats = {'r': 'p', 'p': 's', 's': 'r'}  #


def rps(move1, move2):
    """
    Single round of rock-paper-scissors.
    :param move1: Move of player 1
    :param move2: Move of player 2
    :return: Winner (1 if player 1 wins the round, 2 if player 2 wins the round, 0 if there is a tie)
    """
    if move1 == move2:
        return 0
    elif move1 == beats[move2]:
        return 1
    else:
        return 2


def rps_n_rounds(seq1: list[str], seq2: list[str]):
    """
    Rock-paper-scissors game of multiple rounds.
    :param seq1: The sequence of player 1's moves
    :param seq2: The sequence of player 2's moves
    :return: Score of Player 1
    """
    if len(seq1) != len(seq2):
        print('Sequences must have same length')
        return

    # Initialize scores for each player
    score1, score2 = 0, 0

    # Iterate through pairs of moves and update scores
    for move1, move2 in zip(seq1, seq2):
        res = rps(move1, move2)
        if res == 1:
            score1 += 1
            score2 -= 1
        elif res == 2:
            score2 += 1
            score1 -= 1
        elif res == 0:
            pass

    return score1




