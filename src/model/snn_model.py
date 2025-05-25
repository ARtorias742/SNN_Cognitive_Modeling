from brian2 import NeuronGroup, Synapses, Network, PoissonGroup
from .neuron_params import NeuronParams, SynapseParams

class SNN:
    def __init__(self, config):
        self.n_exc = config['network']['n_excitatory']
        self.n_inh = config['network']['n_inhibitory']
        self.p_connect = config['network']['connection_prob']
        self.neuron_params = NeuronParams(config)
        self.synapse_params = SynapseParams(config)
        self.stim_rate1 = config['input']['stim_rate1']
        self.stim_rate2 = config['input']['stim_rate2']

    def build(self):
        # Neuron model (LIF)
        eqs = '''
        dv/dt = (-(v - v_rest)) / tau : volt (unless refractory)
        v_rest : volt
        tau : second
        '''
        # Excitatory and inhibitory populations
        self.exc_neurons = NeuronGroup(self.n_exc, eqs, threshold='v > v_threshold',
                                       reset='v = v_reset', refractory=self.neuron_params.refractory,
                                       method='euler')
        self.inh_neurons = NeuronGroup(self.n_inh, eqs, threshold='v > v_threshold',
                                       reset='v = v_reset', refractory=self.neuron_params.refractory,
                                       method='euler')
        self.exc_neurons.v_rest = self.neuron_params.v_rest
        self.exc_neurons.tau = self.neuron_params.tau
        self.inh_neurons.v_rest = self.neuron_params.v_rest
        self.inh_neurons.tau = self.neuron_params.tau

        # Synaptic connections
        self.exc_to_exc = Synapses(self.exc_neurons, self.exc_neurons, 'w : 1', on_pre='v_post += w * mV')
        self.exc_to_exc.connect(p=self.p_connect)
        self.exc_to_exc.w = self.synapse_params.w_exc
        self.exc_to_exc.delay = self.synapse_params.delay

        self.exc_to_inh = Synapses(self.exc_neurons, self.inh_neurons, 'w : 1', on_pre='v_post += w * mV')
        self.exc_to_inh.connect(p=self.p_connect)
        self.exc_to_inh.w = self.synapse_params.w_exc
        self.exc_to_inh.delay = self.synapse_params.delay

        self.inh_to_exc = Synapses(self.inh_neurons, self.exc_neurons, 'w : 1', on_pre='v_post += w * mV')
        self.inh_to_exc.connect(p=self.p_connect)
        self.inh_to_exc.w = self.synapse_params.w_inh
        self.inh_to_exc.delay = self.synapse_params.delay

        # Input populations (two stimuli)
        self.input1 = PoissonGroup(self.n_exc // 4, rates=self.stim_rate1 * Hz)
        self.input2 = PoissonGroup(self.n_exc // 4, rates=self.stim_rate2 * Hz)
        self.input1_to_exc = Synapses(self.input1, self.exc_neurons[:self.n_exc // 2], 'w : 1', on_pre='v_post += w * mV')
        self.input1_to_exc.connect(p=0.2)
        self.input1_to_exc.w = self.synapse_params.w_exc
        self.input2_to_exc = Synapses(self.input2, self.exc_neurons[self.n_exc // 2:], 'w : 1', on_pre='v_post += w * mV')
        self.input2_to_exc.connect(p=0.2)
        self.input2_to_exc.w = self.synapse_params.w_exc

        # Network
        self.net = Network(self.exc_neurons, self.inh_neurons, self.exc_to_exc, self.exc_to_inh,
                           self.inh_to_exc, self.input1, self.input2, self.input1_to_exc, self.input2_to_exc)
        return self.net