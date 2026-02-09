import matplotlib.pyplot as plt
import os

class Visualizer:
    @staticmethod
    def plot_simulation_history(history, output_dir='assets'):
        """
        Plots simulation history and saves to output_dir.
        
        Args:
            history (dict): Dictionary with keys 'time', 'queue_length', 'inventory', 'broken_machines'.
            output_dir (str): Directory to save plots.
        """
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
            
        time = history['time']
        
        # Plot 1: System State (Queue & Inventory)
        plt.figure(figsize=(12, 6))
        plt.plot(time, history['queue_length'], label='Queue Length', color='blue')
        plt.plot(time, history['inventory'], label='Spare Parts Inventory', color='green')
        plt.xlabel('Time')
        plt.ylabel('Count')
        plt.title('System State Over Time')
        plt.legend()
        plt.grid(True)
        plt.savefig(os.path.join(output_dir, 'system_state.png'))
        plt.close()
        
        # Plot 2: Machine Health
        plt.figure(figsize=(12, 6))
        plt.plot(time, history['broken_machines'], label='Broken Machines', color='red')
        plt.xlabel('Time')
        plt.ylabel('Count')
        plt.title('Machine Health Over Time')
        plt.legend()
        plt.grid(True)
        plt.savefig(os.path.join(output_dir, 'machine_health.png'))
        plt.close()
        
        # Plot 3: Throughput
        # Calculate moving average if noisy
        plt.figure(figsize=(12, 6))
        plt.plot(time, history['throughput'], label='Throughput (Departures/Step)', color='orange', alpha=0.5)
        # Simple moving average
        window = min(len(time)//10 + 1, 50)
        if window > 1:
            moving_avg = [sum(history['throughput'][max(0, i-window):i+1])/(i-max(0, i-window)+1) for i in range(len(history['throughput']))]
            plt.plot(time, moving_avg, label=f'Moving Average (n={window})', color='darkorange', linewidth=2)
            
        plt.xlabel('Time')
        plt.ylabel('Units Processed')
        plt.title('Production Throughput')
        plt.legend()
        plt.grid(True)
        plt.savefig(os.path.join(output_dir, 'throughput.png'))
        plt.close()
