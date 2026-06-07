import tkinter as tk
import os
import time
import re
import sys
#------------------------
# FONCTIONS DES WIDGETS
#-------------------------
def bouton_quitter():
    sys.exit()
def choix_lettre_valider():
    choix_lettre = entree.get()
    entree.delete(0, tk.END) #efface la zone de saisie après validation
    traiter_lettre(choix_lettre)

fenetre=tk.Tk()
fenetre.title("JEU")
fenetre.geometry("900x500")

#------------------------
#division de l'écran en 2 frames
#-------------------------

left_frame = tk.Frame(fenetre, bg="lightblue")
right_frame= tk.Frame(fenetre, bg ="white")

# pack des frames pour les afficher

left_frame.pack(side="left", fill="both", expand=True)
right_frame.pack(side="right", fill="both",expand=True)

# test des frames
"""
test_gauche=tk.Label(left_frame, text="coucou", font=("Arial,14"))
test_gauche.pack()
test_droite=tk.Label(right_frame, text="c'est moi!", font=("Arial,14"))
test_droite.pack()
"""


#----------------------
# PAGE DE GAUCHE
#----------------------

# création des sous frames
menu_principal_frame = tk.Frame(left_frame, bg="lightblue")
menu_jeu_mot_mystere_frame= tk.Frame(left_frame, bg="lightblue")
jeu_python_frame = tk.Frame(left_frame, bg="lightblue")

#placer les frames au meme endroit pour ne pas avoir de décalage
#les frames sont empilés

for frame in (menu_principal_frame,menu_jeu_mot_mystere_frame,jeu_python_frame):
    frame.place(relwidth=1, relheight=1)

############FONCTION DE NAVIGATION############
def show_frame(frame) :
    frame.tkraise() #tk.raise permet de mettre un frame sur le devant

#############MENU PRINCIPALE def du frame###########
# titre 
tk.Label(menu_principal_frame,
         text="MENU PRINCIPAL\n\n",
         font=("Arial",16),
         bg="lightblue"
).pack(pady=(20,10)) #20 pixels au dessus et 20 en dessous du label

#bouton jouer
btn_jouer=tk.Button (menu_principal_frame,
                    text="Jouer",
                    font=("Arial",14),
                    command=lambda :show_frame(menu_jeu_mot_mystere_frame),
                    ).pack()

btn_quitter=tk.Button (menu_principal_frame,
            text="Quitter",
            font=("Arial",14),
            command=lambda : bouton_quitter(),
            ).pack()
# command=Lamba retarde l'execution de la fonction 
# jusqu'au clic sur le bouton

############## MENU JOUER def du frame

tk.Label(menu_jeu_mot_mystere_frame,
         text="JEUX",
         font=("Arial",16),
         bg="lightblue"
         ).pack(pady=20)
"'"
btn_jeu_mystere=tk.Button(menu_jeu_mot_mystere_frame,
                          text="Le mot mystère",
                          font=("Arial",14),
                          command=lambda : show_frame(jeu_python_frame)
                          ).pack()
############## Jeux mystere Frame  def du frame
tk.Label(jeu_python_frame,
         text="LE JEU DU MOT MYSTERE",
         font=("Arial",16),
         bg="lightblue"

         ).pack(pady=(20,20))

mot_a_trous_label=tk.Label(jeu_python_frame,
                            text="",
                           font=("Consolas", 16),
                           bg="lightblue"
                            )
mot_a_trous_label.pack(pady=(20,10))

nbre_essais_restants_label=tk.Label(jeu_python_frame,
                              text="",
                              font=("Arial",14),
                              bg="lightblue"
                              )
nbre_essais_restants_label.pack(pady=(10,10))

tk.Label(jeu_python_frame,
         text="Saisir une lettre sans accent\n" \
         "le mot entier sans accent\n" \
         "ou le mot entier avec les bons accents",
         font=("Arial",14),
         bg="lightblue"
         ).pack(pady=(10,10))

liste_lettres_essayees_label=tk.Label(jeu_python_frame,
         text="",
         font=("Arial",14),
         bg="lightblue")
liste_lettres_essayees_label.pack(pady=(10,10))

# A aligner label_choix et entry
frame = tk.Frame(jeu_python_frame)
frame.pack(pady=10)

entree = tk.Entry(jeu_python_frame)
entree.pack()

button = tk.Button(jeu_python_frame, text="Valider", command=choix_lettre_valider)
button.pack()

message_label=tk.Label(jeu_python_frame,
                       text="", 
                       font=("Arial",14),
                       bg="lightblue")
message_label.pack(pady=(10,10))
#--------------------------
# DONNEES DU JEU
#--------------------------
mystere = "ab"
chaine_accent="eéèêëaàâäiîïoôöuùûüyÿcç"
liste_lettres_accents=["eéèêë", "aàâä", "iîï","oôö","uùûü","yÿ","cç"]

gagner = False
#longueur du mot 
n= len(mystere)

liste=[]
for lettre in mystere:
    liste.append(lettre)
    
#remplacer les lettres pas des espaces
liste_a_trous= ["?"] * n 

# liste tuples du mot mystère
liste_index_mystere =list(enumerate(mystere))
#print(liste_index)

#liste des mots et des lettres essayés
liste_lettres_essayes =[]


mystere_sans_accent = re.sub(r"[éèêë]", "e", mystere)
mystere_sans_accent = re.sub(r"[àâä]", "a", mystere_sans_accent)
mystere_sans_accent = re.sub(r"[îï]", "i", mystere_sans_accent)
mystere_sans_accent = re.sub(r"[ôö]", "o", mystere_sans_accent)
mystere_sans_accent = re.sub(r"[ùûü]", "u", mystere_sans_accent)
mystere_sans_accent = re.sub(r"[ÿ]", "y", mystere_sans_accent)
mystere_sans_accent = re.sub(r"[ç]", "c", mystere_sans_accent)
caracteres_uniques = set(mystere_sans_accent)
nombre_caracteres_uniques = len(caracteres_uniques)
essai = nombre_caracteres_uniques + 8

#------------------------------
# FONCTIONS DU JEU MOT MYSTERE
#-------------------------------

#############affichage mot à trous ###############

def update_affichage_mot_trous():
     # for lettre in mystere:
    # liste_a_trous.append("?")
    ligne1=""
    for caractere in liste_a_trous:
        ligne1 += f'{caractere} '
    ligne2= "\n"
    trait= "\u203E"+" "
    ligne3=n*trait
    mot_a_trous_label.config(text=f'{ligne1}{ligne2}{ligne3}')

#############affichage nombre d'essais ###############

   
def update_nbre_essai_restants():
    nbre_essais_restants_label.config(text=f"Nombre d'essai restants: {essai}")

#############affichage lettres essayées ###############
def affichage_lettres_essayees(essai,nombre_caracteres_uniques):
     if essai <= nombre_caracteres_uniques + 8 :
            lettres_essayees=f"Lettres qui on été essayées:\n "+", ".join(liste_lettres_essayes)
            return lettres_essayees
     else :
         return ""
def update_liste_lettres_essayees_label():
    liste_lettres_essayees = affichage_lettres_essayees(essai,nombre_caracteres_uniques)
    liste_lettres_essayees_label.config(text=liste_lettres_essayees)

#############affichage messages ###############
def messages(message):
    message_label.config(text=message)


def check_lettre (choix_lettre):
    global essai
    global gagner
    trouve = False
    for index, caractere_mystere in  liste_index_mystere:
        if choix_lettre.lower() in chaine_accent:
            for groupe in liste_lettres_accents:
                if  groupe[0] == choix_lettre.lower() and caractere_mystere.lower() in groupe: 
                    liste_a_trous[index]=caractere_mystere.upper()
                    #print (f"La lettre {caractere_mystere.upper()} est dans le mot\n")
                    trouve = True
                    lettre_sans_accent = groupe[0]
                    
        else :
            if choix_lettre.lower() in caractere_mystere :
                #print(index)
                liste_a_trous[index]=choix_lettre.upper()
                #print (f"La lettre {caracterecaractere_mystere.upper()} est dans le mot\n") 
                trouve = True
                lettre_sans_accent = choix_lettre.upper()
                
    if trouve==True:
        messages(f"La lettre {lettre_sans_accent.upper()} est dans le mot\n")
        liste_lettres_essayes.append(lettre_sans_accent.upper())
        update_affichage_mot_trous()
        update_liste_lettres_essayees_label()

    else :
        messages("Cette lettre n'est pas dans le mot\n")
        liste_lettres_essayes.append(choix_lettre.upper())
        essai = essai-1 
        update_nbre_essai_restants()
        update_liste_lettres_essayees_label()
        
    mot_a_trou= "".join(liste_a_trous)
    if mystere.upper() == mot_a_trou:
        gagner = True
    return gagner   


def traiter_lettre(choix_lettre):
    global essai
    
    gagner = False       
    
    # possibilité de rentrer le mot entier
    if len(choix_lettre)== n :
        if choix_lettre == mystere or choix_lettre==mystere_sans_accent:
            gagner = True
            
        else:
            if not choix_lettre.isalpha():
                messages("Ce n'est pas un mot")
            else:
                essai=essai-1
                update_nbre_essai_restants()
                messages("Ce n'est pas le mot mystère")
                
    #si on entre une lettre
             
    else :

        if not choix_lettre.isalpha() :
            messages("Ce n'est pas un mot ou une lettre\n")
        
        elif choix_lettre in "éèêëàâäîïôöùûüÿç" :
            messages("Tu dois entrer une lettre sans accent")
        
        elif len(choix_lettre)!= 1 or choix_lettre == "" or choix_lettre=="\n":
            messages("Saisir qu'une seule lettre ou le mot en entier\n")
            
            #time.sleep(3)
            #rafraichir_ecran()
            #continue
        
        #time.sleep(3)
        #rafraichir_ecran()
        #continue
                    
        elif choix_lettre.upper() in liste_lettres_essayes :
        
            if len(choix_lettre) ==1:
                messages(f"La lettre {choix_lettre.upper()} a déjà été proposée\n")
            #time.sleep(3)
            #rafraichir_ecran()
            #continue
            
            else :
                messages(f"Le mot {choix_lettre.upper()} a déjà été proposé\n")
                    
        else :
            gagner = check_lettre (choix_lettre)
    

    #remplace dans la liste_a_trou le x initial par la lettre si dans mystere
        
    # chercher pour une lettre
    
    
    if gagner == True :
        messages(f"🎉 Gagné! Le mot à trouver était {mystere.upper()} ")
        return
    if essai == 0 and gagner == False :
        messages(f"💀 Perdu! Le mot à trouver était {mystere.upper()} ")
        return
   

############main##########

def main_jeu():
    update_affichage_mot_trous()
    update_nbre_essai_restants()
    update_liste_lettres_essayees_label()
    #messages(message)
main_jeu()
# fonction pour changer l'affichage du mot à trou dans le label






show_frame(menu_principal_frame)

fenetre.mainloop()

################FRAME JEU MYSTERE##############
"""def gagner():
    f"Gagné! Le mot à trouver était {mystere}"
def mauvais_mot():
    print("Ce n'est pas le mot mystère")
def mauvaise_longueur():
    print("Saisir qu'une seule lettre ou le mot en entier\n")
def entree_not_alpha():
    print ("Ce n'est pas une lettre\n")
def lettre_deja_proposee():
    print (f"La lettre {entree.upper()} a déjà été proposée\n")
def mot_deja_propose():
    print (f"Le mot {entree.upper()} a déjà été proposé\n")"""