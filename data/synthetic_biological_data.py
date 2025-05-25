import numpy as np

def generate_synthetic_data(config):
    # Synthetic firing rates based on prefrontal cortex data
    np.random.seed(config['simulation']['seed'])
    mean_rate = (config['input']['stim_rate1'] + config['input']['stim_rate2']) / 2
    return {
        'firing_rates': np.random.normal(mean_rate, 5, 100)  # Hz, synthetic rates
    }