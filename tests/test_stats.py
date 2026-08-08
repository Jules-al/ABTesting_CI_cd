from src.stats_engine import run_conversion_ztest

def test_ztest_significant_difference():
    # Variante (500/1000) vs Control (300/1000)
    _, p_val, is_sig = run_conversion_ztest(300, 1000, 500, 1000)
    assert p_val < 0.05
    assert is_sig == True

def test_ztest_no_difference():
    # Variante (100/1000) vs Control (100/1000)
    _, p_val, is_sig = run_conversion_ztest(100, 1000, 100, 1000)
    assert p_val > 0.05
    assert is_sig == False