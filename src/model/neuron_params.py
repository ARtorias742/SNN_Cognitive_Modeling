from brian2 import ms, mV

# Neuron and synapse parameters
class NeuronParams:
    def __init__(self, config):
        self.tau = config['neuron']['tau'] * ms
        self.v_rest = config['neuron']['v_rest'] * mV
        self.v_threshold = config['neuron']['v_threshold'] * mV
        self.v_reset = config['neuron']['v_reset'] * mV
        self.refractory = config['neuron']['refractory'] * ms

class SynapseParams:
    def __init__(self, config):
        self.w_exc = config['synapse']['w_exc']
        self.w_inh = config['synapse']['w_inh']
        self.delay = config['synapse']['delay'] * ms