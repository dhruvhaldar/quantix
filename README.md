# Quantix: Systems Engineering Simulation

**Quantix** is a simulation toolkit for analyzing complex stochastic systems, designed for the KTH course **[SF2863 Systems Engineering](https://www.kth.se/social/course/SF2863)**. It integrates classical operations research methods to model manufacturing environments where machine reliability, queueing dynamics, and inventory management are tightly coupled.

## Table of Contents
- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
- [Simulation Logic](#simulation-logic)
- [Visualization & Analysis](#visualization--analysis)
- [Project Structure](#project-structure)
- [License](#license)

## Features

Quantix simulates a production line where machines degrade over time, leading to capacity fluctuations and the need for spare parts. It unifies:

1.  **Markov Chains**: Models machine health transitions (Good $\rightleftharpoons$ Broken).
2.  **M/M/k Queueing**: Models the production line. Active machines serve as servers; system capacity changes dynamically with machine health.
3.  **(s, S) Inventory Policy**: Manages spare parts for repairs. Includes lead times and stochastic demand driven by machine breakdowns.
4.  **Optimization**:
    *   **Marginal Allocation**: Optimal resource distribution.
    *   **Dynamic Programming**: Determines optimal replacement policies to minimize long-term costs.

## Installation

Quantix is written in Python. It is recommended to use a virtual environment.

1.  Clone the repository and navigate into it:
    ```bash
    git clone https://github.com/dhruvhaldar/quantix.git
    cd quantix
    ```

2.  Create and activate a virtual environment:
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

Run the simulation via the Command Line Interface (CLI):

```bash
python3 -m quantix.main --duration 100 --machines 10 --lambda-rate 5 --inv-s 2 --inv-S 10
```

### Arguments

| Argument | Description | Default |
| :--- | :--- | :--- |
| `--duration` | Length of simulation (time units) | `100.0` |
| `--machines` | Number of machines/servers | `10` |
| `--lambda-rate` | Customer arrival rate ($\lambda$) | `5.0` |
| `--mu-rate` | Service rate per machine ($\mu$) | `1.0` |
| `--pfail` | Probability of machine failure per step | `0.01` |
| `--inv-s` | Inventory reorder point ($s$) | `2` |
| `--inv-S` | Inventory order-up-to level ($S$) | `10` |
| `--lead-time` | Spare part lead time | `5.0` |
| `--output` | Directory for output plots | `assets` |

### Custom Scenarios

**High Load & Failures**: Simulate a stressed system with frequent breakdowns.
```bash
python3 -m quantix.main --lambda-rate 8 --pfail 0.05 --inv-s 5 --inv-S 20
```

**Lean Inventory**: Simulate a system with minimal spare parts.
```bash
python3 -m quantix.main --inv-s 1 --inv-S 3 --lead-time 10
```

## Simulation Logic

The simulation operates in discrete time steps ($dt=1$):

1.  **Machine Health**: Machines transition from *Good* to *Broken* based on failure probability (`pfail`).
2.  **Repairs**: Broken machines request spare parts.
    *   If inventory > 0: Part is used, machine is repaired immediately.
    *   If inventory = 0: Machine waits for replenishment (backlog).
3.  **Inventory Management**:
    *   Policy: $(s, S)$. If inventory level $I \le s$, order $S - I$ units.
    *   Replenishment arrives after `lead-time`.
4.  **Production (Queueing)**:
    *   Active *Good* machines process the queue.
    *   Throughput is limited by the number of active servers.

## Visualization & Analysis

The simulation generates plots in the specified output directory (default: `assets/`).

### System State
Tracks the queue length and spare parts inventory over time. Note how inventory depletion (green) often precedes queue buildup (blue) as machines fail and cannot be repaired.
![System State](docs/images/system_state.png)

### Machine Health
Shows the number of broken machines over time. High peaks indicate periods of system vulnerability where capacity is significantly reduced.
![Machine Health](docs/images/machine_health.png)

### Throughput
Visualizes the production rate (units processed per step). The moving average (orange line) helps identify trends amidst stochastic noise.
![Throughput](docs/images/throughput.png)

## Testing

To run unit and end-to-end tests:

```bash
python3 -m unittest discover tests
```

## Project Structure

```
quantix/
├── quantix/
│   ├── models/            # Mathematical models
│   │   ├── markov.py      # Markov Chain logic
│   │   ├── queueing.py    # M/M/k Queue logic
│   │   ├── inventory.py   # (s, S) Inventory logic
│   │   └── optimization.py # Optimization algorithms
│   ├── simulation.py      # Integrated simulation engine
│   ├── visualization.py   # Plotting utilities
│   ├── main.py            # CLI entry point
│   └── __init__.py
├── docs/
│   └── images/            # Static assets for documentation
├── tests/                 # Unit and E2E tests
├── requirements.txt       # Dependencies
└── README.md              # Documentation
```

## License

MIT License.
