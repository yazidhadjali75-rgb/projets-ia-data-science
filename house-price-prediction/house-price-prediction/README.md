# Prédiction des prix immobiliers — Régression linéaire

## Présentation du projet

Ce projet consiste à développer un modèle de régression linéaire en Python permettant de prédire le prix d'une maison à partir de sa surface en mètres carrés.

Le modèle est entraîné grâce à la **descente de gradient**, implémentée manuellement avec NumPy, sans utiliser Scikit-learn pour l'entraînement.

## Technologies utilisées

- Python
- NumPy
- Matplotlib
- Régression linéaire
- Descente de gradient
- Normalisation des données

## Données

Le projet utilise un petit jeu de données illustratif contenant 10 maisons.

- Variable explicative : surface de la maison (m²)
- Variable à prédire : prix de la maison (€)

## Méthodologie

1. Chargement des données avec NumPy.
2. Normalisation des surfaces pour améliorer la convergence de la descente de gradient.
3. Initialisation des paramètres du modèle.
4. Entraînement du modèle par descente de gradient.
5. Conversion des paramètres vers les unités d'origine.
6. Prédiction du prix d'une nouvelle maison.
7. Visualisation des données et de la droite de régression avec Matplotlib.

## Résultats

Pour une maison de 95 m², le modèle estime un prix d'environ :

**255 460,53 €**

Erreur quadratique moyenne (RMSE) :

**3 252,45 €**

## Visualisation

Le graphique représente :
- Les prix des maisons connues
- La droite de régression calculée par le modèle
- La prédiction d'une nouvelle maison

## Installation et exécution

Installer les bibliothèques nécessaires :

```bash
pip install numpy matplotlib
```

Lancer le script :

```bash
python house-price-prediction.py
```

## Objectifs pédagogiques

- Comprendre le fonctionnement de la régression linéaire
- Implémenter la descente de gradient sans bibliothèque de Machine Learning
- Comprendre l'intérêt de la normalisation des données
- Évaluer un modèle de régression avec le RMSE
- Visualiser les prédictions avec Matplotlib

## Limites

Ce projet repose sur un jeu de données illustratif de seulement 10 maisons. Il s'agit d'un projet pédagogique et non d'un outil fiable d'estimation immobilière réelle.
