import scipy.stats as stats

def anova_test(groups):
    f, p = stats.f_oneway(*groups)
    return {
        'f_statistic': round(f, 2),
        'p_value': round(p, 4),
        'decision': 'Reject H₀' if p < 0.05 else 'Fail to Reject H₀'
    }
