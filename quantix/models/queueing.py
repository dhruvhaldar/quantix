import numpy as np

class QueueingSystem:
    def __init__(self, lambda_rate, mu_rate, servers=1):
        """
        Initialize the M/M/k Queueing System.

        Args:
            lambda_rate (float): Arrival rate (customers per time unit).
            mu_rate (float): Service rate (customers per time unit per server).
            servers (int): Number of servers (k).
        """
        self.lambda_rate = lambda_rate
        self.base_mu_rate = mu_rate
        self.servers = servers
        self.queue_length = 0
        self.total_processed = 0
        self.total_arrived = 0

    def step(self, dt, current_mu_factor=1.0):
        """
        Simulate one time step.

        Args:
            dt (float): Time step duration.
            current_mu_factor (float): Multiplier for service rate (e.g., 0.5 if degraded).
        """
        # Arrivals
        # Number of arrivals in time dt follows Poisson distribution
        arrivals = np.random.poisson(self.lambda_rate * dt)
        self.queue_length += arrivals
        self.total_arrived += arrivals
        
        # Service
        # Effective service rate for one server
        effective_mu = self.base_mu_rate * current_mu_factor
        
        # Number of busy servers
        busy_servers = min(self.queue_length, self.servers)
        
        # Total service rate of the system
        system_service_rate = busy_servers * effective_mu
        
        # Number of departures (approximate with Poisson for simplicity in discrete step)
        # Note: This is an approximation. If dt is large, we might serve more than queue length.
        # To be safe, we cap departures at current queue length.
        if system_service_rate > 0:
            potential_departures = np.random.poisson(system_service_rate * dt)
        else:
            potential_departures = 0

        departures = min(potential_departures, self.queue_length)
        
        self.queue_length -= departures
        self.total_processed += departures
        
        return {
            "arrivals": arrivals,
            "departures": departures,
            "queue_length": self.queue_length
        }

    def get_stats(self):
        return {
            "queue_length": self.queue_length,
            "total_processed": self.total_processed,
            "total_arrived": self.total_arrived
        }
