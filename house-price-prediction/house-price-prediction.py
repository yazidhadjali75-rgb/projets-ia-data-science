
import numpy as np
import matplotlib.pyplot as plt

# Données : surface (m²) et prix (€) de 10 maisons
surfaces = np.array([50, 60, 65, 70, 80, 85, 90, 100, 110, 120])
prix = np.array([150000, 175000, 180000, 200000, 220000, 230000, 250000, 270000, 290000, 310000])

# Normalisation des surfaces
moyenne = surfaces.mean()
ecart = surfaces.std()

x = (surfaces - moyenne) / ecart

# Initialisation du modèle
a = 0.0
b = 0.0

taux_apprentissage = 0.1
nb_iterations = 1000
n = len(x)

# Descente de gradient
for i in range(nb_iterations):
    prix_predit = a * x + b
    erreur = prix_predit - prix

    gradient_a = (2/n) * np.sum(erreur * x)
    gradient_b = (2/n) * np.sum(erreur)

    a = a - taux_apprentissage * gradient_a
    b = b - taux_apprentissage * gradient_b

# Retour aux unités originales
a_original = a / ecart
b_original = b - a_original * moyenne

print(f"Modèle trouvé : prix = {a_original:.2f} * surface + {b_original:.2f}")

# Prédiction
nouvelle_surface = 95
prix_estime = a_original * nouvelle_surface + b_original

print(f"Prix estimé pour une maison de {nouvelle_surface} m² : {prix_estime:.2f} €")

# Calcul de l'erreur moyenne quadratique
prix_predit_final = a_original * surfaces + b_original
rmse = np.sqrt(np.mean((prix_predit_final - prix)**2))

print(f"Erreur moyenne (RMSE) : {rmse:.2f} €")

# Affichage graphique
plt.scatter(surfaces, prix, label="Maisons connues")
plt.plot(surfaces, prix_predit_final, color="red", label="Modèle de prédiction")
plt.scatter(nouvelle_surface, prix_estime, color="green", s=100, label="Nouvelle prédiction")

plt.xlabel("Surface (m²)")
plt.ylabel("Prix (€)")
plt.title("Prédiction de prix immobilier par régression linéaire")
plt.legend()
plt.show()
