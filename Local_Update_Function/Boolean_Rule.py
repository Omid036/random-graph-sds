"""
Boolean Rule Module
===================

Generates random Boolean functions for each node in a graph.

Each Boolean function consists of:
    - a list of input nodes (the node's "neighborhood" or "canalizing set")
    - a truth table mapping every possible input pattern to an output bit

This module is completely independent of the simulator.
"""

import random


def generate_boolean_rules(G, k=None, seed=None, self_loops=False):
    """
    Generate a random Boolean function for every node in G.

    For each node, this function:
        1. Selects k input nodes (or all neighbors if k is None).
        2. Builds a truth table of size 2^k with random output bits.

    Parameters
    ----------
    G : networkx.Graph
        The graph topology.
    k : int or None, optional
        Number of inputs per node. If None, uses the node's actual degree.
        If k > degree, all neighbors are used.
    seed : int, optional
        Random seed for reproducibility.
    self_loops : bool, optional
        If True, a node may include itself among its inputs.
        Default is False (Kauffman RBN uses external inputs only).

    Returns
    -------
    rules : dict
        Mapping node -> {
            "inputs": list of input node IDs,
            "table": list of 0/1 values of length 2^k
        }
    """
    rng = random.Random(seed)
    rules = {}

    for node in G.nodes():
        # Collect candidate input nodes
        neighbors = list(G.neighbors(node))
        if self_loops:
            neighbors.append(node)

        # Determine number of inputs
        if k is None:
            inputs = neighbors
        else:
            # If fewer neighbors than k, use all available
            if len(neighbors) <= k:
                inputs = neighbors
            else:
                inputs = rng.sample(neighbors, k)

        num_inputs = len(inputs)
        table_size = 1 << num_inputs  # 2^num_inputs
        table = [rng.choice([0, 1]) for _ in range(table_size)]

        rules[node] = {
            "inputs": inputs,
            "table": table
        }

    return rules


def generate_boolean_rules_fixed_k(G, k, seed=None, self_loops=False):
    """
    Generate random Boolean functions with exactly k inputs per node.

    If a node has fewer than k neighbors, all neighbors are used.

    Parameters
    ----------
    G : networkx.Graph
        The graph topology.
    k : int
        Exact number of inputs per node.
    seed : int, optional
        Random seed for reproducibility.
    self_loops : bool, optional
        If True, a node may include itself among its inputs.

    Returns
    -------
    rules : dict
        Mapping node -> {"inputs": [...], "table": [...]}
    """
    return generate_boolean_rules(G, k=k, seed=seed, self_loops=self_loops)


def generate_boolean_rules_from_degree(G, seed=None, self_loops=False):
    """
    Generate random Boolean functions where each node uses ALL its neighbors
    as inputs (truth table size = 2^degree).

    Parameters
    ----------
    G : networkx.Graph
        The graph topology.
    seed : int, optional
        Random seed for reproducibility.
    self_loops : bool, optional
        If True, a node may include itself among its inputs.

    Returns
    -------
    rules : dict
        Mapping node -> {"inputs": [...], "table": [...]}
    """
    return generate_boolean_rules(G, k=None, seed=seed, self_loops=self_loops)


