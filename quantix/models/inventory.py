import numpy as np

class InventorySystem:
    def __init__(self, start_inventory, s, S, lead_time):
        """
        Initialize the Inventory System with (s, S) policy.

        Args:
            start_inventory (int): Initial inventory level.
            s (int): Reorder point.
            S (int): Order-up-to level.
            lead_time (float): Time for order to arrive.
        """
        self.inventory = start_inventory
        self.s = s
        self.S = S
        self.lead_time = lead_time
        self.pending_order_amount = 0
        self.time_until_arrival = 0
        self.total_cost = 0 # Can track holding/ordering/shortage costs
        
    def step(self, dt, demand):
        """
        Simulate one time step.

        Args:
            dt (float): Time step duration.
            demand (int): Amount of inventory consumed in this step.
        """
        # Check for order arrival first (assume start of period arrival)
        arrived_amount = 0
        if self.pending_order_amount > 0:
            self.time_until_arrival -= dt
            if self.time_until_arrival <= 0:
                arrived_amount = self.pending_order_amount
                self.inventory += arrived_amount
                self.pending_order_amount = 0
                self.time_until_arrival = 0

        # Fulfill demand
        fulfilled = min(self.inventory, demand)
        shortage = demand - fulfilled
        self.inventory -= fulfilled
        
        # Check for reorder
        ordered_amount = 0
        if self.inventory < self.s and self.pending_order_amount == 0:
            ordered_amount = self.S - self.inventory
            self.pending_order_amount = ordered_amount
            self.time_until_arrival = self.lead_time
            
        return {
            "inventory": self.inventory,
            "demand": demand,
            "fulfilled": fulfilled,
            "shortage": shortage,
            "ordered": ordered_amount,
            "arrived": arrived_amount
        }
