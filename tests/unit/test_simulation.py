import unittest
from quantix.simulation import Simulation

class TestSimulation(unittest.TestCase):
    def test_run(self):
        sim = Simulation(num_machines=5, duration=10, dt=1.0)
        history = sim.run()
        
        self.assertEqual(len(history["time"]), 10)
        self.assertEqual(len(history["queue_length"]), 10)
        self.assertEqual(len(history["inventory"]), 10)
        self.assertEqual(len(history["broken_machines"]), 10)
        
    def test_broken_machines_reduce_servers(self):
        # Force a high failure rate
        # p_fail=1.0 means it WILL transition to Broken.
        # inv_S=0 means no spares, so they stay broken.
        sim = Simulation(num_machines=5, duration=1, dt=1.0, p_fail=1.0, inv_S=0, inv_s=0)
        
        sim.step()
        
        # Check broken count
        # history has 1 entry
        self.assertEqual(sim.history["broken_machines"][-1], 5)
        
        # Check queue servers
        self.assertEqual(sim.queue_system.servers, 0)

if __name__ == '__main__':
    unittest.main()
