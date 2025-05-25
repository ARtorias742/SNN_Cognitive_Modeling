import yaml
from src.model.snn_model import SNN
from src.simulation.decision_task import DecisionTask
from src.analysis.validate import validate_model
from src.analysis.plot_results import plot_simulation
from data.synthetic_biological_data import generate_synthetic_data

def load_config():
    with open('config/simulation_config.yml', 'r') as f:
        return yaml.safe_load(f)

def main():
    config = load_config()
    np.random.seed(config['simulation']['seed'])

    # Build and run SNN
    snn = SNN(config)
    network = snn.build()
    task = DecisionTask(snn, config['simulation']['duration'], config['simulation']['dt'])
    results = task.run()

    # Generate synthetic biological data
    bio_data = generate_synthetic_data(config)

    # Validate
    validation = validate_model(results, bio_data)
    print(f"Validation Results: {validation}")

    # Plot
    plot_simulation(results)

if __name__ == "__main__":
    main()