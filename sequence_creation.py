"""
Functions for generating sequences of Rock-Paper-Scissors moves.

Functions:
- assign_move_occurrences: Computes the number of occurrences for each move given a weight vector and total rounds.
- random_sequence: Generates a fully random sequence of N moves.
- cyclic_sequence: Generates a cyclic sequence respecting move counts.
- cyclic_sequence_groups_of_l: Generates a cyclic sequence in blocks of size l, respecting move counts.
- grouped_sequence: Generates a sequence in which all moves are grouped together; the order of the groups is randomized.
- group_in_triplets_sequence: Generates a sequence by adding moves in shuffled triplets (r, p, s).
-max_two_repeats_sequence: Generates a sequence at random, disallowing a move to occur three times in a row, as long as
    this is possible


All sequences respect the total number of moves specified by the weight vector and N rounds.
"""

import random
import math
from itertools import cycle


def assign_move_occurrences(weights: tuple[float, float, float], number_of_rounds: int):
    """
    Calculates the number of occurrences of each move based on the weight vector,
    and returns a dictionary with randomized key order.
    """
    moves = ['r', 'p', 's']
    occurs = {}

    # Compute number of occurrences
    for move, weight in zip(moves, weights):
        occurs[move] = math.floor(weight * number_of_rounds)

    # Adjust for rounding errors
    total = sum(occurs.values())
    while total < number_of_rounds:
        move = random.choice(moves)
        occurs[move] += 1
        total += 1

    # Shuffle the order of keys
    items = list(occurs.items())
    random.shuffle(items)
    occurs_shuffled = dict(items)

    return occurs_shuffled


def random_sequence(w, N=12):
    """
    Generate a random sequence of moves according to a weight vector.

    The sequence contains N moves in total, with the number of occurrences of each move ('r', 'p', 's') determined by
    the weight vector `w`. The order of moves is fully randomized.

    :param w: Tuple of weights (p_r, p_p, p_s) specifying the proportion of each move.
    :param N: Total number of moves in the sequence.
    :return: A list of length N containing the moves in random order.
    """
    occurs = assign_move_occurrences(w, N)
    sequence = []

    for move, count in occurs.items():
        sequence.extend([move] * count)
    random.shuffle(sequence)

    return sequence


def cyclic_sequence(w, N=12):
    """
    Generate a cyclic sequence of moves according to a weight vector.

    The sequence contains N moves in total, cycling through moves in the order 'r', 'p', 's'. Each move appears exactly
    as many times as determined by the weight vector `w`.

    :param w: Tuple of weights (p_r, p_p, p_s) specifying the proportion of each move.
    :param N: Total number of moves in the sequence.
    :return: A list of length N containing the moves in cyclic order.
    """
    occurs = assign_move_occurrences(w, N)
    sequence = []

    for move in cycle(occurs.keys()):
        if len(sequence) == N:
            break
        if occurs[move] > 0:
            sequence.append(move)
            occurs[move] -= 1

    return sequence


def cyclic_sequence_groups_of_l(w, N=12, l=2):
    """
    Generate a cyclic sequence of moves in groups of size `l`.

    The sequence contains N moves in total, cycling through moves ('r', 'p', 's'). Each move appears exactly as many
    times as determined by the weight vector `w`. Moves are added in consecutive blocks of size `l` if possible;
    the last block for a move may be smaller if fewer occurrences remain.

    :param w: Tuple of weights (p_r, p_p, p_s) specifying the proportion of each move.
    :param N: Total number of moves in the sequence.
    :param l: Maximum block size for consecutive occurrences of the same move.
    :return: A list of length N containing the moves in cyclic groups.
    """
    occurs = assign_move_occurrences(w, N)
    sequence = []
    for move in cycle(occurs.keys()):
        if len(sequence) == N:
            break
        if occurs[move] > 0:
            if occurs[move] >= l:
                sequence.extend([move] * l)
                occurs[move] -= l
            else:
                sequence.extend([move] * occurs[move])
                occurs[move] = 0
    return sequence


def grouped_sequence(w, N=12):
    """
    Generate a sequence of moves in which all moves will be grouped together

    :param w: Tuple of weights (p_r, p_p, p_s) specifying the proportion of each move
    :param N: Total number of moves in the sequence.
    :return: A list of length N containing the moves in grouped order.
    """
    occurs = assign_move_occurrences(w, N)
    sequence = []
    check = list(occurs.keys())
    random.shuffle(check)  # So that we won't always get the rocks first, then papers, t    hen scissors
    for move in check:
        sequence.extend([move] * occurs[move])

    return sequence


def group_in_triplets_sequence(w, N=12):
    """
    Generate a sequence of moves in which moves are added in triplets (r, p, s), but the triplets each time are shuffled

    :param w: Tuple of weights (p_r, p_p, p_s) specifying the proportion of each move
    :param N: Total number of moves in the sequence.
    :return: A list of length N containing the triplets of moves.
    """
    occurs = assign_move_occurrences(w, N)
    sequence = []
    while len(sequence) < N:
        add = []
        if occurs['r'] > 0:
            add.append('r')
            occurs['r'] -= 1
        if occurs['p'] > 0:
            add.append('p')
            occurs['p'] -= 1
        if occurs['s'] > 0:
            add.append('s')
            occurs['s'] -= 1

        random.shuffle(add)
        sequence.extend(add)

    return sequence

def adaptive_choice_sequence(w, N=12):
    """
    Generate a random sequence of moves where each move is chosen adaptively based
    on the remaining number of occurrences needed to match the weight vector.

    At each step, the probability of picking 'r', 'p', or 's' is proportional
    to how many occurrences of that move are left to reach the total specified
    by the weight vector `w`. This ensures that the final sequence respects
    the exact number of occurrences for each move.

    :param w: Tuple of weights (p_r, p_p, p_s) specifying the proportion of each move.
    :param N: Total number of moves in the sequence.
    :return: A list of length N containing the moves in adaptively random order.
    """

    occurs = assign_move_occurrences(w, N)
    sequence = []
    remaining = N
    while len(sequence) < N:
        picked = random.choices(['r', 'p', 's'],
                                weights=[occurs['r']/remaining, occurs['p']/remaining, occurs['s']/remaining])[0]
        if occurs[picked] > 0:
            sequence.append(picked)
            remaining -= 1
            occurs[picked] -= 1

    return sequence


def max_two_repeats_if_possible_sequence(w, N=12):
    """
    Generate a random sequence of moves where a specific move cannot occur more than 2 times in a row (as long as
    that's possible).
    :param w: Tuple of weights (p_r, p_p, p_s) specifying the proportion of each move
    :param N: Total number of moves in the sequence.
    :return: A list of length N containing the moves of the strategy in order
    """

    occurs = assign_move_occurrences(w, N)
    sequence = []

    while len(sequence) < N:

        allowed_moves = [move for move in ['r', 'p', 's'] if (occurs[move] > 0) and
                         (len(sequence) < 2 or move != sequence[-1] or move != sequence[-2])]

        if not allowed_moves:
            allowed_moves = [move for move in ['r', 'p', 's'] if occurs[move] > 0]

        picked = random.choice(allowed_moves)
        sequence.append(picked)
        occurs[picked] -= 1

    return sequence


