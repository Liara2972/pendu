import re
import random
#--------------------------
# DONNEES DU JEU
#--------------------------


liste_mot = ["bateau", "évènement", "cahier", "bonheur" ]
mystere = random.choice(liste_mot)

chaine_accent="eéèêëaàâäiîïoôöuùûüyÿcç"
liste_lettres_accents=["eéèêë", "aàâä", "iîï","oôö","uùûü","yÿ","cç"]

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
essai = None




def calcul_du_nombre_caracteres_uniques(mystere):

    mystere_sans_accent = re.sub(r"[éèêë]", "e", mystere)
    mystere_sans_accent = re.sub(r"[àâä]", "a", mystere_sans_accent)
    mystere_sans_accent = re.sub(r"[îï]", "i", mystere_sans_accent)
    mystere_sans_accent = re.sub(r"[ôö]", "o", mystere_sans_accent)
    mystere_sans_accent = re.sub(r"[ùûü]", "u", mystere_sans_accent)
    mystere_sans_accent = re.sub(r"[ÿ]", "y", mystere_sans_accent)
    mystere_sans_accent = re.sub(r"[ç]", "c", mystere_sans_accent)
    caracteres_uniques = set(mystere_sans_accent)
    nombre_caracteres_uniques = len(caracteres_uniques)
    
    return nombre_caracteres_uniques,mystere_sans_accent
             
essai,_ = calcul_du_nombre_caracteres_uniques(mystere)
essai += 8
essai_max =essai+8   
  
#------------------------------
# FONCTIONS DU JEU MOT MYSTERE
#-------------------------------
#############affichage mot à trous ###############

def mot_trous_a_afficher():
     # for lettre in mystere:
   
    ligne1=""
    for caractere in liste_a_trous:
        ligne1 += f'{caractere} '
    ligne2= "\n"
    trait= "\u203E"+" "
    ligne3=n*trait
    mot_a_trou_aff=ligne1+ligne2+ligne3
    return mot_a_trou_aff
    

#############affichage lettres essayées ###############

def check_lettre (choix_lettre):
    
    trouve = False
    lettre_sans_accent = None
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
                
                liste_a_trous[index]=choix_lettre.upper()
                trouve = True
                lettre_sans_accent = choix_lettre.upper()

             
    return trouve, lettre_sans_accent           
     


def traiter_lettre(choix_lettre):
    global essai
    global gagner
    gagner = False   

    _ , mystere_sans_accent = calcul_du_nombre_caracteres_uniques(mystere)
    # possibilité de rentrer le mot entier
    if len(choix_lettre)== n :
        if choix_lettre == mystere or choix_lettre==mystere_sans_accent:
            gagner = True
        else:
            if not choix_lettre.isalpha():
                message="Ce n'est pas un mot"
            else:
                essai=essai-1
                message="Ce n'est pas le mot mystère"
                
    #si on entre une lettre
             
    else :

        if not choix_lettre.isalpha() :
            message="Ce n'est pas un mot ou une lettre\n"
        
        elif choix_lettre in "éèêëàâäîïôöùûüÿç" :
            message="Tu dois entrer une lettre sans accent"
        
        elif len(choix_lettre)!= 1 or choix_lettre == "" or choix_lettre=="\n":
            message="Saisir qu'une seule lettre ou le mot en entier\n"
            
                               
        elif choix_lettre.upper() in liste_lettres_essayes :
        
            if len(choix_lettre) ==1:
                message=f"La lettre {choix_lettre.upper()} a déjà été proposée\n"
                       
            else :
                message=f"Le mot {choix_lettre.upper()} a déjà été proposé\n"
                    
        else :# ici la lettre entrée a passé les tests, ça peut-être:
              # une lettre dans mystere ou une autre lettre 
            trouve, lettre_sans_accent= check_lettre (choix_lettre)
            if trouve==True:
                message=f"La lettre {lettre_sans_accent.upper()} est dans le mot\n"
                liste_lettres_essayes.append(lettre_sans_accent.upper())
            else :
                message="Cette lettre n'est pas dans le mot\n"
                liste_lettres_essayes.append(choix_lettre.upper())
                essai = essai-1 
 
    mot_a_trou= "".join(liste_a_trous)

    if mystere.upper() == mot_a_trou:
        gagner = True
    if gagner:
         message = f"🎉 Gagné !\n\nLe mot à trouver était {mystere.upper()}"

    elif essai <= 0:
        message = f"💀 Perdu !\n\nLe mot à trouver était {mystere.upper()}"    
        
    return {
            "liste_lettres_essayes" : liste_lettres_essayes,
            "essais": essai,
            "messages": message,
            "gagner": gagner
            }


"""if gagner == True :
    message = f"🎉 Gagné!\n\n Le mot à trouver était {mystere.upper()} "

if essai == 0 and gagner == False :
    message = f"💀 Perdu!\n\nLe mot à trouver était {mystere.upper()} " """

def affichage_lettres_essayees (essai, liste_lettres_essayes):
    if essai <= essai_max:
        lettres_essayees = ", ".join(liste_lettres_essayes)
        message_lettres_essayees= "Lettres qui ont été essayées:\n " + lettres_essayees
    else:
        message_lettres_essayees=""
    return message_lettres_essayees


if __name__ == "__main__":
    pass