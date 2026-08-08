from statsmodels.stats.proportion import proportions_ztest

def run_conversion_ztest(control_converted, control_total, variant_converted, variant_total):
    """
    Perform a two-proportion z-test to compare the conversion rates between the control and variant groups.
    """
    count = [variant_converted, control_converted]
    nobs = [variant_total, control_total]
    
    z_stat, p_value = proportions_ztest(count, nobs, alternative ='larger')
    
    is_significant = bool(p_value < 0.05)  # Assuming a significance level of 0.05
    return z_stat, p_value, is_significant