from statsmodels.stats.proportion import proportions_ztest

def run_conversion_ztest(control_conv, control_size, variant_conv, variant_size):
    # L'ordre est CRUCIAL : [Variante, Contrôle]
    count = [variant_conv, control_conv]
    nobs = [variant_size, control_size]
    
    # Teste si Variante > Contrôle
    z_stat, p_value = proportions_ztest(count, nobs, alternative='larger')
    
    # Force la conversion en booléen Python natif
    is_significant = bool(p_value < 0.05)
    
    return z_stat, p_value, is_significant