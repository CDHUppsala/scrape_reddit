import json
import hashlib
import os
from collections import OrderedDict
from datetime import datetime  # Import ajouté pour gérer les dates proprement

if os.path.exists("secret.txt"):
    print("File secret.txt exists taking it as a SALT")
    f = open("secret.txt", "r").readlines()
    SALT=f[0].strip()
else:
    print("File does not exist taking demo as a SALT please create a secret.txt to secure the dataset")
    SALT="demo"


#SALT = "kalle2026"
def get_hash(texte):
    """Génère un hash SHA-256 pour une chaîne de caractères."""
    return hashlib.sha256((SALT + texte).encode('utf-8')).hexdigest()

def tronquer_date(date_str):
    """
    Tronque les minutes et secondes d'une date pour ne garder que l'heure.
    Convertit 'YYYY-MM-DD HH:MM:SS' en 'YYYY-MM-DD HH:00:00'.
    """
    try:
        # On parse la chaîne de caractères en objet datetime
        dt = datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S")
        # On force les minutes, secondes et microsecondes à 0
        dt = dt.replace(minute=0, second=0, microsecond=0)
        # On reconvertis en chaîne de caractères
        return dt.strftime("%Y-%m-%d %H:%M:%S")
    except Exception:
        # Si le format n'est pas celui attendu, on retourne la chaîne originale
        return date_str

def traiter_donnees(donnees, map_auteurs):
    """
    Fonction récursive pour parcourir et nettoyer le JSON.
    """
    if isinstance(donnees, dict):
        nouveau_dict = OrderedDict()
        for cle, valeur in donnees.items():

            # 1. Anonymisation du champ 'author'
            if cle == 'author' and isinstance(valeur, str):
                if valeur == "[deleted]":
                    nouveau_dict[cle] = "[deleted]"
                else:
                    if valeur not in map_auteurs:
                        map_auteurs[valeur] = "user_" + get_hash(valeur)[:8]

                    nouveau_dict[cle] = map_auteurs[valeur]

            # 2. Hachage du champ 'permalink'
            elif cle == 'permalink' and isinstance(valeur, str):
                nouveau_dict[cle] = "hash_" + get_hash(valeur)[:12]
            # 2.2 Hash link_id and parent_id
            elif cle in ('link_id', 'parent_id') and isinstance(valeur, str):
                nouveau_dict[cle] = "hash_" + get_hash(valeur)[:12]
            
            # 3. Troncation des dates (corrigée)
            elif cle in ('created', 'created_utc') and isinstance(valeur, str): # correction syntaxique et
                nouveau_dict[cle] = tronquer_date(valeur) # correction logique ici

            # 4. Récursion
            else:
                nouveau_dict[cle] = traiter_donnees(valeur, map_auteurs)

        return nouveau_dict

    elif isinstance(donnees, list):
        nouvelle_liste = []
        for element in donnees:
            nouvelle_liste.append(traiter_donnees(element, map_auteurs))
        return nouvelle_liste

    else:
        return donnees

def nettoyer_fichier_json(input_filename, output_filename):
    """
    Lit le fichier JSON, applique les nettoyages et sauvegarde le résultat.
    """
    print(f"Traitement de {input_filename}...")

    try:
        if not os.path.exists(input_filename):
            print(f"Erreur : Le fichier {input_filename} n'existe pas.")
            return

        map_auteurs = {}

        with open(input_filename, 'r', encoding='utf-8') as f:
            donnees_propre = traiter_donnees(json.load(f), map_auteurs)

        with open(output_filename, 'w', encoding='utf-8') as f:
            json.dump(donnees_propre, f, ensure_ascii=False, indent=2)

        print(f"Fichier nettoyé et sauvegardé sous : {output_filename}")
        print("Opérations effectuées :")
        print("- Pseudonymisation des auteurs (author)")
        print("- Hachage des permalinks (permalink)")
        print("- Regroupement des dates - Heure pile exacte (HH:00:00)")

    except FileNotFoundError:
        print(f"Erreur : Le fichier {input_filename} n'a pas été trouvé.")
    except Exception as e:
        print(f"Une erreur s'est produite : {e}")

if __name__ == "__main__":
    input_fichier = "Wolfsbane.json"
    output_fichier = "Wolfsbane_cleaned.json"

    nettoyer_fichier_json(input_fichier, output_fichier)
