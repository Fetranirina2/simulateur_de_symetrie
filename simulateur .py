import tkinter as tk  
from tkinter import messagebox 
import math  

# Variables  pour stocker les donnees
liste_points = []  # stocke tous les points cliques par l'utilisateur
points_apres_transformation = []  # stocke les points apres transformation
est_figure_fermee = False  # pour savoir si la figure est terminee

# Creation de la fenetre principale
root = tk.Tk()  # fenetre principale
root.title(" Simulateur de Symetries - RANDRY Nomena Fetranirina (092I25)")  # titre de la fenetre
root.geometry("1400x900")  # taille de la fenetre 
root.configure(bg='#f0f0f0')  # couleur de fond de la fenetre


# CREATION DU TITRE ET EN-TETE


#  espace asina  le titre 
cadre_titre = tk.Frame(root, bg="#060606", height=80)
cadre_titre.pack(fill='x', pady=(0, 10))  # remplit toute la largeur
cadre_titre.pack_propagate(False)  # gardena ho taille fixe le cadre fa ts manaraka n taille an contenuany

# Titre principal
etiquette_titre = tk.Label(cadre_titre, text=" SIMULATEUR DE SYMETRIES ",
                      font=('Arial', 30 ),  # style anle police, taille 
                      fg='white', bg="#020202")  # couleur du texte et fond
etiquette_titre.pack(pady=20)  # ajoute de l'espace autour




# CREATION DE LA ZONE PRINCIPALE


# fond ao afara misy ny contenu rehetra
cadre_principal = tk.Frame(root, bg="#070707")
cadre_principal.pack(fill='both', expand=True, padx=0, pady=0)#expand afaka miangeda si la fenetre est devenue grande ;pade :marge  

# Frame gauche pour les controles (boutons, entrees, etc.)
cadre_gauche = tk.Frame(cadre_principal, bg="black", relief='raised', bd=2)#relief raised bordur anle iz surlever de manome effet 3d
cadre_gauche.pack(side='left', fill='y', padx=(0, 10), pady=10)
cadre_gauche.configure(width=400)  # largeur fixe
cadre_gauche.pack_propagate(False)  # garde la taille fixe

# Frame droite pour le canvas (zone de dessin)
cadre_droite = tk.Frame(cadre_principal, bg='white', relief='raised', bd=2)
cadre_droite.pack(side='right', fill='both', expand=True, padx=10, pady=10)


# CREATION DU CANVAS (ZONE DE DESSIN)


# Zone de dessin
cadre_zone_dessin = tk.LabelFrame(cadre_droite, text="🎨 Zone de dessin", 
                           font=('Arial', 12, 'bold'),
                           bg='white', fg='#2c3e50')
cadre_zone_dessin.pack(fill='both', expand=True, padx=10, pady=10)

zone_dessin = tk.Canvas(cadre_zone_dessin, width=700, height=500, bg="white", relief='sunken', bd=2) #enfocer le brodure comme si il etait appues 
zone_dessin.pack(padx=10, pady=10)

# Variables pour le canvas
largeur_zone_dessin = 700
hauteur_zone_dessin = 500
centre_horizontal = largeur_zone_dessin // 2  # centre horizontal
centre_vertical = hauteur_zone_dessin // 2  # centre vertical

# FONCTIONS POUR DESSINER LES AXES


def dessiner_axes():
    #Dessine les axes de reference sur le canvas
    #le croix eo amle canva eo 
    zone_dessin.delete("axis")  # efface les anciens axes
    
    # Axe horizontal (ligne de gauche a droite)
    zone_dessin.create_line(0, centre_vertical, largeur_zone_dessin, centre_vertical,
                      fill='gray', width=1, tags="axis")#tags... miatacher anle ligne amzay rehef manao delet axis de miaraka mifafa daol le dessin
    
    # Axe vertical (ligne de haut en bas)
    zone_dessin.create_line(centre_horizontal, 0, centre_horizontal, hauteur_zone_dessin,
                      fill='gray', width=1, tags="axis")
    
    # Graduations (petites marques sur les axes)
    for position in range(-300, 301, 50):  # de -300 a 300, par pas de 50
        if position != 0:  # on ne met pas de graduation au centre
            # Graduations horizontales
            position_x_canvas = centre_horizontal + position
            if 0 <= position_x_canvas <= largeur_zone_dessin:  # si c'est dans la zone
                zone_dessin.create_line(position_x_canvas, centre_vertical-3, position_x_canvas, centre_vertical+3,
                                 fill='gray', tags="axis")
            
            # Graduations verticales
            position_y_canvas = centre_vertical - position  # moins pour avoir y positif vers le haut
            if 0 <= position_y_canvas <= hauteur_zone_dessin:  # si c'est dans la zone
                zone_dessin.create_line(centre_horizontal-3, position_y_canvas, centre_horizontal+3, position_y_canvas,
                                 fill='gray', tags="axis")

# Dessiner les axes au debut
dessiner_axes()


# SECTION 1: CREATION DES FIGURES


# Cadre pour les figures predefinies
cadre_figures = tk.LabelFrame(cadre_gauche, text="1. 📐 Creation de la figure", 
                            font=('Arial', 12, 'bold'),
                            bg='white', fg='#2c3e50')
cadre_figures.pack(fill='x', padx=10, pady=10)

# Boutons pour les figures predefinies
tk.Label(cadre_figures, text="Figures predefinies:", 
        font=('Arial', 10, 'bold'), bg='white').pack(anchor='w', padx=5) #"w" aligner a gauche 

cadre_boutons_figures = tk.Frame(cadre_figures, bg='white')
cadre_boutons_figures.pack(fill='x', pady=5)

# Fonction pour les  figure predefinie
def charger_triangle():
    #Charge un triangle predefini
    global liste_points, est_figure_fermee     #variable globale 
    liste_points = [(0, -50), (50, 50), (-50, 50)]  # coordonnees du triangle
    est_figure_fermee = True   #indiqueko fo fermer le figure 
    dessiner_figure()
    mettre_a_jour_resultats("Triangle charge") #message ho anle utilisateur 

def charger_carre():
    #Charge un carre predefini
    global liste_points, est_figure_fermee
    liste_points = [(-40, -40), (40, -40), (40, 40), (-40, 40)]  # coordonnees du carre
    est_figure_fermee = True
    dessiner_figure()
    mettre_a_jour_resultats("Carre charge")

def charger_pentagone():
    #Charge un pentagone predefini
    global liste_points, est_figure_fermee
    liste_points = [(0, -50), (48, -15), (30, 40), (-30, 40), (-48, -15)]  # coordonnees du pentagone
    est_figure_fermee = True
    dessiner_figure()
    mettre_a_jour_resultats("Pentagone charge")

# Creation des boutons
bouton_triangle = tk.Button(cadre_boutons_figures, text="🔺 Triangle", command=charger_triangle,
                        bg='#3498db', fg='white', font=('Arial', 9))
bouton_triangle.pack(side='left', padx=2)

bouton_carre = tk.Button(cadre_boutons_figures, text="⬜ Carre", command=charger_carre,
                     bg='#3498db', fg='white', font=('Arial', 9))
bouton_carre.pack(side='left', padx=2)

bouton_pentagone = tk.Button(cadre_boutons_figures, text="⬟ Pentagone", command=charger_pentagone,
                         bg='#3498db', fg='white', font=('Arial', 9))
bouton_pentagone.pack(side='left', padx=2)

# Zone de saisie manuelle
tk.Label(cadre_figures, text="Ou dessinez en cliquant sur le canvas:", 
        font=('Arial', 10, 'bold'), bg='white').pack(anchor='w', padx=5, pady=(10, 0))

# Fonction appelee quand on clique sur le canvas
def lors_du_clic(evenement):
    #Fonction appelee a chaque clic sur le canvas
    global liste_points, est_figure_fermee
    
    if est_figure_fermee:  # si la figure est deja fermee, on recommence a 0 mbol ts misy dessin ndray 
        liste_points = []
        est_figure_fermee = False
        zone_dessin.delete("figure")  # efface l'ancienne figure
    
    # Conversion des coordonnees canvas vers coordonnees mathematiques
    coordonnee_x_mathematique = evenement.x - centre_horizontal  # soustrait le centre pour avoir l'origine au milieu
    coordonnee_y_mathematique = centre_vertical - evenement.y  # inverse y pour avoir positif vers le haut
    
    print(f"Clic en position canvas: ({evenement.x}, {evenement.y})")
    print(f"Coordonnees mathematiques: ({coordonnee_x_mathematique}, {coordonnee_y_mathematique})")
    
    # Ajouter le point a la liste
    liste_points.append((coordonnee_x_mathematique, coordonnee_y_mathematique))
    
    # Dessiner la figure mise a jour
    dessiner_figure()
    
    # Mettre a jour les resultats
    mettre_a_jour_resultats(f"Point ajoute: ({coordonnee_x_mathematique}, {coordonnee_y_mathematique})")

# Lier le clic au canvas
zone_dessin.bind("<Button-1>", lors_du_clic)  # Button-1 = clic gauche  miantso anle fonction lors du clique 

# Bouton pour fermer la figure
def fermer_figure():
    """Ferme la figure en reliant le dernier point au premier"""
    global est_figure_fermee
    if len(liste_points) >= 3:  # il faut au moins 3 points
        est_figure_fermee = True
        dessiner_figure()
        mettre_a_jour_resultats("Figure fermee")
    else:
        messagebox.showwarning("Erreur", "Il faut au moins 3 points pour fermer une figure")

bouton_fermer_figure = tk.Button(cadre_figures, text="🔒 Fermer la figure", command=fermer_figure,
                      bg='#27ae60', fg='white', font=('Arial', 10))
bouton_fermer_figure.pack(pady=5)


# SECTION 2: CHOIX DES TRANSFORMATIONS


cadre_transformations = tk.LabelFrame(cadre_gauche, text="2. 🔄 Type de transformation", 
                              font=('Arial', 12, 'bold'),
                              bg='white', fg='#2c3e50')
cadre_transformations.pack(fill='x', padx=10, pady=10)

# Variable pour stocker le choix de transformation
type_transformation_choisi = tk.StringVar(value="translation") #stockena le valeur textuel 

# === TRANSLATION ===
cadre_translation = tk.Frame(cadre_transformations, bg='white')
cadre_translation.pack(fill='x', pady=5)

tk.Radiobutton(cadre_translation, text="➡️ Translation", 
              variable=type_transformation_choisi, value="translation",
              bg='white', font=('Arial', 10, 'bold')).pack(anchor='w')

# Parametres pour la translation
parametres_translation = tk.Frame(cadre_translation, bg='white')
parametres_translation.pack(fill='x', padx=20)

tk.Label(parametres_translation, text="dx (deplacement horizontal):", bg='white').grid(row=0, column=0, sticky='w')
champ_deplacement_horizontal = tk.Entry(parametres_translation, width=10)
champ_deplacement_horizontal.grid(row=0, column=1, padx=5)
champ_deplacement_horizontal.insert(0, "50")  # valeur par defaut

tk.Label(parametres_translation, text="dy (deplacement vertical):", bg='white').grid(row=1, column=0, sticky='w')
champ_deplacement_vertical = tk.Entry(parametres_translation, width=10)
champ_deplacement_vertical.grid(row=1, column=1, padx=5)
champ_deplacement_vertical.insert(0, "30")  # valeur par defaut

#  ROTATION 
cadre_rotation = tk.Frame(cadre_transformations, bg='white')
cadre_rotation.pack(fill='x', pady=5)

tk.Radiobutton(cadre_rotation, text="🔄 Rotation", 
              variable=type_transformation_choisi, value="rotation",
              bg='white', font=('Arial', 10, 'bold')).pack(anchor='w')

# Parametres pour la rotation
parametres_rotation = tk.Frame(cadre_rotation, bg='white')
parametres_rotation.pack(fill='x', padx=20)

tk.Label(parametres_rotation, text="Angle (en degres):", bg='white').grid(row=0, column=0, sticky='w')
champ_angle_rotation = tk.Entry(parametres_rotation, width=10)
champ_angle_rotation.grid(row=0, column=1, padx=5)
champ_angle_rotation.insert(0, "45")  # valeur par defaut

tk.Label(parametres_rotation, text="Centre de rotation x:", bg='white').grid(row=1, column=0, sticky='w')
champ_centre_rotation_x = tk.Entry(parametres_rotation, width=10)
champ_centre_rotation_x.grid(row=1, column=1, padx=5)
champ_centre_rotation_x.insert(0, "0")  # valeur par defaut

tk.Label(parametres_rotation, text="Centre de rotation y:", bg='white').grid(row=2, column=0, sticky='w')
champ_centre_rotation_y = tk.Entry(parametres_rotation, width=10)
champ_centre_rotation_y.grid(row=2, column=1, padx=5)
champ_centre_rotation_y.insert(0, "0")  # valeur par defaut

#  REFLEXION 
cadre_reflexion = tk.Frame(cadre_transformations, bg='white')
cadre_reflexion.pack(fill='x', pady=5)

tk.Radiobutton(cadre_reflexion, text="🪞 Reflexion (Symetrie)", 
              variable=type_transformation_choisi, value="reflection",
              bg='white', font=('Arial', 10, 'bold')).pack(anchor='w')

# Parametres pour la reflexion
parametres_reflexion = tk.Frame(cadre_reflexion, bg='white')
parametres_reflexion.pack(fill='x', padx=20)

type_axe_reflexion = tk.StringVar(value="horizontal")

tk.Radiobutton(parametres_reflexion, text="Horizontale (y = 0)", 
              variable=type_axe_reflexion, value="horizontal", bg='white').grid(row=0, column=0, sticky='w')
tk.Radiobutton(parametres_reflexion, text="Verticale (x = 0)", 
              variable=type_axe_reflexion, value="vertical", bg='white').grid(row=0, column=1, sticky='w')
tk.Radiobutton(parametres_reflexion, text="Diagonale (y = x)", 
              variable=type_axe_reflexion, value="diagonal_main", bg='white').grid(row=1, column=0, sticky='w')
tk.Radiobutton(parametres_reflexion, text="Diagonale (y = -x)", 
              variable=type_axe_reflexion, value="diagonal_anti", bg='white').grid(row=1, column=1, sticky='w')


# SECTION 3: APPLICATION DES TRANSFORMATIONS


# Boutons d'action
cadre_actions = tk.Frame(cadre_gauche, bg='white')
cadre_actions.pack(fill='x', padx=10, pady=20)

# Fonction pour appliquer la translation
def appliquer_translation(deplacement_horizontal, deplacement_vertical):
    #Applique une translation avec les parametres dx et dy
    nouvelle_liste_points = []  # liste pour stocker les nouveaux points
    
    # Pour chaque point de la figure originale
    for indice in range(len(liste_points)):
        coordonnee_x, coordonnee_y = liste_points[indice]  # recupere les coordonnees du point
        # Appliquer la formule de translation
        nouvelle_coordonnee_x = coordonnee_x + deplacement_horizontal
        nouvelle_coordonnee_y = coordonnee_y + deplacement_vertical
        nouvelle_liste_points.append((nouvelle_coordonnee_x, nouvelle_coordonnee_y))  # ajouter le nouveau point
    
    return nouvelle_liste_points

# Fonction pour appliquer la rotation
def appliquer_rotation(angle_en_degres, centre_x, centre_y):
    """Applique une rotation avec l'angle et le centre donnes"""
    angle_en_radians = math.radians(angle_en_degres)  # convertir les degres en radians
    nouvelle_liste_points = []  # liste pour stocker les nouveaux points
    
    # Pour chaque point de la figure originale
    for indice in range(len(liste_points)):
        coordonnee_x, coordonnee_y = liste_points[indice]  # recupere les coordonnees du point
        
        # Etape 1: translater vers l'origine (soustraire le centre)
        coordonnee_x_temporaire = coordonnee_x - centre_x
        coordonnee_y_temporaire = coordonnee_y - centre_y
        
        # Etape 2: appliquer la rotation
        nouvelle_coordonnee_x = coordonnee_x_temporaire * math.cos(angle_en_radians) - coordonnee_y_temporaire * math.sin(angle_en_radians)
        nouvelle_coordonnee_y = coordonnee_x_temporaire * math.sin(angle_en_radians) + coordonnee_y_temporaire * math.cos(angle_en_radians)
        
        # Etape 3: translater pour remettre au bon endroit (ajouter le centre)
        nouvelle_coordonnee_x = nouvelle_coordonnee_x + centre_x
        nouvelle_coordonnee_y = nouvelle_coordonnee_y + centre_y
        
        nouvelle_liste_points.append((nouvelle_coordonnee_x, nouvelle_coordonnee_y))  # ajouter le nouveau point
    
    return nouvelle_liste_points

# Fonction pour appliquer la reflexion
def appliquer_reflexion(type_axe):
    """Applique une reflexion selon l'axe choisi"""
    nouvelle_liste_points = []  # liste pour stocker les nouveaux points
    
    # Pour chaque point de la figure originale
    for indice in range(len(liste_points)):
        coordonnee_x, coordonnee_y = liste_points[indice]  # recupere les coordonnees du point
        
        # Appliquer la transformation selon l'axe
        if type_axe == "horizontal":  # symetrie par rapport a l'axe horizontal (y = 0)
            coordonnee_y = -coordonnee_y  # inverser y
        elif type_axe == "vertical":  # symetrie par rapport a l'axe vertical (x = 0)
            coordonnee_x = -coordonnee_x  # inverser x
        elif type_axe == "diagonal_main":  # symetrie par rapport a y = x
            valeur_temporaire = coordonnee_x  # sauvegarder x
            coordonnee_x = coordonnee_y     # echanger x et y
            coordonnee_y = valeur_temporaire
        elif type_axe == "diagonal_anti":  # symetrie par rapport a y = -x
            valeur_temporaire = coordonnee_x   # sauvegarder x
            coordonnee_x = -coordonnee_y     # x devient -y
            coordonnee_y = -valeur_temporaire  # y devient -x
        
        nouvelle_liste_points.append((coordonnee_x, coordonnee_y))  # ajouter le nouveau point
    
    return nouvelle_liste_points

# Fonction principale pour appliquer la transformation
def appliquer_transformation():
    """Applique la transformation choisie avec les parametres saisis"""
    global points_apres_transformation
    
    # Verifier qu'il y a une figure
    if not liste_points:
        messagebox.showwarning("Erreur", "Veuillez d'abord creer une figure")
        return
    
    try:
        # Recuperer le type de transformation choisi
        type_transformation = type_transformation_choisi.get()
        
        if type_transformation == "translation":
            # Recuperer les parametres
            valeur_deplacement_horizontal = float(champ_deplacement_horizontal.get())  # convertir en nombre decimal
            valeur_deplacement_vertical = float(champ_deplacement_vertical.get())
            # Appliquer la transformation
            points_apres_transformation = appliquer_translation(valeur_deplacement_horizontal, valeur_deplacement_vertical)
            message_resultat = f"Translation appliquee: dx={valeur_deplacement_horizontal}, dy={valeur_deplacement_vertical}"
            
        elif type_transformation == "rotation":
            # Recuperer les parametres
            valeur_angle = float(champ_angle_rotation.get())
            valeur_centre_x = float(champ_centre_rotation_x.get())
            valeur_centre_y = float(champ_centre_rotation_y.get())
            # Appliquer la transformation
            points_apres_transformation = appliquer_rotation(valeur_angle, valeur_centre_x, valeur_centre_y)
            message_resultat = f"Rotation appliquee: angle={valeur_angle}°, centre=({valeur_centre_x},{valeur_centre_y})"
            
        elif type_transformation == "reflection":
            # Recuperer le parametre
            axe_choisi = type_axe_reflexion.get()
            # Appliquer la transformation
            points_apres_transformation = appliquer_reflexion(axe_choisi)
            noms_des_axes = {
                "horizontal": "horizontale (y=0)",
                "vertical": "verticale (x=0)", 
                "diagonal_main": "diagonale principale (y=x)",
                "diagonal_anti": "diagonale anti-principale (y=-x)"
            }
            message_resultat = f"Reflexion appliquee: axe {noms_des_axes[axe_choisi]}"
        
        # Redessiner avec la nouvelle figure
        dessiner_figure()
        mettre_a_jour_resultats(message_resultat)
        
    except ValueError:
        # Si les parametres ne sont pas des nombres valides
        messagebox.showerror("Erreur", "Veuillez entrer des valeurs numeriques valides")
    except Exception as erreur:
        # Autres erreurs
        messagebox.showerror("Erreur", f"Erreur lors de la transformation:\n{str(erreur)}")

# Bouton pour appliquer la transformation
bouton_appliquer_transformation = tk.Button(cadre_actions, text="🚀 Appliquer la transformation", 
                         command=appliquer_transformation,
                         bg='#e74c3c', fg='white', font=('Arial', 12, 'bold'),
                         height=2)
bouton_appliquer_transformation.pack(fill='x', pady=5)

# Fonction pour tout reinitialiser
def reinitialiser_tout():
    """Remet tout a zero"""
    global liste_points, points_apres_transformation, est_figure_fermee
    liste_points = []  # vider la liste des points
    points_apres_transformation = []  # vider la liste des points transformes
    est_figure_fermee = False  # figure pas fermee
    zone_dessin.delete("figure")  # effacer la figure du canvas
    dessiner_axes()  # redessiner les axes
    mettre_a_jour_resultats("Tout reinitialise")

# Bouton pour reinitialiser
bouton_reinitialiser = tk.Button(cadre_actions, text="🔄 Reinitialiser", 
                     command=reinitialiser_tout,
                     bg='#95a5a6', fg='white', font=('Arial', 11))
bouton_reinitialiser.pack(fill='x', pady=5)


# SECTION 4: AFFICHAGE DES RESULTATS


# Zone d'affichage des resultats
cadre_resultats = tk.LabelFrame(cadre_gauche, text="3. 📊 Resultats", 
                           font=('Arial', 12, 'bold'),
                           bg='white', fg='#2c3e50')
cadre_resultats.pack(fill='both', expand=True, padx=10, pady=10)

# Zone de texte pour afficher les coordonnees
zone_affichage_resultats = tk.Text(cadre_resultats, height=8, width=40, font=('Courier', 9))
barre_defilement = tk.Scrollbar(cadre_resultats, orient='vertical', command=zone_affichage_resultats.yview)
zone_affichage_resultats.configure(yscrollcommand=barre_defilement.set)

zone_affichage_resultats.pack(side='left', fill='both', expand=True)
barre_defilement.pack(side='right', fill='y')

# Fonction pour mettre a jour l'affichage des resultats
def mettre_a_jour_resultats(message_a_afficher):
    #Met a jour la zone de resultats avec les coordonnees
    zone_affichage_resultats.delete(1.0, tk.END)  # effacer le contenu precedent
    
    texte_resultat = f" {message_a_afficher} \n"
    
    # Afficher la figure originale
    if liste_points:     #rah ts vide n liste point 
        texte_resultat += "Figure originale:\n"    
        for indice, (coord_x, coord_y) in enumerate(liste_points): #boucle por parcourirre tout les point dans la liste   enumerate toge de maka ny indice sy ni coordonee en meme temps  
            texte_resultat += f"  Point {indice+1}: ({coord_x:.1f}, {coord_y:.1f})\n"   #afficher la figure originale ao amle pisy message 
    
    # Afficher la figure transformee
    if points_apres_transformation: #si point apres transformation ts vide 
        texte_resultat += "\nFigure transformee:\n"
        for indice, (coord_x, coord_y) in enumerate(points_apres_transformation):#mitovy amle teo ambony 
            texte_resultat += f"  Point {indice+1}: ({coord_x:.1f}, {coord_y:.1f})\n"#affichena un par un avec saut de ligne 
    
    zone_affichage_resultats.insert(1.0, texte_resultat)  # ajouter le nouveau contenu


# FONCTIONS DE DESSIN

def dessiner_polygone(liste_des_points, couleur_dessin, etiquette):
    #Dessine un polygone sur le canvas
    if len(liste_des_points) < 2:  # il faut au moins 2 points
        return
    
    # Convertir les coordonnees mathematiques en coordonnees canvas
    points_pour_canvas = []
    for coord_x, coord_y in liste_des_points:
        position_x_canvas = centre_horizontal + coord_x  # ajouter le centre pour decaler
        position_y_canvas = centre_vertical - coord_y  # soustraire et inverser y
        points_pour_canvas.extend([position_x_canvas, position_y_canvas])  # ajouter x et y a la liste
    
    # Dessiner le polygone (contour seulement)
    if est_figure_fermee and etiquette == "original":
        zone_dessin.create_polygon(points_pour_canvas, 
                            outline=couleur_dessin, fill='', width=2,
                            tags=("figure", etiquette))
    else:
        # Dessiner les lignes entre les points
        for indice in range(len(liste_des_points) - 1):
            coord1_x, coord1_y = liste_des_points[indice]
            coord2_x, coord2_y = liste_des_points[indice + 1]
            position1_x_canvas = centre_horizontal + coord1_x
            position1_y_canvas = centre_vertical - coord1_y
            position2_x_canvas = centre_horizontal + coord2_x
            position2_y_canvas = centre_vertical - coord2_y
            zone_dessin.create_line(position1_x_canvas, position1_y_canvas, position2_x_canvas, position2_y_canvas,
                             fill=couleur_dessin, width=2, tags=("figure", etiquette))
        
        # Si la figure transformee existe et qu'elle est fermee
        if etiquette == "transformed" and len(liste_des_points) >= 3:
            coord_dernier_x, coord_dernier_y = liste_des_points[-1]  # dernier point
            coord_premier_x, coord_premier_y = liste_des_points[0]   # premier point
            position_dernier_x_canvas = centre_horizontal + coord_dernier_x
            position_dernier_y_canvas = centre_vertical - coord_dernier_y
            position_premier_x_canvas = centre_horizontal + coord_premier_x
            position_premier_y_canvas = centre_vertical - coord_premier_y
            zone_dessin.create_line(position_dernier_x_canvas, position_dernier_y_canvas, position_premier_x_canvas, position_premier_y_canvas,
                             fill=couleur_dessin, width=2, tags=("figure", etiquette))
    
    # Dessiner les points (petits cercles)
    for coord_x, coord_y in liste_des_points:
        position_x_canvas = centre_horizontal + coord_x
        position_y_canvas = centre_vertical - coord_y
        zone_dessin.create_oval(position_x_canvas-3, position_y_canvas-3, position_x_canvas+3, position_y_canvas+3,
                         fill=couleur_dessin, outline=couleur_dessin, tags=("figure", etiquette))

def dessiner_figure():
    """Dessine la figure originale et la figure transformee"""
    zone_dessin.delete("figure")  # effacer les anciennes figures
    
    # Redessiner les axes
    dessiner_axes()
    
    # Dessiner la figure originale en bleu
    if liste_points:
        dessiner_polygone(liste_points, 'blue', 'original')
    
    # Dessiner la figure transformee en rouge
    if points_apres_transformation:
        dessiner_polygone(points_apres_transformation, 'red', 'transformed')


# LEGENDE ET INFORMATIONS


# Legende
cadre_legende = tk.Frame(cadre_zone_dessin, bg='white')
cadre_legende.pack(fill='x', padx=10, pady=5)

tk.Label(cadre_legende, text="🔵 Figure originale", 
        bg='white', fg='blue', font=('Arial', 10)).pack(side='left', padx=10)
tk.Label(cadre_legende, text="🔴 Figure transformee", 
        bg='white', fg='red', font=('Arial', 10)).pack(side='left', padx=10)


# INFORMATIONS ETUDIANT (EN BAS)


# Barre d'informations en bas
cadre_informations_etudiant = tk.Frame(root, bg='black', height=60)
cadre_informations_etudiant.pack(fill='x', side='bottom')
cadre_informations_etudiant.pack_propagate(False)

tk.Label(cadre_informations_etudiant, 
        text=" DA2I L1 - RANDRY Nomena Fetranirina - N°092I25 - Groupe A - Projet Python 2025 ",
        font=('Arial', 10, 'bold'),
        fg='white', bg='black').pack(pady=20)


# AFFICHAGE INITIAL


mettre_a_jour_resultats("=====VOS POINTS=====")


# LANCEMENT DE L'APPLICATION


# Lancer la boucle principale de l'interface graphique
root.mainloop()  # cette ligne garde la fenetre ouverte et gere les evenements