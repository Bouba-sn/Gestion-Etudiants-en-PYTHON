etudiants = []

# ------------------------------
# Fonctions utilitaires
# ------------------------------

def trouver_etudiant(matricule):
    for e in etudiants:
        if e["matricule"] == matricule:
            return e
    return None


def calculer_moyenne(notes):
    if len(notes) == 0:
        return None
    return sum(notes) / len(notes)


# ------------------------------
# Fonctions du menu
# ------------------------------

def ajouter_etudiant():
    matricule = input("Matricule : ")

    if trouver_etudiant(matricule) is not None:
        print("Matricule déjà existant")
        return

    nom = input("Nom : ")
    prenom = input("Prénom : ")
    age = int(input("Âge : "))
    filiere = input("Filière : ")

    etudiant = {
        "matricule": matricule,
        "nom": nom,
        "prenom": prenom,
        "age": age,
        "filiere": filiere,
        "notes": []
    }

    etudiants.append(etudiant)
    print("Étudiant ajouté avec succès")


def afficher_etudiants():
    if len(etudiants) == 0:
        print("Aucun étudiant enregistré")
        return

    for e in etudiants:
        moyenne = calculer_moyenne(e["notes"])
        print("-" * 30)
        print("Matricule :", e["matricule"])
        print("Nom :", e["nom"])
        print("Prénom :", e["prenom"])
        print("Âge :", e["age"])
        print("Filière :", e["filiere"])
        print("Notes :", e["notes"])

        if moyenne is not None:
            print("Moyenne :", round(moyenne, 2))
        else:
            print("Moyenne : Aucune note")


def rechercher_etudiant():
    matricule = input("Entrer le matricule : ")
    e = trouver_etudiant(matricule)

    if e is None:
        print(" Étudiant introuvable")
    else:
        print("Matricule :", e["matricule"])
        print("Nom :", e["nom"])
        print("Prénom :", e["prenom"])
        print("Âge :", e["age"])
        print("Filière :", e["filiere"])
        print("Notes :", e["notes"])


def modifier_etudiant():
    matricule = input("Matricule de l'étudiant à modifier : ")
    e = trouver_etudiant(matricule)

    if e is None:
        print("Étudiant introuvable")
        return

    e["nom"] = input("Nouveau nom : ")
    e["prenom"] = input("Nouveau prénom : ")
    e["age"] = int(input("Nouvel âge : "))
    e["filiere"] = input("Nouvelle filière : ")

    print("Informations modifiées")


def supprimer_etudiant():
    matricule = input("Matricule à supprimer : ")
    e = trouver_etudiant(matricule)

    if e is None:
        print("Étudiant introuvable")
        return

    etudiants.remove(e)
    print("Étudiant supprimé")


def ajouter_note():
    matricule = input("Matricule : ")
    e = trouver_etudiant(matricule)

    if e is None:
        print("Étudiant introuvable")
        return

    note = float(input("Entrer la note (0 à 20) : "))

    if 0 <= note <= 20:
        e["notes"].append(note)
        print("Note ajoutée")
    else:
        print("Note invalide")


def moyenne_etudiant():
    matricule = input("Matricule : ")
    e = trouver_etudiant(matricule)

    if e is None:
        print("Étudiant introuvable")
        return

    moyenne = calculer_moyenne(e["notes"])

    if moyenne is None:
        print("Aucune note")
    else:
        print("Moyenne :", round(moyenne, 2))

        if moyenne >= 16:
            print("Mention : Très Bien")
        elif moyenne >= 14:
            print("Mention : Bien")
        elif moyenne >= 12:
            print("Mention : Assez Bien")
        elif moyenne >= 10:
            print("Mention : Passable")
        else:
            print("Mention : Ajourné")


def admis_ajournes():
    for e in etudiants:
        moyenne = calculer_moyenne(e["notes"])

        if moyenne is not None:
            if moyenne >= 10:
                print(e["nom"], e["prenom"], "Admis")
            else:
                print(e["nom"], e["prenom"], "Ajourné")


def statistiques():
    if len(etudiants) == 0:
        print("Aucune statistique disponible")
        return

    moyennes = []

    for e in etudiants:
        m = calculer_moyenne(e["notes"])
        if m is not None:
            moyennes.append(m)

    if len(moyennes) == 0:
        print("Aucune note enregistrée")
        return

    print("Nombre d'étudiants :", len(etudiants))
    print("Moyenne générale :", round(sum(moyennes) / len(moyennes), 2))
    print("Meilleure moyenne :", round(max(moyennes), 2))
    print("Plus mauvaise moyenne :", round(min(moyennes), 2))


# ------------------------------
# Programme principal
# ------------------------------

while True:
    print("\n===== MENU =====")
    print("1. Ajouter un étudiant")
    print("2. Afficher les étudiants")
    print("3. Rechercher un étudiant")
    print("4. Modifier un étudiant")
    print("5. Supprimer un étudiant")
    print("6. Ajouter une note")
    print("7. Moyenne d'un étudiant")
    print("8. Admis / Ajournés")
    print("9. Statistiques")
    print("0. Quitter")

    choix = input("Votre choix : ")

    if choix == "1":
        ajouter_etudiant()
    elif choix == "2":
        afficher_etudiants()
    elif choix == "3":
        rechercher_etudiant()
    elif choix == "4":
        modifier_etudiant()
    elif choix == "5":
        supprimer_etudiant()
    elif choix == "6":
        ajouter_note()
    elif choix == "7":
        moyenne_etudiant()
    elif choix == "8":
        admis_ajournes()
    elif choix == "9":
        statistiques()
    elif choix == "0":
        print("Au revoir")
        break
    else:
        print("Choix invalide")
