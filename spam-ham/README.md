@'

\# Classification de SMS : spam ou ham



Détection de spams dans des SMS avec du machine learning.



\## Données

SMS Spam Collection (UCI Machine Learning Repository) : 5 572 messages, dont 747 spams (13 %).

Téléchargement : https://archive.ics.uci.edu/dataset/228/sms+spam+collection

Placer le fichier `SMSSpamCollection` dans ce dossier.



\## Méthode

\- Transformation du texte en sac de mots (`CountVectorizer`)

\- Modèle : Naive Bayes multinomial (scikit-learn)

\- Séparation entraînement / test : 80 % / 20 %, stratifiée pour garder la même proportion de spams



\## Résultats (1 115 messages de test)



| Classe | Précision | Rappel |

|---|---|---|

| ham | 0,99 | 0,99 |

| spam | 0,93 | 0,95 |



Exactitude globale : 98 %.



\## Lancer



&#x20;   pip install pandas scikit-learn

&#x20;   python spam\_ham.py

'@ | Set-Content spam-ham\\README.md -Encoding UTF8

