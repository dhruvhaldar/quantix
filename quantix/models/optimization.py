import numpy as np

class Optimizer:
    @staticmethod
    def marginal_allocation(functions, costs, budget, max_items_per_type=100):
        """
        Solves the resource allocation problem using marginal analysis.
        Maximize sum(f_i(x_i)) s.t. sum(c_i * x_i) <= B.
        Assumes f_i are concave (diminishing returns).

        Args:
            functions (list of callables): f_i(x) returns value for x items.
            costs (list of float): Cost per item for each type.
            budget (float): Total budget.
            max_items_per_type (int): Upper bound for x_i.

        Returns:
            list of int: Optimal allocation [x_1, x_2, ...].
        """
        n = len(functions)
        allocation = [0] * n
        current_cost = 0
        
        while True:
            best_idx = -1
            best_marginal_gain = -float('inf')
            
            for i in range(n):
                if allocation[i] >= max_items_per_type:
                    continue
                
                cost = costs[i]
                if current_cost + cost > budget:
                    continue
                
                # Marginal gain: (f(x+1) - f(x)) / cost
                gain = (functions[i](allocation[i] + 1) - functions[i](allocation[i])) / cost
                
                if gain > best_marginal_gain:
                    best_marginal_gain = gain
                    best_idx = i
            
            if best_idx != -1 and best_marginal_gain > 0:
                allocation[best_idx] += 1
                current_cost += costs[best_idx]
            else:
                break
                
        return allocation

    @staticmethod
    def optimal_replacement(max_age, cost_keep_func, cost_replace, horizon):
        """
        Dynamic programming for optimal replacement.
        
        Args:
            max_age (int): Maximum age of machine before forced replacement.
            cost_keep_func (callable): Cost to keep machine of age t.
            cost_replace (float): Cost to replace machine (includes first period op cost).
            horizon (int): Number of periods.
            
        Returns:
            list of str: Optimal action for each age at step 0 ('Keep' or 'Replace').
            float: Minimal cost starting with a new machine (age 0).
        """
        # dp[t][age] = min cost from time t to horizon given current age
        # Initialize last step (horizon) with 0 cost
        # We need size up to max_age + 1 (indices 0 to max_age)
        # But if we keep at max_age, we go to max_age + 1, which shouldn't happen or is forced replace.
        # We handle forced replace by cost_keep = inf at max_age.
        
        dp = np.zeros((horizon + 1, max_age + 2)) 
        policy = np.empty((horizon, max_age + 1), dtype=object)
        
        for t in range(horizon - 1, -1, -1):
            for age in range(max_age + 1):
                # Option 1: Keep (if age < max_age)
                cost_keep = float('inf')
                if age < max_age:
                    cost_keep = cost_keep_func(age) + dp[t+1][age+1]
                
                # Option 2: Replace
                # Replacing means we get a new machine (age 0 effectively) for this period
                # Next period it will be age 1.
                cost_replace_action = cost_replace + dp[t+1][1]
                
                if cost_keep <= cost_replace_action:
                    dp[t][age] = cost_keep
                    policy[t][age] = 'Keep'
                else:
                    dp[t][age] = cost_replace_action
                    policy[t][age] = 'Replace'
                    
        return policy[0].tolist(), dp[0][0]
