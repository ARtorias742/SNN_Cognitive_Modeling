import pytest
from src.analysis.snn_model import SNN
from src.analysis.neuron_params import NeuronParams, SynapseParams

def test_snn_initialization():
    config = load_config()
    snn = SNN(config)
    assert snn.n_exc == config['network']['n_excitatory']
    assert snn.n_inh == config['network']['n_inhibitory']
    assert isinstance(snn.neuron_params, NeuronParams)
    assert isinstance(snn.synapse_params, SynapseParams)