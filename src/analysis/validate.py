import numpy as np
from scipy import stats

def validate_model(results, synthetic_data):
    # Synthetic biological data (mean firing rates from prefrontal cortex studies)
    bio_rates = synthetic_data['firing_rates']
    model_rates = np.array([results['rates1'], results['rates2']])

    # Statistical comparison (t-test)
    t_stat, p_value = stats.ttest_ind(model_rates, bio_rates)
    validation = {
        't_stat': t_stat,
        'p_value': p_value,
        'mean_model_rate': np.mean(model_rates),
        'mean_bio_rate': np.mean(bio_rates),
        'is_similar': p_value > 0.05  # Null hypothesis: rates are similar
    }
    return validation