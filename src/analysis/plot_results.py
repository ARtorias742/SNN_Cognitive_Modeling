import matplotlib.pyplot as plt
from brian2 import ms, mV

def plot_simulation(results):
    plt.figure(figsize=(12, 8))

    # Spike raster
    plt.subplot(2, 1, 1)
    plt.plot(results['spike_times_exc'] / ms, results['spike_ids_exc'], '.', label='Excitatory')
    plt.plot(results['spike_times_inh'] / ms, results['spike_ids_inh'], '.', label='Inhibitory')
    plt.xlabel('Time (ms)')
    plt.ylabel('Neuron Index')
    plt.title('Spike Raster Plot')
    plt.legend()

    # Voltage traces
    plt.subplot(2, 1, 2)
    plt.plot(results['voltages'].t / ms, results['voltages'][0] / mV, label='Neuron 0 (Stim 1)')
    plt.plot(results['voltages'].t / ms, results['voltages'][1] / mV, label='Neuron 1 (Stim 2)')
    plt.xlabel('Time (ms)')
    plt.ylabel('Membrane Potential (mV)')
    plt.title('Voltage Traces')
    plt.legend()

    plt.tight_layout()
    plt.savefig('data/output/simulation_results.png')
    plt.show()