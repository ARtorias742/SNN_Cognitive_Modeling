import pytest
import yaml
import numpy as np
from src.simulation.decision_task import DecisionTask
from src.analysis.snn_model import SNN

def load_config():
    with open('config/simulation_config.yml', 'r') as f:
        return yaml.safe_load(f)

def test_decision_task():
    config = load_config()
    np.random.seed(config['simulation']['seed'])
    
    # Initialize SNN and task
    snn = SNN(config)
    network = snn.build()
    task = DecisionTask(snn, config['simulation']['duration'], config['simulation']['dt'])
    
    # Run simulation
    results = task.run()
    
    # Test if results contain expected keys
    assert 'spike_times_exc' in results
    assert 'spike_ids_exc' in results
    assert 'spike_times_inh' in results
    assert 'spike_ids_inh' in results
    assert 'voltages' in results
    assert 'decision' in results
    assert 'rates1' in results
    assert 'rates2' in results
    
    # Test decision logic (stim2 should win due to higher rate)
    assert results['decision'] in [0, 1]
    assert results['rates2'] > results['rates1']  # stim_rate2 > stim_rate1 in config