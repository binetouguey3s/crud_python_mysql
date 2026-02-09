from pointage import ajouter_apprenant, afficher_apprenants, modifier_presence, supprimer_apprenant 

def menu():
    while True:
        print("\n Gestion du Pointage des Apprenants")
        print("1. Ajouter un apprenant")
        print("2. Afficher tous les apprenants")
        print("3. Modifier la présence d'un apprenant")
        print("4. Supprimer un apprenant")
        print("5. Quitter")

        choix = input("Votre choix : ")

        if choix == "1":
            nom = input("Nom : ")
            prenom = input("Prénom : ")
            id_apprenant = int(input("ID Apprenant : "))
            presence = input("Présence (Oui/Non) : ")
            ajouter_apprenant(nom, prenom, id_apprenant, presence)
        elif choix == "2":
            afficher_apprenants()
        elif choix == "3":
            id_apprenant = int(input("ID Apprenant à modifier : "))
            presence = input("Nouvelle présence (Oui/Non) : ")
            modifier_presence(id_apprenant, presence)
        elif choix == "4":
            id_apprenant = int(input("ID Apprenant à supprimer : "))
            supprimer_apprenant(id_apprenant)
        elif choix == "5":
            print("Au revoir!")
            break
        else:
            print("Choix invalide")
menu()
