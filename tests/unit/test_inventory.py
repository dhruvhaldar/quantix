import unittest
from quantix.models.inventory import InventorySystem

class TestInventorySystem(unittest.TestCase):
    def test_init(self):
        inv = InventorySystem(start_inventory=100, s=20, S=100, lead_time=2)
        self.assertEqual(inv.inventory, 100)
        
    def test_demand_fulfillment(self):
        inv = InventorySystem(start_inventory=100, s=20, S=100, lead_time=2)
        stats = inv.step(dt=1, demand=10)
        self.assertEqual(stats["inventory"], 90)
        self.assertEqual(stats["fulfilled"], 10)
        self.assertEqual(stats["shortage"], 0)
        
    def test_reorder_trigger(self):
        inv = InventorySystem(start_inventory=25, s=20, S=100, lead_time=2)
        # Demand 10 brings it to 15, which is < 20. Should trigger order.
        stats = inv.step(dt=1, demand=10)
        self.assertEqual(stats["inventory"], 15)
        self.assertTrue(stats["ordered"] > 0)
        self.assertEqual(stats["ordered"], 100 - 15)
        self.assertEqual(inv.pending_order_amount, 85)
        
    def test_order_arrival(self):
        inv = InventorySystem(start_inventory=15, s=20, S=100, lead_time=1)
        # Trigger order
        inv.step(dt=1, demand=0) # Inventory 15 < 20. Order 85.
        self.assertEqual(inv.pending_order_amount, 85)
        
        # Next step, lead time 1. dt=1. Should arrive.
        stats = inv.step(dt=1, demand=0)
        self.assertEqual(stats["arrived"], 85)
        self.assertEqual(stats["inventory"], 100)
        self.assertEqual(inv.pending_order_amount, 0)

if __name__ == '__main__':
    unittest.main()
