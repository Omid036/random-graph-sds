# Graph Dynamics Framework

A modular Python framework for building and experimenting with **Graph Dynamical Systems (GDS)**.

The goal of this project is to provide a common framework capable of modeling many discrete dynamical systems on graphs, including

- Sequential Dynamical Systems (SDS)
- Random Boolean Networks (RBN)
- Asynchronous Random Boolean Networks (ARBN)
- Generalized ARBN (GARBN)
- Cellular Automata
- Voter Models
- Majority Dynamics
- Threshold Models
- Custom graph dynamical systems

Instead of implementing each model independently, this project decomposes every model into a small collection of reusable mathematical components.

---

# Philosophy

Nearly every graph dynamical system can be described by five fundamental objects:

1. **Graph**
2. **State Space**
3. **Local Update Function**
4. **Scheduler**
5. **Dynamics**

Changing one component changes the model.

For example

| Graph | State | Update | Scheduler | Model |
|--------|---------|------------|-------------|----------|
| Erdős–Rényi | Boolean | Random Boolean | Synchronous | Classical RBN |
| Erdős–Rényi | Boolean | Random Boolean | Random Sequential | ARBN |
| Erdős–Rényi | Boolean | Random Boolean | Random Subset | GARBN |
| Any Graph | Boolean | Majority | Sequential | SDS |
| Any Graph | Boolean | Voter Rule | Random | Voter Model |
| Grid | Boolean | Rule 126 | Synchronous | Cellular Automaton |

The simulator itself never changes.

---

# Architecture

```
Graph Dynamics Framework

├── graphs/
│   ├── erdos_renyi.py
│   ├── complete.py
│   ├── cycle.py
│   ├── grid.py
│   ├── watts_strogatz.py
│   ├── barabasi_albert.py
│   └── custom.py
│
├── states/
│   ├── boolean.py
│   ├── ternary.py
│   ├── integer.py
│   └── continuous.py
│
├── updates/
│   ├── majority.py
│   ├── voter.py
│   ├── threshold.py
│   ├── rule126.py
│   ├── boolean_rule.py
│   └── custom.py
│
├── schedulers/
│   ├── synchronous.py
│   ├── sequential.py
│   ├── random.py
│   ├── cyclic.py
│   └── subset.py
│
├── dynamics/
│   ├── step.py
│   └── simulate.py
│
├── analysis/
│   ├── density.py
│   ├── attractors.py
│   ├── hamming.py
│   ├── entropy.py
│   └── statistics.py
│
└── visualization/
    ├── graph.py
    ├── evolution.py
    └── animation.py
```

---

# Core Design

## Graph

Responsible only for network topology.

Examples

- Erdős–Rényi
- Complete
- Cycle
- Grid
- Watts–Strogatz
- Barabási–Albert
- Custom NetworkX graph

---

## State Space

Defines the possible states of each node.

Examples

```python
{0,1}

{0,1,2}

{-1,1}

Real numbers

User-defined finite sets
```

---

## Local Update Function

Defines how one node changes.

Every local rule follows the same interface.

```python
def local_update(node, G, state, **kwargs):
    ...
    return new_state
```

Examples

- Majority
- Threshold
- Voter
- Rule 126
- Random Boolean
- Probabilistic
- User-defined

---

## Scheduler

Determines

- which nodes update
- when they update
- in what order

Every scheduler follows the interface

```python
def scheduler(G, state, **kwargs):
    ...
    return update_order
```

Examples

- Synchronous
- Sequential
- Random Sequential
- Cyclic
- Random Subset
- Clock Scheduler

---

## Dynamics

Responsible for evolving the system.

The simulator contains **no model-specific logic**.

```python
history = simulate(
    G,
    initial_state,
    update_rule,
    scheduler,
    T=100
)
```

---

# Analysis

The framework provides reusable analysis tools including

- State density
- State counts
- Fixed-point detection
- Cycle detection
- Hamming distance
- Consensus detection
- Attractor analysis
- Activity
- Entropy

---

# Visualization

Visualization utilities include

- Network visualization
- Node coloring
- Time evolution
- Density plots
- Animations
- Phase portraits (where applicable)

---

# Example

```python
from graphs import erdos_renyi
from updates import majority_rule
from schedulers import random_sequential
from dynamics import simulate

G = erdos_renyi(100, 0.05)

state = random_state(
    G,
    values=[0,1,2]
)

history = simulate(
    G,
    state,
    update_rule=majority_rule,
    scheduler=random_sequential,
    T=200
)
```

Changing only the update rule

```python
history = simulate(
    G,
    state,
    update_rule=voter_rule,
    scheduler=random_sequential,
    T=200
)
```

creates a Voter Model.

Changing only the scheduler

```python
scheduler=synchronous
```

creates a different global dynamical system.

---

# Design Principles

- One module, one responsibility.
- Every mathematical object corresponds to one software object.
- The simulator is independent of the chosen model.
- New models should require minimal new code.
- Components should be reusable and composable.
- Prioritize clarity and extensibility over optimization.

---

# Future Work

Possible future extensions include

- Probabilistic Boolean Networks
- Stochastic Cellular Automata
- Dynamic graphs
- Hypergraphs
- Signed networks
- Multilayer networks
- Continuous-time dynamics
- Parallel simulation
- GPU acceleration

---

# References

This framework is inspired by the mathematical formulation of Graph Dynamical Systems and Sequential Dynamical Systems, and is intended as a general platform for experimentation with discrete dynamics on graphs.