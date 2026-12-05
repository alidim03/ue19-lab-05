import requests
import re 

serie = input("Entrez le nom d'une série : ")

url = "https://api.tvmaze.com/search/shows"

try:
    reponse = requests.get(url, params={"q": serie}, timeout=10)
    reponse.raise_for_status()
    donnees = reponse.json()

except requests.exceptions.RequestException:
    print("Impossible de contacter l'API.")
    exit()

if len(donnees) == 0:
    print("Aucune série trouvée.")

for resultat in donnees:
    informations = resultat["show"]
    print("Nom :", informations["name"])
    print("Langue :", informations["language"] or "Non renseignée")
    print("Statut :", informations["status"])
    print("Première diffusion :", informations["premiered"] or "Non disponible")
    print("Genre :", ", " .join(informations["genres"]))
    resume = informations["summary"] or "Non disponible"
    resume = re.sub(r"<[^>]+>", "", resume)
    print("Résumé :", resume)
    print("Note :", informations["rating"]["average"] or "Non disponible")
    
    identifiant = informations["id"]
    url_saisons = f"https://api.tvmaze.com/shows/{identifiant}/seasons"
    reponse_saisons = requests.get(url_saisons)
    saisons = reponse_saisons.json()
    print("Nombre de saison :", len(saisons))
    print("------------------------------")
