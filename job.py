import os

token = os.getenv("SECRET_API_TOKEN")

if token:
    print("Le secret est bien récupéré !")
else:
    print("Erreur : secret introuvable")
