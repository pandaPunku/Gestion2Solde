# =============================================================================
#  APPLICATION : Gestion2Solde — Version 1.0 (PROGRAMME DE BASE)
#  Domaine     : Moyens de Paiement 
#  Auteur      : Équipe MOE
#  Date        : Avril 2026
# =============================================================================
#
#  DESCRIPTION :
#  Ce programme permet à un opérateur bancaire d'effectuer des dépôts
#  ou des retraits sur le compte d'un client, identifié par son IBAN.
#  Les données des clients sont stockées dans le fichier "clients.json".
#
#  UTILISATION :
#  Lancer le programme : python G2S_programme.py
#
# =============================================================================

import json      # Pour lire et écrire le fichier clients.json
import os        # Pour vérifier si un fichier existe


# -----------------------------------------------------------------------------
# CONSTANTES
# Valeurs fixes utilisées dans tout le programme
# -----------------------------------------------------------------------------

FICHIER_CLIENTS = "clients.json"   # Nom du fichier de données
MONTANT_MINIMUM = 0.01             # Montant minimum d'une opération (en euros)
MONTANT_MAXIMUM = 10000.00         # Montant maximum d'une opération (en euros)


# -----------------------------------------------------------------------------
# GESTION DU FICHIER DE DONNÉES
# -----------------------------------------------------------------------------

def charger_clients():
    """
    Lit le fichier clients.json et retourne la liste des clients.
    Si le fichier n'existe pas, on crée des clients de démonstration.
    """

    # os.path.exists() vérifie si le fichier existe sur le disque
    if not os.path.exists(FICHIER_CLIENTS):
        # Le fichier n'existe pas : on crée des données de démonstration
        print(f"  [INFO] Fichier '{FICHIER_CLIENTS}' non trouvé. Création des données de démonstration.")
        clients_demo = [
            {
                "nom"               : "Alice Martin",
                "iban"              : "FR7630006000011234567890189",
                "solde"             : 1500.00,
                "retraits_consecutifs": 0,
                "compte_bloque"     : False
            },
            {
                "nom"               : "Bob Dupont",
                "iban"              : "FR7630006000019876543210142",
                "solde"             : 320.00,
                "retraits_consecutifs": 0,
                "compte_bloque"     : False
            },
            {
                "nom"               : "Jean-Pierre Décaisse",
                "iban"              : "FR7614508711000001100631820",
                "solde"             : 5800.00,
                "retraits_consecutifs": 0,
                "compte_bloque"     : False
            },
            {
                "nom"               : "Léa Liquidités",
                "iban"              : "FR7630004000031234567890143",
                "solde"             : 48.00,
                "retraits_consecutifs": 0,
                "compte_bloque"     : False
            }            
        ]
        sauvegarder_clients(clients_demo)
        return clients_demo

    # Le fichier existe : on le lit
    # "with open(...)" ouvre le fichier et le ferme automatiquement ensuite
    # "encoding='utf-8'" assure la gestion des accents
    with open(FICHIER_CLIENTS, "r", encoding="utf-8") as fichier:
        # json.load() transforme le contenu JSON en liste Python
        clients = json.load(fichier)

    return clients


def sauvegarder_clients(clients):
    """
    Écrit la liste des clients dans le fichier clients.json.
    Remplace complètement le contenu précédent.
    """
    with open(FICHIER_CLIENTS, "w", encoding="utf-8") as fichier:
        # json.dump() transforme la liste Python en texte JSON
        # indent=4 rend le fichier lisible par un humain (indentation)
        # ensure_ascii=False permet d'écrire les accents correctement
        json.dump(clients, fichier, indent=4, ensure_ascii=False)


# -----------------------------------------------------------------------------
# RECHERCHE D'UN CLIENT
# -----------------------------------------------------------------------------

def trouver_client(clients, iban):
    """
    Recherche un client dans la liste par son IBAN.
    Retourne le client trouvé, ou None si l'IBAN est inconnu.

    Paramètres :
      clients (liste) : la liste complète des clients
      iban    (texte) : l'IBAN saisi par l'opérateur

    Retourne :
      Le dictionnaire du client, ou None si non trouvé
    """

    # On parcourt chaque client de la liste avec une boucle "for"
    for client in clients:
        # On compare l'IBAN du client avec celui saisi
        # .upper() met tout en majuscules pour éviter les erreurs de casse
        # .replace(" ", "") supprime les espaces éventuels
        if client["iban"].upper() == iban.upper().replace(" ", ""):
            return client   # On retourne immédiatement le client trouvé

    # Si on arrive ici, aucun client n'a été trouvé
    return None


# -----------------------------------------------------------------------------
# AFFICHAGE
# -----------------------------------------------------------------------------

def afficher_solde(client):
    """
    Affiche les informations et le solde d'un client de façon lisible.
    """
    print("\n" + "-" * 50)
    print(f"  Client : {client['nom']}")
    print(f"  IBAN   : {client['iban']}")
    print(f"  Solde  : {client['solde']:.2f} €")  # :.2f = 2 décimales
    print("-" * 50)


# -----------------------------------------------------------------------------
# OPÉRATION BANCAIRE (DÉPÔT / RETRAIT)
# -----------------------------------------------------------------------------

def effectuer_operation(client, clients):
    """
    Demande à l'opérateur le type d'opération et le montant,
    vérifie les règles métier, puis met à jour le solde du client.

    Paramètres :
      client  (dict)  : le client sélectionné
      clients (liste) : la liste complète (pour sauvegarder après)
    """

    # --- Choix du type d'opération ---
    print("\n  Quel type d'opération souhaitez-vous effectuer ?")
    print("    1 - Dépôt")
    print("    2 - Retrait")
    print("    0 - Annuler")

    choix = input("\n  Votre choix : ").strip()

    if choix == "0":
        print("  Opération annulée.")
        return

    if choix not in ["1", "2"]:
        print("  [ERREUR] Choix invalide. Opération annulée.")
        return

    # On détermine le type d'opération en clair
    type_operation = "depot" if choix == "1" else "retrait"

    # --- Saisie du montant ---
    saisie = input("  Montant (en euros) : ").strip()

    # On tente de convertir la saisie en nombre décimal
    # Si l'utilisateur a tapé du texte, on attrape l'erreur avec "try/except"
    try:
        montant = float(saisie)
    except ValueError:
        print("  [ERREUR] Montant invalide. Veuillez saisir un nombre.")
        return

    # --- Vérification du montant ---
    if montant < MONTANT_MINIMUM:
        print(f"  [ERREUR] Le montant minimum est de {MONTANT_MINIMUM:.2f} €.")
        return

    if montant > MONTANT_MAXIMUM:
        print(f"  [ERREUR] Le montant maximum est de {MONTANT_MAXIMUM:.2f} €.")
        return

    # --- Vérification du solde pour un retrait ---
    if type_operation == "retrait":
        if montant > client["solde"]:
            print("  [ERREUR] Solde insuffisant. Opération refusée.")
            return

    # -------------------------------------------------------------------------
    #  ICI SERA INSÉRÉ LE CODE DES ÉVOLUTIONS JIRA-001 ET JIRA-002
    # -------------------------------------------------------------------------

    # --- Application de l'opération ---
    if type_operation == "depot":
        client["solde"] += montant            # += additionne et réaffecte
        client["retraits_consecutifs"] = 0    # Un dépôt remet le compteur à 0
        print(f"\n  ✅ Dépôt de {montant:.2f} € effectué.")

    else:  # retrait
        client["solde"] -= montant            # -= soustrait et réaffecte
        client["retraits_consecutifs"] += 1   # On incrémente le compteur
        print(f"\n  ✅ Retrait de {montant:.2f} € effectué.")

    # Affichage du nouveau solde
    print(f"  Nouveau solde : {client['solde']:.2f} €")

    # Sauvegarde des modifications dans le fichier
    sauvegarder_clients(clients)
    print("  [INFO] Opération enregistrée.")


# -----------------------------------------------------------------------------
# POINT D'ENTRÉE PRINCIPAL
# C'est ici que le programme démarre quand on l'exécute
# -----------------------------------------------------------------------------

def main():
    """
    Fonction principale : orchestre tout le programme.
    Affiche les menus et appelle les fonctions dans le bon ordre.
    """

    print("\n" + "=" * 50)
    print("   G2S— Gestion des Soldes Clients")
    print("   Version 1.0")
    print("=" * 50)

    # Chargement des clients depuis le fichier
    clients = charger_clients()

    # --- Saisie de l'IBAN ---
    print("\n  Veuillez identifier le client.")
    iban = input("  IBAN du client : ").strip()

    if not iban:
        print("  [ERREUR] IBAN non saisi. Programme arrêté.")
        return

    # Recherche du client
    client = trouver_client(clients, iban)

    if client is None:
        print(f"  [ERREUR] Aucun client trouvé pour l'IBAN : {iban}")
        return

    # Vérification si le compte est bloqué
    if client.get("compte_bloque", False):
        print("\n  🔒 Ce compte est verrouillé. Aucune opération n'est possible.")
        print("  Veuillez contacter le superviseur.")
        return

    # Affichage du solde actuel
    afficher_solde(client)

    # Exécution de l'opération
    effectuer_operation(client, clients)

    print("\n" + "=" * 50)
    print("   Fin de session.")
    print("=" * 50 + "\n")


# Ce bloc s'exécute uniquement si on lance ce fichier directement
# (pas si on l'importe dans un autre programme)
if __name__ == "__main__":
    main()
