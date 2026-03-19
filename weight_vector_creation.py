"""
Functions for generating Rock-Paper-Scissors weight vectors.

Weight vectors specify the proportion of times each move ('r', 'p', 's') will
occur in a sequence of moves. Different functions produce different distributions:

- random_weight_vector(): Generates a random weight vector with no strong bias.
- dominant_weight_vector(): Generates a vector where one move is strongly prioritized.
- suppressed_weight_vector(): Generates a vector where one move is strongly underrepresented.
- fair_weight_vector(): Generates an even weight vector where all moves occur equally (1/3 each).
- slightly_biased_weight_vector(): Generates a weight vector close to uniform (1/3 each) with slight random variations.
- two_moves_weight_vector(): Generates a vector where only two moves occur, and one move is never chosen.

After generated, these vectors can be used as input to sequence generation functions.
"""

import random


def random_weight_vector():
    """
    Generates a random weight vector of the form (p_r, p_p, p_s), where p_i is the percentage that move i will occur,
    with respect to the total rounds
    :return: the weight vector as a tuple
    """
    a = random.random()
    b = random.random()
    c = random.random()
    s = a + b + c
    return a/s, b/s, c/s


def dominant_weight_vector():
    """
    Generates a random weight vector of the form (p_r, p_p, p_s), in which vector one value is prioritized (appears
    significantly more times than the other two)
    :return: the weight vector as a tuple
    """
    dominant = random.uniform(0.6, 0.8)  # prioritized value
    remaining = 1 - dominant
    
    b = random.random() * remaining
    c = remaining - b
    w = [dominant, b, c]
    random.shuffle(w) # shuffle the vector so that the prioritized value is not always rock
    return tuple(w)


def suppressed_weight_vector():
    """
    Generates a weight vector of the form (p_r, p_p, p_s), in which vector one value appears significantly fewer times
    than each of the other two.
    :return: the weight vector as a tuple
    """
    suppressed = random.uniform(0.1, 0.15)


    b = random.uniform(0.3, 0.6)
    c = 1 - suppressed - b

    w = [suppressed, b, c]
    random.shuffle(w)  # shuffle the vector
    return tuple(w)


def fair_weight_vector():
    """
    Generates a weight vector (p_r, p_p, p_s), in which all values are equal to 1/3
    :return: the weight vector as a tuple
    """

    return 1/3, 1/3, 1/3


def slightly_biased_weight_vector():
    """
    Generate a weight vector for rock-paper-scissors with a slight bias.
    Each move ('r', 'p', 's') gets a probability close to 1/3, but with small random variations of up to |0.05|.
    The sum of the three weights is always exactly 1.
    :return: the weight vector as a tuple
    """
    eps = 0.05

    a = 1/3 + random.uniform(-eps, eps)
    b = 1/3 + random.uniform(-eps, eps)
    c = 1/3 + random.uniform(-eps, eps)

    s = a + b + c

    return a/s, b/s, c/s

