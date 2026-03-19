from main import rps_n_rounds
import weight_vector_creation as wvc
import sequence_creation as sqc
import pickle as pkl
import os
import random
from collections import defaultdict


# Directory setup to store results
results_dir = os.path.join("results", "Results-expected-scores1-random-seq")
os.makedirs(results_dir, exist_ok=True)  # Create the directory if it doesn't exist yet

# Define all weight vector generation methods
weights = [
    wvc.fair_weight_vector,
    wvc.random_weight_vector,
    wvc.dominant_weight_vector,
    wvc.suppressed_weight_vector,
    wvc.slightly_biased_weight_vector,
]

# Define all sequence generation methods
# NOTE: cyclic_sequence_groups_of_l will use  default l=2 as defined in the module. To use another group size, specify
#       it inside the module "weight_vector_creation"
seqs = [
    sqc.random_sequence,
    sqc.cyclic_sequence,
    sqc.cyclic_sequence_groups_of_l,
    sqc.grouped_sequence,
    sqc.group_in_triplets_sequence,
    sqc.adaptive_choice_sequence,
    sqc.max_two_repeats_if_possible_sequence
]


# Simulation
if __name__ == "__main__":

    # Loop over each weight vector method for Player 1
    for weight in weights:

        # Define the pickle file path for storing results for this W1
        results_file = os.path.join(results_dir, f"Player1_random_seq_with_{weight.__name__}_results.pkl")

        # Load existing results if the file exists; otherwise, start with an empty dict
        if os.path.exists(results_file):
            with open(results_file, "rb") as f:
                results = pkl.load(f)
        else:
            results = defaultdict(list)

        # Generate Player 1's weight vector for this iteration
        w1 = weight()

        # Run multiple simulations (10,000 games for each W1)
        for _ in range(10000):

            # Generate Player 1 sequence for this game
            seq1 = sqc.random_sequence(w1)

            # Generate Player 2's weight vector and sequence for this game
            w2 = random.choice(weights)()
            seq2 = random.choice(seqs)(w2)

            # Simulate the game and get Player 1's score
            score = rps_n_rounds(seq1, seq2)

            # Store the score in the results dictionary
            seq_key = tuple(seq1)
            results[seq_key].append(score)

        # Save updated results back to disk
        with open(results_file, "wb") as f:
            pkl.dump(results, f)
