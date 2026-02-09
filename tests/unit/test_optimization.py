import unittest
import math
from quantix.models.optimization import Optimizer

class TestOptimizer(unittest.TestCase):
    def test_marginal_allocation(self):
        # Example: 2 items.
        # Item 1: value = sqrt(x), cost = 1
        # Item 2: value = log(x+1), cost = 1
        # Budget = 2
        # x1=1, x2=1: sqrt(1)+log(2) = 1 + 0.69 = 1.69
        # x1=2, x2=0: sqrt(2) = 1.41
        # x1=0, x2=2: log(3) = 1.09
        # Optimal: x1=1, x2=1
        
        funcs = [lambda x: math.sqrt(x), lambda x: math.log(x+1)]
        costs = [1, 1]
        budget = 2
        
        alloc = Optimizer.marginal_allocation(funcs, costs, budget)
        self.assertEqual(alloc, [1, 1])

    def test_marginal_allocation_diminishing(self):
        # Item 1: 10, 18, 24, 28 (gains: 10, 8, 6, 4)
        # Item 2: 8, 15, 21, 26 (gains: 8, 7, 6, 5)
        # Cost 1 each. Budget 3.
        # 1. Gain 10 (Item 1). Budget 2. Alloc [1, 0]
        # 2. Gain 8 (Item 1: 18-10=8). Or Gain 8 (Item 2: 8-0=8).
        #    Ties broken by index usually (idx 0). So Item 1. Alloc [2, 0]. Budget 1.
        # 3. Gain 6 (Item 1: 24-18=6). Or Gain 8 (Item 2: 8-0=8). Pick Item 2. Alloc [2, 1]. Budget 0.
        
        f1 = lambda x: [0, 10, 18, 24, 28, 30][x] if x < 6 else 30
        f2 = lambda x: [0, 8, 15, 21, 26, 30][x] if x < 6 else 30
        
        alloc = Optimizer.marginal_allocation([f1, f2], [1, 1], 3)
        self.assertEqual(alloc, [2, 1])
        
    def test_optimal_replacement(self):
        # Max age 3.
        # Keep cost: age^2 * 10. (0->0, 1->10, 2->40, 3->90)
        # Replace cost: 100.
        # Horizon 2.
        
        policy, min_cost = Optimizer.optimal_replacement(
            max_age=3,
            cost_keep_func=lambda age: age**2 * 10,
            cost_replace=100,
            horizon=2
        )
        
        self.assertEqual(len(policy), 4) # 0, 1, 2, 3
        
        # Age 3 must replace because cost_keep is inf
        self.assertEqual(policy[3], 'Replace')

if __name__ == '__main__':
    unittest.main()
