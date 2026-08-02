import random 

def initialize_random_state(G, seed=None, bias=0.5):

    rng = random.Random(seed)
    return {node: 1 if rng.random() < bias else 0 for node in G.nodes()}
