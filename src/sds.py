import random


class SDS:
    def __init__(
        self,
        graph,
        local_rule,
        update_order="fixed",
        seed=None,
        threshold=0.5
    ):
        self.graph = graph
        self.local_rule = local_rule
        self.update_order = update_order
        self.seed = seed
        self.threshold = threshold
        self.rng = random.Random(seed)

    def get_update_order(self):
        """
        Return the order in which vertices are updated.
        """

        nodes = list(self.graph.nodes())

        if self.update_order == "fixed":
            return nodes

        if self.update_order == "random":
            rng = random.Random(self.seed)
            order = nodes.copy()
            self.rng.shuffle(order)
            return order

        raise ValueError(
            "update_order must be 'fixed' or 'random'"
        )

    def update_vertex(self, state, v):
        """
        Apply the local rule to one vertex.
        """

        if self.local_rule.__name__ == "threshold_rule":
            return self.local_rule(
                self.graph,
                state,
                v,
                self.threshold
            )

        return self.local_rule(
            self.graph,
            state,
            v
        )

    def step(self, state):
        """
        Apply one complete sequential SDS update.

        If the update order is

            v1, v2, ..., vn

        then this computes

            F_vn o ... o F_v2 o F_v1.
        """

        new_state = state.copy()

        order = self.get_update_order()

        for v in order:
            new_state[v] = self.update_vertex(
                new_state,
                v
            )

        return new_state