
import os
import time
import re
import sys

# FONCTION RAFFRAICHIR L'ECRAN AVEC ASCII
def rafraichir_ecran():

    print("\033c", end="")
    #print("\033[H", end="")
    #print("\033[J", end="")

    sys.stdout.flush()
    titre ="jeu du mot mystère"
    print(titre.upper())
    print()

def affichage_mot_trous(mystere,liste_a_trous,n) :
    #for lettre in mystere:
    #   liste_a_trous.append("?")
    ligne1=""
    for caractere in liste_a_trous:
        ligne1 += f'{caractere} '
        
    ligne2= "\n"
    trait= "\u203E"+" "
    ligne3=n*trait

    return ligne1+ligne2+ligne3

#FONCTION MENU PRINCIPAL
def menu_principal():
    
    while True :
        rafraichir_ecran()
        print ("MENU PRINCIPAL")
        print()
        print()
        print("1- Jouer au mot mystère")
        #print ("2 - Dictée de mot)
        print("3- Quitter")
        print()
        choix= input("Quel est ton choix? " )
        if choix == "1":
            menu_jouer()
        elif choix == "3":
            rafraichir_ecran()
            print("Au revoir !")
            sys.exit()
    
# FONCTION  MENU JOUER
def menu_jouer():

    rafraichir_ecran()
    print ("1- Les mots invariables")
    print ("2- Les mots de CP")
    print ("3- Les mots de CE1")
    print ("4- Les mots de CE2")
    print ("5- Les mots de CM1")
    print ("6- Les mots de CM2")
    print ("7- retour au menu principal")
    print()
    choix = input ("Quel est ton choix? ")
    if choix == "1":
        les_mots_invariables()
    elif choix=="7":
        menu_principal()

#fonction les mots invariables
def les_mots_invariables():

    rafraichir_ecran()
    print ("1- Les règles")
    print ("2- Niveau facile")
    print ("3- Niveau expert")
    print ("4- retour au menu principal")
    print ()
    choix= input("Quel est ton choix? ")
    if choix == "2":
        mot_mystere_facile()
    elif choix=="4":
        menu_principal()

        
# fonction les règles
# fonction niveau facile
def mot_mystere_facile():

    mystere = "évènement" 
    rafraichir_ecran()

    #mettre le mot dans une liste et réécrire le mot
    liste=[]
    for lettre in mystere:
        liste.append(lettre)
    #print (liste)
    
    #longueur du mot 
    n= len(mystere)
    #print(n)

    #compter le nombre de lettre du mot qui ne se répètent pas
    #pour fixer le nombre d'essais

    mystere_sans_accent = re.sub(r"[éèêë]", "e", mystere)
    mystere_sans_accent = re.sub(r"[àâä]", "a", mystere_sans_accent)
    mystere_sans_accent = re.sub(r"[îï]", "i", mystere_sans_accent)
    mystere_sans_accent = re.sub(r"[ôö]", "o", mystere_sans_accent)
    mystere_sans_accent = re.sub(r"[ùûü]", "u", mystere_sans_accent)
    mystere_sans_accent = re.sub(r"[ÿ]", "y", mystere_sans_accent)
    mystere_sans_accent = re.sub(r"[ç]", "c", mystere_sans_accent)
    caracteres_uniques = set(mystere_sans_accent)

    #print(caracteres_uniques)
    nombre_caracteres_uniques = len(caracteres_uniques)
    essai = nombre_caracteres_uniques + 8

    #remplacer les lettres pas des espaces
    liste_a_trous= ["?"] * n
    
    
    #affichage_mot_trous(mystere,liste_a_trous,n)

    
    # liste tuples du mot mystère
    liste_index_mystere =list(enumerate(mystere))
    #print(liste_index)

    #liste des mots et des lettres essayés
    liste_lettres_essayes =[]

    gagner = False

    while essai > 0 :
        affichage = affichage_mot_trous(mystere,liste_a_trous,n)
        print(affichage)
        print("\r")     
        print(f"Nombre d'essais restants: {essai}")
        print()
        if essai <= nombre_caracteres_uniques + 8 :
            print ("Lettres qui on été essayées: "+", ".join(liste_lettres_essayes))
        
        # choix d'une lettre

        entree = input("Saisir qu'une seule lettre sans accent\nou le mot en entier avec les bons accents ou sans aucun accent: \n\n")
        
        


        #NIVEAU FACILE
                
       # possibilité de rentrer le mot entier

        if len(entree)== n :
            if entree == mystere or entree==mystere_sans_accent:
                gagner = True
                #print(f"Gagné! Le mot à trouver était {mystere} ") 
                break
            else:
                essai=essai-1
                print("Ce n'est pas le mot mystère")
                
        #si on entre une lettre
        else :          
            if len(entree)!= 1 or entree == "":
                
                print("Saisir qu'une seule lettre ou le mot en entier\n")
                time.sleep(3)
                rafraichir_ecran()
                continue
            
            elif not entree.isalpha() :
                
                print ("Ce n'est pas une lettre\n")
                time.sleep(3)
                rafraichir_ecran()
                continue
            elif entree in "éèêëàâäîïôöùûüÿç" :
                print("Tu dois entrer une lettre sans accent")
                time.sleep(3)
                rafraichir_ecran()   
                continue         
                            
            elif entree.upper() in liste_lettres_essayes :
                
                if len(entree) ==1:
                    print (f"La lettre {entree.upper()} a déjà été proposée\n")
                    time.sleep(3)
                    rafraichir_ecran()
                    continue
                    
                else :
                     print (f"Le mot {entree.upper()} a déjà été proposé\n")
                     
                
                """"
                elif lettre.lower() in caracteres_uniques:
                        print (f"La lettre {entree.upper()} est dans le mot\n")
                    
                
                else :
                    print("cette lettre n'est pas dans le mot\n")
                    essai = essai-1
                """
            else :
                pass
        
        #remplace dans la liste_a_trou le x initial par la lettre si dans mystere
        
        # chercher pour une lettre
        
            chaine_accent="eéèêëaàâäiîïoôöuùûüyÿcç"
            liste_lettres_accents=["eéèêë", "aàâä", "iîï","oôö","uùûü","yÿ","cç"]
            trouve=False
            for index, caractere_mystere in  liste_index_mystere:
                if entree.lower() in chaine_accent:
                    for groupe in liste_lettres_accents:
                       if  groupe[0] == entree.lower() and caractere_mystere.lower() in groupe: 
                            liste_a_trous[index]=caractere_mystere.upper()
                            #print (f"La lettre {caractere_mystere.upper()} est dans le mot\n")
                            trouve = True
                            lettre_sans_accent = groupe[0]
                else :
                    if entree.lower() in caractere_mystere :
                        #print(index)
                        liste_a_trous[index]=entree.upper()
                        #print (f"La lettre {caracterecaractere_mystere.upper()} est dans le mot\n") 
                        trouve = True
                        lettre_sans_accent = entree.upper()
            if trouve==True:
                print (f"La lettre {lettre_sans_accent.upper()} est dans le mot\n")
                liste_lettres_essayes.append(lettre_sans_accent.upper())
                
            else :
                print("Cette lettre n'est pas dans le mot\n")
                liste_lettres_essayes.append(entree.upper())
                essai = essai-1 
        time.sleep(3)
        rafraichir_ecran()     
        #affiche la liste des lettres de liste à trous
        """for caractere_trou in liste_a_trous : 
            print (f'{caractere_trou} ',end="")
        print("\r")
        trait= "\u203E"+" "
        print (n*trait)
        #print (liste_a_trous)"""
        #affichage_mot_trous(mystere,liste_a_trous,n)
        
        mot_a_trou= "".join(liste_a_trous)
        #print(mot_a_trou)
        if mystere.upper() == mot_a_trou:
            gagner = True
            #print(f"Gagné! Le mot à trouver était {mot_a_trou} ")
            break
    
    if gagner == True :
        print(f"Gagné! Le mot à trouver était {mystere.upper()} ")
        print()
        time.sleep(3)
    else :
        print(f"Perdu! Le mot à trouver était {mystere.upper()} ")
        print()
        time.sleep(3)
# fonction niveau expert

# FONCTION MAIN
def main():

    rafraichir_ecran()

    menu_principal()
    

main ()