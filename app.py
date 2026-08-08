import streamlit as st
import pandas as pd
import json

# Configuration de la page
st.set_page_config(page_title="A/B Test Dashboard", page_icon="📊", layout="wide")

st.title("📊 Tableau de Bord - Résultats A/B Test")
st.markdown("""
Cette application présente les résultats du test A/B évaluant l'impact du canal d'acquisition (Mobile vs Téléphone Fixe) 
sur le taux de conversion et la qualité des dépôts.
""")

# Chargement des résultats pré-calculés par ton pipeline
@st.cache_data
def load_results():
    try:
        with open('data/processed/results.json', 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return None

results = load_results()

if results:
    st.header("1. Impact sur la Conversion (Étape Primaire)")
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Taux de Conversion (Control - Fixe)", f"{results['metrics']['control_conversion_rate'] * 100:.2f}%")
    col2.metric("Taux de Conversion (Variant - Mobile)", f"{results['metrics']['variant_conversion_rate'] * 100:.2f}%")
    col3.metric("Lift Relatif", f"+{results['metrics']['relative _lift'] * 100:.2f}%")
    
    # Explication P-Value Z-test
    p_val_z = results['statistics']['conversion_z_test_p_value']
    is_sig = results['statistics']['conversion_significant']
    
    if is_sig:
        st.success(f"✅ La différence de conversion est statistiquement significative (p-value: {p_val_z:.4f}).")
    else:
        st.warning(f"⚠️ La différence de conversion n'est PAS statistiquement significative (p-value: {p_val_z:.4f}).")
        
    st.divider()
    
    st.header("2. Analyse du Risque Financier (Métrique de Garde)")
    st.markdown("Comparaison du solde bancaire moyen (Balance) entre les deux groupes pour s'assurer de la qualité des clients acquis.")
    
    col4, col5, col6 = st.columns(3)
    col4.metric("Solde Moyen (Control - Fixe)", f"{results['metrics']['control_mean_balance']:.0f} €")
    col5.metric("Solde Moyen (Variant - Mobile)", f"{results['metrics']['variant_mean_balance']:.0f} €", 
                delta=f"{results['metrics']['variant_mean_balance'] - results['metrics']['control_mean_balance']:.0f} €")
    
    p_val_t = results['statistics']['balance_t_test_p_value']
    if p_val_t < 0.05:
        st.error(f"🚨 Alerte Risque : Le canal Mobile attire des clients avec un solde significativement plus faible (p-value: {p_val_t:.4f}).")
    else:
        st.success(f"✅ Aucun impact négatif détecté sur le solde moyen (p-value: {p_val_t:.4f}).")

    st.divider()
    
    st.header("3. Recommandation Finale")
    st.info(f"**Décision algorithmique :** {results['recommendation']}")

else:
    st.error("Les résultats du test n'ont pas été trouvés. Veuillez exécuter le pipeline de données.")