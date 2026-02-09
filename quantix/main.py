import argparse
import sys
from quantix.simulation import Simulation
from quantix.visualization import Visualizer
from quantix.models.optimization import Optimizer

def run_optimization_analysis():
    print("\n--- Optimization Analysis ---")
    print("Calculating optimal replacement policy for machines...")
    
    # Assumptions for optimization
    max_age = 5
    cost_replace = 500 # Cost to replace
    # Cost to keep increases with age (higher failure risk -> higher maintenance)
    cost_keep_func = lambda age: age * 150
    horizon = 5
    
    policy, min_cost = Optimizer.optimal_replacement(max_age, cost_keep_func, cost_replace, horizon)
    
    print(f"Assumptions: Max Age={max_age}, Replacement Cost={cost_replace}, Maintenance=Age*150, Horizon={horizon}")
    print(f"Optimal Policy (Age 0 to {max_age}): {policy}")
    print(f"Minimum Expected Cost: {min_cost}")
    print("-----------------------------\n")

def main():
    parser = argparse.ArgumentParser(description="Quantix: Systems Engineering Simulation")
    
    parser.add_argument("--duration", type=float, default=100.0, help="Simulation duration (time units)")
    parser.add_argument("--machines", type=int, default=10, help="Number of machines/servers")
    parser.add_argument("--lambda-rate", type=float, default=5.0, help="Customer arrival rate (lambda)")
    parser.add_argument("--mu-rate", type=float, default=1.0, help="Service rate per machine (mu)")
    parser.add_argument("--pfail", type=float, default=0.01, help="Probability of machine failure per step")
    parser.add_argument("--inv-s", type=int, default=2, help="Inventory reorder point (s)")
    parser.add_argument("--inv-S", type=int, default=10, help="Inventory order-up-to level (S)")
    parser.add_argument("--lead-time", type=float, default=5.0, help="Inventory replenishment lead time")
    parser.add_argument("--output", type=str, default="assets", help="Directory for output plots")
    
    args = parser.parse_args()
    
    print(f"Starting Quantix Simulation...")
    
    # Run optimization analysis first
    run_optimization_analysis()

    print(f"Configuration: {args}")
    
    sim = Simulation(
        num_machines=args.machines,
        duration=args.duration,
        dt=1.0,
        lambda_rate=args.lambda_rate,
        mu_rate=args.mu_rate,
        p_fail=args.pfail,
        inv_s=args.inv_s,
        inv_S=args.inv_S,
        lead_time=args.lead_time
    )
    
    print("Running simulation...")
    history = sim.run()
    
    print(f"Simulation complete. Steps: {len(history['time'])}")
    print(f"Generating plots in '{args.output}'...")
    
    Visualizer.plot_simulation_history(history, args.output)
    
    print("Done.")

if __name__ == "__main__":
    main()
