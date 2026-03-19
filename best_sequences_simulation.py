from main import rps_n_rounds
import sequence_creation as sqc
import pickle as pkl
import os
import random


# Directory setup to store results
results_dir = os.path.join("results", "Results-best-sequences-fixed-weights")
os.makedirs(results_dir, exist_ok=True)

# Fixed weight vectors (used in all simulations), chosen as representative examples
w1 = (0.3640665846208202, 0.2021242603651329, 0.4338091550140469)
w2 = (0.2797832774702264, 0.4220982434088418, 0.29811847912093187)

# Sequence generation methods (grouped_sequence has been removed)
seqs = [
    sqc.random_sequence,
    sqc.cyclic_sequence,
    # sqc.cyclic_sequence_groups_of_l,
    sqc.group_in_triplets_sequence,
    sqc.adaptive_choice_sequence,
    sqc.max_two_repeats_if_possible_sequence
]


# Helper function to update sequence statistics
def update_sequence_stats(seq_dict: dict, key: tuple, score: int):
    """
    Helper function to update statistics of each sequence
    :param seq_dict: the dictionary in which the sequence is going to be stored (player 1's or player 2's)
    :param key: the actual sequence
    :param score: the score this sequence achieves for the player in whose dictionary it's stored
    :return: None, internal work
    """

    if key not in seq_dict:
        seq_dict[key] = [0, 0, 0, 0]  # [wins, ties, losses, total_score]

    if score > 0:
        seq_dict[key][0] += 1
    elif score == 0:
        seq_dict[key][1] += 1
    else:
        seq_dict[key][2] += 1

    seq_dict[key][3] += score


# Dictionaries to store statistics
p1_sequences = {}
p2_sequences = {}


# Simulation
if __name__ == "__main__":

    for _ in range(1_000_000):

        # Randomly choose the sequence generation method for each player
        s1_func = random.choice(seqs)
        s2_func = random.choice(seqs)

        # Generate the sequences using the (now fixed) weight vectors
        seq1 = s1_func(w1, 30)
        seq2 = s2_func(w2, 30)

        # Keys include the generation method to track each method and see how they perform in general
        seq1_key = (tuple(seq1), s1_func.__name__)
        seq2_key = (tuple(seq2), s2_func.__name__)

        # Simulate the game and get the scores for each player
        score_p1 = rps_n_rounds(seq1, seq2)
        score_p2 = -score_p1

        # Update data
        update_sequence_stats(p1_sequences, seq1_key, score_p1)
        update_sequence_stats(p2_sequences, seq2_key, score_p2)

    # Save results
    p1_path = os.path.join(results_dir, "p1_sequences.pkl")
    p2_path = os.path.join(results_dir, "p2_sequences.pkl")

    with open(p1_path, "wb") as f:
        pkl.dump(p1_sequences, f)

    with open(p2_path, "wb") as f:
        pkl.dump(p2_sequences, f)

    print("Simulation completed, results saved.")
