from brian2 import SpikeMonitor, StateMonitor, run, ms
import numpy as np

class DecisionTask:
    def __init__(self, network, duration, dt):
        self.net = network
        self.duration = duration * ms
        self.dt = dt * ms

    def run(self):
        # Monitors
        spike_mon_exc = SpikeMonitor(self.net.exc_neurons)
        spike_mon_inh = SpikeMonitor(self.net.inh_neurons)
        state_mon = StateMonitor(self.net.exc_neurons, 'v', record=[0, self.net.n_exc // 2])
        self.net.add(spike_mon_exc, spike_mon_inh, state_mon)

        # Run simulation
        self.net.run(self.duration, report='text')

        # Decision: Compare firing rates of two excitatory subpopulations
        rates1 = np.sum(spike_mon_exc.count[:self.net.n_exc // 2]) / (self.net.n_exc // 2) / (self.duration / second)
        rates2 = np.sum(spike_mon_exc.count[self.net.n_exc // 2:]) / (self.net.n_exc // 2) / (self.duration / second)
        decision = 1 if rates2 > rates1 else 0  # Choose stimulus 2 if higher rate

        return {
            'spike_times_exc': spike_mon_exc.t,
            'spike_ids_exc': spike_mon_exc.i,
            'spike_times_inh': spike_mon_inh.t,
            'spike_ids_inh': spike_mon_inh.i,
            'voltages': state_mon.v,
            'decision': decision,
            'rates1': rates1,
            'rates2': rates2
        }