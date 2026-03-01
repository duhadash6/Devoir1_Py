#exercice 1 
print("=" * 40)
print("        EXERCICE I : Contrôle d'âge")
print("=" * 40)

age = int(input("Veuillez saisir votre âge : "))

if age >= 0 and age <= 12:
    print("Vous êtes un enfant (0-12 ans).")
elif age <= 17:
    print("Vous êtes un adolescent (13-17 ans).")
elif age <= 64:
    print("Vous êtes un adulte (18-64 ans).")
else:
    print("Vous êtes un senior (65 ans et plus).")

# EX 2 : Carnet d'adresses


print("\n" + "=" * 40)
print("     EXERCICE II : Carnet d'adresses")
print("=" * 40)

contacts = []

while True:
    print("\n--- Menu ---")
    print("1. Ajouter un contact")
    print("2. Afficher tous les contacts")
    print("3. Quitter")

    choix = input("Votre choix : ")

    if choix == "1":
        nom = input("Entrez le nom du contact : ")
        contacts.append(nom)
        print(f"Contact '{nom}' ajouté avec succès.")
    elif choix == "2":
        if len(contacts) == 0:
            print("Le carnet d'adresses est vide.")
        else:
            print("\nListe des contacts :")
            for index, contact in enumerate(contacts, start=1):
                print(f"{index}. {contact}")
    elif choix == "3":
        print("Au revoir !")
        break
    else:
        print("Choix invalide. Veuillez entrer 1, 2 ou 3.")

# EXe 3 : Vérification du mot de passe


print("\n" + "=" * 40)
print("   EXe 3 : Mot de passe")
print("=" * 40)

MOT_DE_PASSE_CORRECT = "python123"

mot_de_passe = input("Entrez le mot de passe : ")

while mot_de_passe != MOT_DE_PASSE_CORRECT:
    print("Mot de passe incorrect. Veuillez réessayer.")
    mot_de_passe = input("Entrez le mot de passe : ")

print("Mdp  correct ! Accès donne.")



# EXE 4 : Calculatrice

print("\n" + "=" * 40)
print("      EXe 4 : Calculatrice")
print("=" * 40)

nombre1 = float(input("Entrez le 1er nombre : "))
nombre2 = float(input("Entrez le deuxième nombre : "))

print("\nChoisissez une opération :")
print("1 : Addition")
print("2 : Soustraction")
print("3 : Multiplication")
print("4 : Division")

operation = input("Votre choix : ")

if operation == "1":
    resultat = nombre1 + nombre2
    print(f"Résultat : {nombre1} + {nombre2} = {resultat}")
elif operation == "2":
    resultat = nombre1 - nombre2
    print(f"Résultat : {nombre1} - {nombre2} = {resultat}")
elif operation == "3":
    resultat = nombre1 * nombre2
    print(f"Résultat : {nombre1} × {nombre2} = {resultat}")
elif operation == "4":
    if nombre2 == 0:
        print("Erreur : La division par zéro est impossible !")
    else:
        resultat = nombre1 / nombre2
        print(f"Résultat : {nombre1} ÷ {nombre2} = {resultat}")
else:
    print("Opération invalide. Veuillez choisir entre 1 et 4.")
