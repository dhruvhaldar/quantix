import unittest
import numpy as np
from quantix.models.markov import MarkovSystem

class TestMarkovSystem(unittest.TestCase):
    def test_transitions(self):
        states = ['Good', 'Broken']
        matrix = [[0.9, 0.1], [0.5, 0.5]]
        ms = MarkovSystem(states, matrix, initial_state='Good')
        
        self.assertEqual(ms.get_state(), 'Good')
        
        # Test step (not deterministic, but should be valid state)
        next_state = ms.step()
        self.assertIn(next_state, states)
        
    def test_invalid_matrix(self):
        with self.assertRaises(ValueError):
             MarkovSystem(['A'], [[0.5]]) # Sums to 0.5 != 1
             
    def test_reset(self):
        states = ['Good', 'Broken']
        matrix = [[0.9, 0.1], [0.5, 0.5]]
        ms = MarkovSystem(states, matrix)
        ms.reset('Broken')
        self.assertEqual(ms.get_state(), 'Broken')

if __name__ == '__main__':
    unittest.main()
