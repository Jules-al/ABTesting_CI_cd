from src.stats_engine import run_conversion_ztest

def test_ztest_significant_difference():
    # Simulation : Variante (500/1000) vs Control (300/1000)
    # La différence est évidente, la p-value doit être < 0.05
    _, p_val, is_sig = run_conversion_ztest(300, 1000, 500, 1000)
    assert p_val < 0.05
    assert is_sig is True

def test_ztest_no_difference():
    # Simulation : Variante (100/1000) vs Control (100/1000)
    _, p_val, is_sig = run_conversion_ztest(100, 1000, 100, 1000)
    assert p_val > 0.05
    assert is_sig is False