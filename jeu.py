import re
import random

# ICI LA CLASSE permet de créer une partie pour le jeu 
#jeu1=Jeu()
#jeu2=Jeu()

class Jeu :

    ####données qui ne changent pas

    liste_mot = ["bateau", "évènement", "cahier", "bonheur","château", "volcan", "mystère", "guitare", "ballon", "crocodile", "aventure", "pirate", "galaxie", "fromage", "parapluie", "ordinateur", "sirène", "montagne", "chocolat", "licorne", "jardin", "pirate", "tempête", "désert" ]
    chaine_accent="eéèêëaàâäiîïoôöuùûüyÿcç"
    liste_lettres_accents=["eéèêë", "aàâä", "iîï","oôö","uùûü","yÿ","cç"]
       
    
    #données qui peuvent changer
    def __init__(self):
        #mot à trouver
        self.mystere = random.choice(Jeu.liste_mot) # liste_mot est une variable de la
        #lognueur du mot à trouver                                            # on l'appelle avecJeu.
        self.n= len(self.mystere)
             
        # liste des caractères composant le mot à tous
        self.liste_a_trous= ["?"] * self.n
        #liste de tuple (index,lettre) du mot mystère à trouver
        self.liste_index_mystere =list(enumerate(self.mystere))
        #listes des lettres déjà essayées
        self.liste_lettres_essayes =[]
        #nombre d'essais restants
        self.essai = self.calcul_nombre_essai()
    
    def calcul_nombre_essai(self) :
        self.essai,_ = self.calcul_du_nombre_caracteres_uniques()
        # essai : nombre d'essais restants
        # essai_max : nombre d'essais au début du jeu
        if self.essai >= 8 :
            self.essai = 13
            self.essai_max=13
        else:
            self.essai += 8
            self.essai_max =self.essai+8
        return self.essai, self.essai_max
        
    
    def calcul_du_nombre_caracteres_uniques(self):

        mystere_sans_accent = re.sub(r"[éèêë]", "e", self.mystere)
        mystere_sans_accent = re.sub(r"[àâä]", "a", mystere_sans_accent)
        mystere_sans_accent = re.sub(r"[îï]", "i", mystere_sans_accent)
        mystere_sans_accent = re.sub(r"[ôö]", "o", mystere_sans_accent)
        mystere_sans_accent = re.sub(r"[ùûü]", "u", mystere_sans_accent)
        mystere_sans_accent = re.sub(r"[ÿ]", "y", mystere_sans_accent)
        mystere_sans_accent = re.sub(r"[ç]", "c", mystere_sans_accent)
        caracteres_uniques = set(mystere_sans_accent)
        nombre_caracteres_uniques = len(caracteres_uniques)
        
        return nombre_caracteres_uniques,mystere_sans_accent
       

    def mot_trous_a_afficher(self):
            
        ligne1=""
        for caractere in self.liste_a_trous:
            ligne1 += f'{caractere} '
        ligne2= "\n"
        trait= "\u203E"+" "
        ligne3=self.n*trait
        mot_a_trou_aff=ligne1+ligne2+ligne3
        return mot_a_trou_aff

    def check_lettre (self,choix_lettre):
        
        trouve = False
        lettre_sans_accent = None
        for index, caractere_mystere in  self.liste_index_mystere:
            if choix_lettre.lower() in Jeu.chaine_accent:
                for groupe in Jeu.liste_lettres_accents:
                    if  groupe[0] == choix_lettre.lower() and caractere_mystere.lower() in groupe: 
                        self.liste_a_trous[index]=caractere_mystere.upper()
                        #print (f"La lettre {caractere_mystere.upper()} est dans le mot\n")
                        trouve = True
                        lettre_sans_accent = groupe[0]
                
            else :
                if choix_lettre.lower() in caractere_mystere :
                    
                    self.liste_a_trous[index]=choix_lettre.upper()
                    trouve = True
                    lettre_sans_accent = choix_lettre.upper()

                
        return trouve, lettre_sans_accent           
        


    def traiter_lettre(self,choix_lettre):
        
        gagner = False   

        _ , mystere_sans_accent = self.calcul_du_nombre_caracteres_uniques()
        # possibilité de rentrer le mot entier
        if len(choix_lettre)== self.n :
            if choix_lettre == self.mystere or choix_lettre==mystere_sans_accent:
                gagner = True
            else:
                if not choix_lettre.isalpha():
                    message="Ce n'est pas un mot"
                else:
                    self.essai=self.essai-1
                    message="Ce n'est pas le mot mystère"
                    
        #si on entre une lettre
                
        else :

            if not choix_lettre.isalpha() :
                message="Ce n'est pas un mot ou une lettre\n"
            
            elif choix_lettre in "éèêëàâäîïôöùûüÿç" :
                message="Tu dois entrer une lettre sans accent"
            
            elif len(choix_lettre)!= 1 or choix_lettre == "" or choix_lettre=="\n":
                message="Saisir qu'une seule lettre ou le mot en entier\n"
                
                                
            elif choix_lettre.upper() in self.liste_lettres_essayes :
            
                if len(choix_lettre) ==1:
                    message=f"La lettre {choix_lettre.upper()} a déjà été proposée\n"
                        
                else :
                    message=f"Le mot {choix_lettre.upper()} a déjà été proposé\n"
                        
            else :# ici la lettre entrée a passé les tests, ça peut-être:
                # une lettre dans mystere ou une autre lettre 
                trouve, lettre_sans_accent= self.check_lettre (choix_lettre)
                if trouve==True:
                    message=f"La lettre {lettre_sans_accent.upper()} est dans le mot\n"
                    self.liste_lettres_essayes.append(lettre_sans_accent.upper())
                else :
                    message="Cette lettre n'est pas dans le mot\n"
                    self.liste_lettres_essayes.append(choix_lettre.upper())
                    self.essai = self.essai-1 
    
        mot_a_trou= "".join(self.liste_a_trous)

        if self.mystere.upper() == mot_a_trou:
            gagner = True
        if gagner:
            message = f"🎉 Gagné !\n\nLe mot à trouver était {self.mystere.upper()}"

        elif self.essai <= 0:
            message = f"💀 Perdu !\n\nLe mot à trouver était {self.mystere.upper()}"    
            
        return {
                "liste_lettres_essayes" : self.liste_lettres_essayes,
                "essais": self.essai,
                "messages": message,
                "gagner": gagner
                }


    def affichage_lettres_essayees (self):
        if self.essai <= self.essai_max:
            lettres_essayees = ", ".join(self.liste_lettres_essayes)
            message_lettres_essayees= "Lettres qui ont été essayées:\n " + lettres_essayees
        else:
            message_lettres_essayees=""
        return message_lettres_essayees

    

if __name__ == "__main__":
    #pour tester les méthodes une à une 
    jeu1=Jeu()
    #print(jeu1.traiter_lettre("a"))
    print(jeu1.calcul_nombre_essai())