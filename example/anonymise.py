import json
import hashlib
import os
from collections import OrderedDict
from datetime import datetime
import argparse

if os.path.exists("secret.txt"):
    print("File secret.txt exists taking it as a SALT")
    f = open("secret.txt", "r").readlines()
    SALT = f[0].strip()
else:
    print("File does not exist taking demo as a SALT please create a secret.txt to secure the dataset")
    SALT = "demo"


def get_hash(texte):
    """Generate SHA-256 hash for a string."""
    return hashlib.sha256((SALT + texte).encode('utf-8')).hexdigest()

def tronquer_date(date_str):
    """
    Truncate minutes and seconds from a date to keep only the hour.
    Convert 'YYYY-MM-DD HH:MM:SS' to 'YYYY-MM-DD HH:00:00'.
    """
    try:
        dt = datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S")
        dt = dt.replace(minute=0, second=0, microsecond=0)
        return dt.strftime("%Y-%m-%d %H:%M:%S")
    except Exception:
        return date_str

def traiter_donnees(donnees, map_auteurs):
    """
    Recursive function to traverse and clean the JSON.
    """
    if isinstance(donnees, dict):
        nouveau_dict = OrderedDict()
        for cle, valeur in donnees.items():

            # 1. Anonymize 'author' field
            if cle == 'author' and isinstance(valeur, str):
                if valeur == "[deleted]":
                    nouveau_dict[cle] = "[deleted]"
                else:
                    if valeur not in map_auteurs:
                        map_auteurs[valeur] = "user_" + get_hash(valeur)[:8]
                    nouveau_dict[cle] = map_auteurs[valeur]

            # 2. Hash 'permalink' field
            elif cle == 'permalink' and isinstance(valeur, str):
                nouveau_dict[cle] = "hash_" + get_hash(valeur)[:12]
            # 2.2 Hash link_id and parent_id
            elif cle in ('link_id', 'parent_id') and isinstance(valeur, str):
                nouveau_dict[cle] = "hash_" + get_hash(valeur)[:12]

            # 3. Truncate dates (fixed)
            elif cle in ('created', 'created_utc') and isinstance(valeur, str):
                nouveau_dict[cle] = tronquer_date(valeur)

            # 4. Recursion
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
    Read JSON file, apply cleaning, and save result.
    """
    print(f"Processing {input_filename}...")

    try:
        if not os.path.exists(input_filename):
            print(f"Error: File {input_filename} does not exist.")
            return

        map_auteurs = {}

        with open(input_filename, 'r', encoding='utf-8') as f:
            donnees_propre = traiter_donnees(json.load(f), map_auteurs)

        with open(output_filename, 'w', encoding='utf-8') as f:
            json.dump(donnees_propre, f, ensure_ascii=False, indent=2)

        print(f"Cleaned file saved as: {output_filename}")
        print("Operations performed:")
        print("- Author pseudonymization (author)")
        print("- Permalink hashing (permalink)")
        print("- Date grouping - Exact hour (HH:00:00)")

    except FileNotFoundError:
        print(f"Error: File {input_filename} not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Clean and anonymize a JSON file.")
    parser.add_argument("filename", type=str, help="Name of the JSON file (without extension) to process.")
    args = parser.parse_args()

    input_fichier = f"{args.filename}.json"
    output_fichier = f"{args.filename}_cleaned.json"

    nettoyer_fichier_json(input_fichier, output_fichier)
