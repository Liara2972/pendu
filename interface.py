import tkinter as tk
from PIL import Image, ImageTk
import os
import sys
import jeu
import random
# on crée un objet (nouvelle partie) de class Jeu qui est dans le fichier jeu.py
# nouveau_jeu =jeu.Jeu()
#nombre_caracteres_uniques,_=jeu.calcul_du_nombre_caracteres_uniques()
class Fenetre1:
    def __init__(self):

        self.nouveau_jeu =jeu.Jeu()
        # ========================
        # FENÊTRE PRINCIPALE
        # ========================

        self.fenetre=tk.Tk()
        self.fenetre.title("JEU")
        self.fenetre.geometry("900x600")

        # ===========================
        # DIVISION ÉCRAN en 2 FRAMES
        # ===========================

        self.left_frame = tk.Frame(self.fenetre, bg="lightblue")
        self.right_frame= tk.Frame(self.fenetre, bg ="white")
        # pack des frames pour les afficher

        self.left_frame.pack(side="left", fill="both", expand=True)
        self.right_frame.pack(side="right", fill="both",expand=True)

        #----------------------
        # PAGE DE GAUCHE
        #----------------------

        # création des sous frames
        self.menu_principal_frame = tk.Frame(self.left_frame, bg="lightblue")
        self.menu_jeu_mot_mystere_frame= tk.Frame(self.left_frame, bg="lightblue")
        self.jeu_python_frame = tk.Frame(self.left_frame, bg="lightblue")
        self.gagne_perdu_frame = tk.Frame(self.left_frame, bg="lightblue")
                
        #les frames sont empilés
        for frame in (self.menu_principal_frame,self.menu_jeu_mot_mystere_frame,self.jeu_python_frame,self.gagne_perdu_frame):
            frame.place(relwidth=1, relheight=1)
        
       
        ######### MENU PRINCIPAL FRAME #########
        
        tk.Label(self.menu_principal_frame,
                text="MENU PRINCIPAL\n\n",
                font=("Arial",16),
                bg="lightblue"
        ).pack(pady=(20,10)) #20 pixels au dessus et 20 en dessous du label

      
        btn_jouer=tk.Button (self.menu_principal_frame,
                            text="Jouer",
                            font=("Arial",14),
                            command=lambda :self.show_frame(self.menu_jeu_mot_mystere_frame),
                            )
        btn_jouer.pack()

        btn_quitter=tk.Button (self.menu_principal_frame,
                    text="Quitter",
                    font=("Arial",14),
                    command=lambda : self.bouton_quitter(),
                    )
        btn_quitter.pack()
        # command=Lamba retarde l'execution de la fonction 
        # jusqu'au clic sur le bouton

        ############## MENU JOUER FRAME ###############

        tk.Label(self.menu_jeu_mot_mystere_frame,
                text="JEUX",
                font=("Arial",16),
                bg="lightblue"
                ).pack(pady=20)

        btn_jeu_mystere=tk.Button(self.menu_jeu_mot_mystere_frame,
                                text="Le mot mystère",
                                font=("Arial",14),
                                command=self.lancer_jeu
                                )
        btn_jeu_mystere.pack()

        ####### JEU MYSTERE FRAME ##########
        tk.Label(self.jeu_python_frame,
                text="LE JEU DU MOT MYSTERE",
                font=("Arial",16),
                bg="lightblue"
                ).pack(pady=(20,20))

        self.mot_a_trous_label=tk.Label(self.jeu_python_frame,
                                    text="",
                                font=("Consolas", 16),
                                bg="lightblue"
                                    )
        self.mot_a_trous_label.pack(pady=(20,10))

        self.nbre_essais_restants_label=tk.Label(self.jeu_python_frame,
                                    text="",
                                    font=("Arial",14),
                                    bg="lightblue"
                                    )
        self.nbre_essais_restants_label.pack(pady=(10,10))

        tk.Label(self.jeu_python_frame,
                text="Saisir une lettre sans accent\n" \
                "le mot entier sans accent\n" \
                "ou le mot entier avec les bons accents",
                font=("Arial",14),
                bg="lightblue"
                ).pack(pady=(10,10))

        self.liste_lettres_essayees_label=tk.Label(self.jeu_python_frame,
                text="",
                font=("Arial",14),
                bg="lightblue")
        self.liste_lettres_essayees_label.pack(pady=(10,10))
        self.entree = tk.Entry(self.jeu_python_frame)
        self.entree.bind('<Return>',self.return_pressed)
        self.entree.pack()

        button = tk.Button(self.jeu_python_frame,
                        text="Valider",
                        font=("Arial",12),
                        command=self.choix_lettre_valider)
        button.pack()

        self.message_label=tk.Label(self.jeu_python_frame,
                            text="", 
                            font=("Arial",14),
                            bg="lightblue")
        self.message_label.pack(pady=(10,10))

        btn_retour_menu_principal=tk.Button(self.jeu_python_frame,
                                text="Menu Principal",
                                font=("Arial",12),
                                command=lambda : self.show_frame(self.menu_principal_frame)
                                )
        btn_retour_menu_principal.pack()

        btn_rejouer=tk.Button(self.jeu_python_frame,
                                text="Rejouer",
                                font=("Arial",12),
                                command=self.lancer_jeu
                                )
        btn_rejouer.pack()
        
        ######### GAGNE PERDU FRAME ###########""

        self.gagne_perdu_label=tk.Label(self.gagne_perdu_frame,
                                    text="",
                                    font=("Arial",16),
                                    bg="lightblue"
                                    )
        self.gagne_perdu_label.pack(pady=(20,20))

        btn_retour_menu_principal_2=tk.Button(self.gagne_perdu_frame,
                                text="Menu Principal",
                                font=("Arial",12),
                                command=lambda : self.show_frame(self.menu_principal_frame)
                                )
        btn_retour_menu_principal_2.pack()

        btn_rejouer2=tk.Button(self.gagne_perdu_frame,
                                text="Rejouer",
                                font=("Arial",12),
                                command=self.lancer_jeu
                                )
    
        btn_rejouer2.pack()

    #----------------------
    # PAGE DE DROITE
    #----------------------
        # création du sous frame à droite
        self.image_right = tk.Frame(self.right_frame, background="pink")
        #les frames sont empilés
        self.image_right.place(relwidth=1, relheight=1) 

        liste_images=liste_images=["git_pendu/image.jpg","git_pendu/image2.jpg","git_pendu/image3.png"]
        image=random.choice(liste_images)
        #ouvrir image ave PIL
        self.image_pil=Image.open(image)
        #largeur fixe de l'image
        self.image_fixe_largeur = 400
        self.ratio= self.image_pil.height / self.image_pil.width
        #hauteur gardant le ratio hauteur largeur
        self.image_fixe_hauteur = int(self.image_fixe_largeur*self.ratio)

        #redimentionnement de l'image avec ratio
        self.image_pil_resized=self.image_pil.resize((self.image_fixe_largeur,self.image_fixe_hauteur))
    # tkinter ne sait pas utiliser les image de pillow
    # PhotoImage crée un objet que tkinter comprend
        self.image_photoimage=ImageTk.PhotoImage(self.image_pil_resized)
    # Afficher l'image
        self.image_label=tk.Label(self.image_right,image= self.image_photoimage,background="pink")
        self.image_label.pack(fill="both",expand=True)
        #permet de se lancer une fois toutes les 100 ms afin d'éviter les actions en boucle
        self.fenetre.after(100, self.fenetre.bind, "<Configure>", self.agrandir_image)
        #self.fenetre.bind("<Configure>",self.agrandir_image)



    def agrandir_image (self,evenement):
        #evenement est un OBJET
        largeur = evenement.width
        hauteur = evenement.height

        #ratio image/fenêtre 
        ratio_fenetre_image_width = float(self.image_fixe_largeur/largeur)
        ratio_fenetre_image_height = float(self.image_fixe_hauteur/hauteur)
        if ratio_fenetre_image_height>=ratio_fenetre_image_width :
            self.image_largeur = int(ratio_fenetre_image_height*self.image_pil.width)
            self.image_hauteur = int(ratio_fenetre_image_height*self.image_fixe_hauteur)
        else :
            self.image_largeur = int(ratio_fenetre_image_width*self.image_pil.width)
            self.image_hauteur = int(ratio_fenetre_image_width*self.image_fixe_hauteur)

        self.image_pil_red=self.image_pil.resize((self.image_largeur,self.image_hauteur))
        self.image_photoimage=ImageTk.PhotoImage(self.image_pil_resized)
        # Afficher l'image
        self.image_label=tk.Label(self.image_right,image= self.image_photoimage,background="pink")
        self.image_label.pack(fill="both",expand=True)
        
        """ 
        self.image_pil.red=self.image_pil_resized.resize((self.image_largeur,self.image_hauteur))

        image_red_photoimage=ImageTk.PhotoImage(self.image_pil.red)
        self.image_label.config(image=image_red_photoimage)
        # éviter que l'image soit supprimée
        self.image_label.image = image_red_photoimage  """
        

    """ # création du sous frame à droite
        self.image_right = tk.Frame(self.right_frame, background="pink")
    #les frames sont empilés
        self.image_right.place(relwidth=1, relheight=1) 

        liste_images=["git_pendu/image.jpg","git_pendu/image2.jpg","git_pendu\image3.png"]
        image=random.choice(liste_images)
    # utilisation du module pillow pour charger l'image
        #cwd = os.getcwd()
        #image_path = cwd + "\\git_pendu\\image.jpg"
        self.image_pil=Image.open(image)

        self.image_pil=self.image_pil.resize((350,350))
    # tkinter ne sait pas utiliser les image de pillow
    # PhotoImage crée un objet que tkinter comprend
        self.image_photoimage=ImageTk.PhotoImage(self.image_pil)
    # Afficher l'image
        self.image_label=tk.Label(self.image_right,image= self.image_photoimage,background="pink")
        self.image_label.pack(fill="both",expand=True)

        self.fenetre.bind("<Configure>",self.agrandir_image)


    def agrandir_image (self,evenement):
        #evenement est un OBJET
        largeur = evenement.width
        hauteur = evenement.width
        image_red_pil=self.image_pil.resize((largeur,hauteur))
        image_red_photoimage=ImageTk.PhotoImage(image_red_pil)
        self.image_label.config(image=image_red_photoimage)
        # éviter que l'image soit supprimée
        self.image_label.image = image_red_photoimage   """

    #########################
    #METHODES PAGE DE GAUCHE
    #########################
    
    def bouton_quitter(self):
        sys.exit()

    def return_pressed(self,event):
        self.choix_lettre_valider()

    def update_mot_a_trous (self):
        mot_a_trous=self.nouveau_jeu.mot_trous_a_afficher()
        self.mot_a_trous_label.config(text=mot_a_trous)
        
    def choix_lettre_valider(self):
        # 1. récupère la saisie
        choix_lettre = self.entree.get()
        self.entree.delete(0, tk.END) #efface la zone de saisie après validation
        # 2. le jeu traite la lettre
        resultat=self.nouveau_jeu.traiter_lettre(choix_lettre)
        # 3. on met à jour tous les widgets avec le résultat
        self.update_mot_a_trous()
        self.update_nbre_essai_restants(resultat)
        self.update_liste_lettres_essayees_label()
        self.messages(resultat)
        if resultat["gagner"] or resultat["essais"] <= 0:
            self.afficher_gagne_perdu(resultat)

    def update_nbre_essai_restants(self,resultat):
        #resultat=self.nouveau_jeu.traiter_lettre(choix_lettre)
        self.nbre_essais_restants_label.config(text=f"Nombre d'essai restants: {resultat['essais']}")
        
    
    def messages(self,resultat):
       self.message_label.config(text=resultat['messages']) 
    
    def update_liste_lettres_essayees_label(self):
        #resultat=self.nouveau_jeu.traiter_lettre(choix_lettre)
        self.message_lettres_essayees =self.nouveau_jeu.affichage_lettres_essayees()
        self.liste_lettres_essayees_label.config(text=self.message_lettres_essayees)
    
    # ========================
    # FONCTION DE NAVIGATION
    # ========================
    def show_frame(self,frame) :
        frame.tkraise() #tk.raise permet de mettre un frame sur le devant
    
    def clr_jeux_python_frame(self):
        self.mot_a_trous_label.config(text="")
        self.nbre_essais_restants_label.config(text="")
        self.liste_lettres_essayees_label.config(text="")
        self.message_label.config(text="")

    def lancer_jeu(self):
        
        self.nouveau_jeu = jeu.Jeu()
        self.clr_jeux_python_frame()    
        self.show_frame(self.jeu_python_frame)
        
        mot=self.nouveau_jeu.mot_trous_a_afficher()
        self.mot_a_trous_label.config(text=mot)

        essais_restants,_=self.nouveau_jeu.calcul_nombre_essai()
        self.nbre_essais_restants_label.config(text=f"Nombre d'essais restants: {essais_restants}")

    
    def afficher_gagne_perdu(self,resultat):

        self.show_frame(self.gagne_perdu_frame)  
        self.gagne_perdu_label.config(text=resultat["messages"])

        

if __name__ == "__main__":

    # pour tester interface.py tout seul
    fenetre1= Fenetre1()
    fenetre1.show_frame(fenetre1.menu_principal_frame)
    fenetre1.fenetre.mainloop()