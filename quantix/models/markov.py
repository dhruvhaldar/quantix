import numpy as np

class MarkovSystem:
    def __init__(self, states, transition_matrix, initial_state=None):
        """
        Initialize the Markov System.

        Args:
            states (list): List of state names (e.g., ['Good', 'Degrading', 'Broken']).
            transition_matrix (np.ndarray or list of lists): N x N matrix of transition probabilities.
            initial_state (str): Starting state. If None, chosen randomly based on steady state or uniform.
        """
        self.states = states
        self.transition_matrix = np.array(transition_matrix)
        
        if self.transition_matrix.shape != (len(states), len(states)):
            raise ValueError("Transition matrix dimensions must match number of states.")
            
        # Verify row sums are 1
        if not np.allclose(self.transition_matrix.sum(axis=1), 1):
            raise ValueError("Transition matrix rows must sum to 1.")
            
        if initial_state:
            if initial_state not in states:
                raise ValueError(f"Initial state {initial_state} not in states list.")
            self.current_state_index = states.index(initial_state)
        else:
            self.current_state_index = 0 # Default to first state
            
    def step(self):
        """Transition to the next state."""
        current_probs = self.transition_matrix[self.current_state_index]
        self.current_state_index = np.random.choice(len(self.states), p=current_probs)
        return self.get_state()
        
    def get_state(self):
        """Return the current state name."""
        return self.states[self.current_state_index]

    def reset(self, state):
        """Force the system into a specific state (e.g., after repair)."""
        if state not in self.states:
             raise ValueError(f"State {state} not in states list.")
        self.current_state_index = self.states.index(state)
