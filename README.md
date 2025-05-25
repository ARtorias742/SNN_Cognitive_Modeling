# Spiking Neural Network for Cognitive Modeling

This project implements a spiking neural network (SNN) using Brian2 to simulate decision-making in the prefrontal cortex. The model uses leaky integrate-and-fire neurons and compares two stimuli based on firing rates. Results are validated against synthetic biological data.

## Setup
1. Install dependencies: `pip install -r requirements.txt`
2. Configure parameters in `config/simulation_config.yml`
3. Run the simulation: `python main.py`

## Directory Structure
- `src/`: Source code for model, simulation, and analysis
- `data/`: Synthetic data and simulation outputs
- `config/`: Configuration files
- `tests/`: Unit tests

## Validation
The model compares firing rates with synthetic biological data using a t-test. Results are saved in `data/output/`.