import tkinter as tk
import sys
import jeu
# on crée un objet de class Jeu qui est dans le fichier jeu.py
nouveau_jeu =jeu.Jeu()
#nombre_caracteres_uniques,_=jeu.calcul_du_nombre_caracteres_uniques()
#------------------------
# FONCTIONS DES WIDGETS
#-------------------------
def lancer_jeu():
    #on crée une variable globale sinon la variable n'est definie que dans
    # la fonction et est locale donc inutilisable dans les autres fonctions
    global nouveau_jeu

    nouveau_jeu = jeu.Jeu()
    clr_jeux_python_frame()    
    show_frame(jeu_python_frame)
    
    mot=nouveau_jeu.mot_trous_a_afficher()
    mot_a_trous_label.config(text=mot)
    
    nbre_essais_restants_label.config(text=f"Nombre d'essais restants: {nouveau_jeu.essai}")


def bouton_quitter():
    sys.exit()


def update_mot_a_trous ():
    mot_a_trous=nouveau_jeu.mot_trous_a_afficher()
    mot_a_trous_label.config(text=mot_a_trous)
    
def choix_lettre_valider():
    # 1. récupère la saisie
    choix_lettre = entree.get()
    entree.delete(0, tk.END) #efface la zone de saisie après validation
    # 2. le jeu traite la lettre
    resultat=nouveau_jeu.traiter_lettre(choix_lettre)
    # 3. on met à jour tous les widgets avec le résultat
    update_mot_a_trous()
    update_nbre_essai_restants(resultat,choix_lettre)
    update_liste_lettres_essayees_label(resultat,choix_lettre)
    messages(None, resultat)
    if resultat["gagner"] or resultat["essais"] <= 0:
        afficher_gagne_perdu(resultat)

def update_nbre_essai_restants(resultat,choix_lettre):
    resultat=nouveau_jeu.traiter_lettre(choix_lettre)
    nbre_essais_restants_label.config(text=f"Nombre d'essai restants: {resultat['essais']}")
    
def messages(message,resultat):
    message_label.config(text=resultat['messages'])
    
def update_liste_lettres_essayees_label(resultat, choix_lettre):
    resultat=nouveau_jeu.traiter_lettre(choix_lettre)
    message_lettres_essayees =nouveau_jeu.affichage_lettres_essayees()
    liste_lettres_essayees_label.config(text=message_lettres_essayees)

def clr_jeux_python_frame():
    mot_a_trous_label.config(text="")
    nbre_essais_restants_label.config(text="")
    liste_lettres_essayees_label.config(text="")
    message_label.config(text="")


# ========================
# FENÊTRE PRINCIPALE
# ========================

fenetre=tk.Tk()
fenetre.title("JEU")
fenetre.geometry("900x600")

# ===========================
# DIVISION ÉCRAN en 2 FRAMES
# ===========================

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
gagne_perdu_frame = tk.Frame(left_frame, bg="lightblue")
#placer les frames au meme endroit pour ne pas avoir de décalage
#les frames sont empilés

for frame in (menu_principal_frame,menu_jeu_mot_mystere_frame,jeu_python_frame,gagne_perdu_frame):
    frame.place(relwidth=1, relheight=1)

# ========================
# FONCTION DE NAVIGATION
# ========================
def show_frame(frame) :
    frame.tkraise() #tk.raise permet de mettre un frame sur le devant

# ========================
# WIDGETS - MENU PRINCIPAL
# ========================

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
            )
# command=Lamba retarde l'execution de la fonction 
# jusqu'au clic sur le bouton

############## MENU JOUER def du frame

tk.Label(menu_jeu_mot_mystere_frame,
         text="JEUX",
         font=("Arial",16),
         bg="lightblue"
         ).pack(pady=20)

btn_jeu_mystere=tk.Button(menu_jeu_mot_mystere_frame,
                          text="Le mot mystère",
                          font=("Arial",14),
                          command=lancer_jeu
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
#frame = tk.Frame(jeu_python_frame)
#frame.pack(pady=10)

entree = tk.Entry(jeu_python_frame)
entree.pack()

button = tk.Button(jeu_python_frame,
                   text="Valider",
                   font=("Arial",12),
                   command=choix_lettre_valider)
button.pack()

message_label=tk.Label(jeu_python_frame,
                       text="", 
                       font=("Arial",14),
                       bg="lightblue")
message_label.pack(pady=(10,10))

btn_retour_menu_principal=tk.Button(jeu_python_frame,
                          text="Menu Principal",
                          font=("Arial",12),
                          command=lambda : show_frame(menu_principal_frame)
                          ).pack()

btn_rejouer=tk.Button(jeu_python_frame,
                          text="Rejouer",
                          font=("Arial",12),
                          command=lancer_jeu

                          ).pack()
########## gagné perdu frame###########""
def afficher_gagne_perdu(resultat):

    show_frame(gagne_perdu_frame)  
    gagne_perdu_label.config(text=resultat["messages"])

gagne_perdu_label=tk.Label(gagne_perdu_frame,
                            text="",
                            font=("Arial",16),
                            bg="lightblue"
                            )
gagne_perdu_label.pack(pady=(20,20))

btn_retour_menu_principal_2=tk.Button(gagne_perdu_frame,
                          text="Menu Principal",
                          font=("Arial",12),
                          command=lambda : show_frame(menu_principal_frame)
                          ).pack()

btn_rejouer2=tk.Button(gagne_perdu_frame,
                          text="Rejouer",
                          font=("Arial",12),
                          command=lancer_jeu

                          ).pack()

if __name__ == "__main__":

    show_frame(menu_principal_frame)
    
    
    fenetre.mainloop()