import random
import sequence_creation as sqc
from main import rps_n_rounds

w1 = (0.3640665846208202, 0.2021242603651329, 0.4338091550140469)
w2 = (0.2797832774702264, 0.4220982434088418, 0.29811847912093187)

seq_methods = [
    sqc.random_sequence,
    sqc.group_in_triplets_sequence,
    sqc.adaptive_choice_sequence,
    sqc.max_two_repeats_if_possible_sequence,
    sqc.cyclic_sequence
]


def shuffle_positions(sequence, positions):
    """Shuffle the elements at specified positions in the sequence."""
    if len(positions) < 2:
        return sequence

    # Extract elements at positions
    elements = [sequence[i] for i in positions]

    # Shuffle the elements
    random.shuffle(elements)

    # Create new sequence with shuffled elements
    new_seq = list(sequence)
    for i, pos in enumerate(positions):
        new_seq[pos] = elements[i]

    return tuple(new_seq)


def run_simulation(num_simulations=100000):
    """Run the simulation to test sensitivity to small changes."""
    score_diffs = []

    for sim in range(num_simulations):
        # Randomly select sequence generation methods
        p1_method = random.choice(seq_methods)
        p2_method = random.choice(seq_methods)

        # Generate original sequences
        seq1_orig = p1_method(w1, 30)
        seq2_orig = p2_method(w2, 30)

        # Select 4 random positions (same for both sequences)
        positions = random.sample(range(30), 4)

        # Create shuffled versions
        seq1_shuffled = shuffle_positions(seq1_orig, positions)
        seq2_shuffled = shuffle_positions(seq2_orig, positions)

        # Play games with original sequences
        score_orig = rps_n_rounds(seq1_orig, seq2_orig)

        # Play games with shuffled sequences
        score_shuffled = rps_n_rounds(seq1_shuffled, seq2_shuffled)

        # Calculate difference in Player 1's score
        diff = score_shuffled - score_orig
        score_diffs.append(diff)

    # Calculate statistics
    avg_diff = sum(score_diffs) / len(score_diffs)
    max_diff = max(score_diffs)
    min_diff = min(score_diffs)

    # Count how many times difference was below average
    below_avg_count = sum(1 for diff in score_diffs if diff < avg_diff)

    # Print results
    print("=" * 60)
    print(f"SIMULATION RESULTS (n={num_simulations})")
    print("=" * 60)
    print(f"Average score difference for Player 1: {avg_diff:.6f}")
    print(f"Maximum score difference: {max_diff}")
    print(f"Minimum score difference: {min_diff}")
    print(f"Number of times difference was below average: {below_avg_count}")
    print(f"Percentage below average: {(below_avg_count / num_simulations) * 100:.2f}%")

    # Additional statistics
    abs_diffs = [abs(d) for d in score_diffs]
    avg_abs_diff = sum(abs_diffs) / len(abs_diffs)
    zero_diff_count = sum(1 for diff in score_diffs if diff == 0)

    print("\nAdditional Statistics:")
    print(f"Average absolute difference: {avg_abs_diff:.6f}")
    print(f"Number of times no change in score: {zero_diff_count}")
    print(f"Percentage with no change: {(zero_diff_count / num_simulations) * 100:.2f}%")

    # Distribution analysis
    positive_changes = sum(1 for diff in score_diffs if diff > 0)
    negative_changes = sum(1 for diff in score_diffs if diff < 0)

    print(f"\nChange Distribution:")
    print(f"Positive changes (Player 1 benefited): {positive_changes}")
    print(f"Negative changes (Player 1 harmed): {negative_changes}")
    print(f"No changes: {zero_diff_count}")

    return score_diffs


if __name__ == "__main__":
    print("Starting sensitivity analysis simulation...")
    print("Testing effect of shuffling 4 random positions in sequences.")
    print("Using 5 different sequence generation methods randomly.")
    print()

    score_diffs = run_simulation(100000)