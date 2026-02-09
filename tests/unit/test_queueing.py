import unittest
from quantix.models.queueing import QueueingSystem

class TestQueueingSystem(unittest.TestCase):
    def test_init(self):
        qs = QueueingSystem(lambda_rate=5, mu_rate=10, servers=1)
        self.assertEqual(qs.queue_length, 0)
        self.assertEqual(qs.total_processed, 0)
        self.assertEqual(qs.total_arrived, 0)
        
    def test_step(self):
        qs = QueueingSystem(lambda_rate=10, mu_rate=10, servers=1)
        # Simulate a step with high probability of arrival and service
        # With high rate and long dt, should get something
        stats = qs.step(dt=1.0)
        self.assertIn("arrivals", stats)
        self.assertIn("departures", stats)
        self.assertIn("queue_length", stats)
        
        self.assertTrue(stats["arrivals"] >= 0)
        self.assertTrue(stats["departures"] >= 0)
        self.assertTrue(stats["queue_length"] >= 0)
        
    def test_degraded_service(self):
        qs = QueueingSystem(lambda_rate=10, mu_rate=10, servers=1)
        qs.queue_length = 5
        # If service rate is 0, no departures
        stats = qs.step(dt=1.0, current_mu_factor=0.0)
        self.assertEqual(stats["departures"], 0)

if __name__ == '__main__':
    unittest.main()
