import json
from src.preprocess import load_and_split_data
from src.stats_engine import run_conversion_ztest

def main():
    
    # Load and split the data
    df_clean, control_group, variant_group = load_and_split_data('data/bank.csv')

    # Calculate conversion rates
    control_converted = control_group['converted'].sum()
    control_total = len(control_group)
    variant_converted = variant_group['converted'].sum()
    variant_total = len(variant_group)

    #
    z_stat, p_value, is_significant = run_conversion_ztest(control_converted, control_total, variant_converted, variant_total)

    # Prepare the report
    report = {
        'control_conversion_rate': control_converted / control_total,
        'variant_conversion_rate': variant_converted / variant_total,
        'z_statistic': z_stat,
        'p_value': p_value,
        'is_significant': is_significant,
        'Recommendation' : "Deployer le canal mobile" if is_significant else "Ne pas deployer le canal mobile, garder le canal fixe"
    }

    # Save the report to a JSON file
    with open('report.json', 'w') as f:
        json.dump(report, f, indent=4)
    print ("Report generated and saved to report.json")
        
if __name__ == "__main__":
    main()