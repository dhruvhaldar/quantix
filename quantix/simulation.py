import numpy as np
from quantix.models.markov import MarkovSystem
from quantix.models.queueing import QueueingSystem
from quantix.models.inventory import InventorySystem

class Simulation:
    def __init__(self, num_machines, duration, dt=1.0, 
                 lambda_rate=5, mu_rate=2,
                 p_fail=0.01,
                 inv_s=2, inv_S=10, lead_time=5):
        self.time = 0
        self.duration = duration
        self.dt = dt
        self.num_machines = num_machines
        
        self.p_fail = p_fail
        # Transition: Good -> Broken with prob p_fail * dt approximately
        # We assume p_fail is probability per step for simplicity
        self.machines = [
            MarkovSystem(['Good', 'Broken'], 
                         [[1-p_fail, p_fail], [0, 1]], 
                         initial_state='Good')
            for _ in range(num_machines)
        ]
        
        self.queue_system = QueueingSystem(lambda_rate, mu_rate, servers=num_machines)
        self.inventory_system = InventorySystem(start_inventory=inv_S, s=inv_s, S=inv_S, lead_time=lead_time)
        
        self.history = {
            "time": [],
            "queue_length": [],
            "inventory": [],
            "broken_machines": [],
            "throughput": []
        }

    def run(self):
        while self.time < self.duration:
            self.step()
            self.time += self.dt
        return self.history

    def step(self):
        # 1. Update Machines (Failures)
        broken_count = 0
        for m in self.machines:
            # We only step if Good. If Broken, it stays Broken (prob 1).
            # But our matrix has [0, 1] for Broken row, so step() works fine.
            state = m.step()
            if state == 'Broken':
                broken_count += 1
        
        # 2. Inventory Step (Repairs)
        # Demand is the number of broken machines needing parts
        # If a machine is broken, we assume it needs a part.
        # If we have inventory, we fix it immediately.
        # If we DON'T have inventory, we wait.
        # Repeated demand is valid if we didn't get it.
        
        inv_stats = self.inventory_system.step(self.dt, demand=broken_count)
        repaired_count = inv_stats['fulfilled']
        
        # Reset `repaired_count` machines from Broken to Good
        repaired_so_far = 0
        for m in self.machines:
            if m.get_state() == 'Broken' and repaired_so_far < repaired_count:
                m.reset('Good')
                repaired_so_far += 1
                
        # Update broken count after repairs
        final_broken_count = broken_count - repaired_count
        active_machines = self.num_machines - final_broken_count
        
        # 3. Queueing Step
        self.queue_system.servers = max(0, active_machines)
        q_stats = self.queue_system.step(self.dt)
        
        # Log history
        self.history["time"].append(self.time)
        self.history["queue_length"].append(q_stats["queue_length"])
        self.history["inventory"].append(inv_stats["inventory"])
        self.history["broken_machines"].append(final_broken_count)
        self.history["throughput"].append(q_stats["departures"])
