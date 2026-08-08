# 📊 End-to-End A/B Testing Pipeline : Optimisation d'Acquisition Bancaire

![Python](https://img.shields.io/badge/Python-3.10-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B.svg)
![CI/CD](https://img.shields.io/badge/CI%2FCD-GitHub_Actions-2088FF.svg)
![Statut](https://img.shields.io/badge/Statut-En_Production-success.svg)

## 🎯 Contexte du Projet (Business Case)

Ce projet implémente une analyse de test A/B de bout en bout pour une campagne de marketing bancaire (Bank Marketing Dataset). L'objectif métier est de déterminer si le canal de contact **Mobile (Variante)** génère de meilleures performances que le **Téléphone Fixe (Contrôle)** pour la souscription à des dépôts à terme.

L'analyse ne s'arrête pas au simple taux de conversion. Dans une approche d'analyse des risques financiers, le projet intègre une **métrique de garde (guardrail metric)** pour s'assurer de la qualité financière des clients acquis.

## 📈 Méthodologie Statistique

*   **Métrique Primaire (Z-Test) :** Analyse du taux de conversion (souscription au produit).
*   **Métrique de Garde (T-Test) :** Analyse du solde bancaire moyen (`balance`) des clients convertis pour vérifier l'impact sur le risque et la rentabilité.
*   **Seuil de confiance :** 95% ($\alpha = 0.05$).

## 🛠️ Stack Technique & Architecture

Ce projet suit les meilleures pratiques **MLOps / DataOps** avec une architecture modulaire et un pipeline automatisé :

*   **Exploration & Preuve de Concept :** Jupyter Notebook (`pandas`, `scipy`, `statsmodels`).
*   **Industrialisation :** Scripts Python modulaires (`src/`).
*   **Intégration Continue (CI) :** Tests unitaires automatisés via `pytest` et GitHub Actions.
*   **Déploiement Continu (CD) :** Tableau de bord interactif déployé sur **Streamlit Community Cloud**.

## 📂 Structure du Répertoire

```text
├── .github/workflows/   # Configuration du pipeline CI/CD (GitHub Actions)
├── data/                # Données brutes et résultats traités (.gitignore)
├── notebooks/           # Notebooks d'exploration (EDA)
├── src/                 # Code source modulaire (nettoyage, moteur statistique)
├── tests/               # Tests unitaires pour valider les calculs statistiques
├── app.py               # Tableau de bord interactif Streamlit
├── generate_report.py   # Script d'exécution du pipeline
└── requirements.txt     # Dépendances du projet
