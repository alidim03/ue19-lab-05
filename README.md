# Recherche de series TV

## desciprtion
Cette application Python permet de rechercher des séries TV
en utilisant l'API TVmaze.

L'utilisateur entre le nom d'une série et l'application affiche les informations comme:

- Nom de la série
- Langue
- Statut
- Date de premiere diffusion
- Genres
- Résumé
- Note
- Nombre de saison

## Prérequis

Python 3.13 ou Docker

## Utilisation avec Python

Installer les dépendances :

bash
pip install -r requirements.txt

Lancer l'application :

bash
python app.py

## Utilisation avec Docker

Construire l'image Docker :

bash
docker build -t ue19-lab-05 .

Lancer le conteneur :

bash
docker run -it --rm ue19-lab-05

