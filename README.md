# L'Évasion du Donjon

Projet de Aloïs Oréac (A) et Nolan Mahé (B) - TD13-16 Structures de données & Algorithmique, EIGSI
Répartition du code 50/50

## Le jeu

L'évasion donjon est un jeu. On choisit entre plusieurs personnages (Guerrier, Archer, Magicien) et on se déplace dans un labyrinthe. 
On peut rencontrer des monstres (Gobelin, Dragon, Squelette) que nous combattons et ces combats se font de manière automatique et il est possible de boire des potions pour se remettre de la vie. Lorsque le personnage choisit n'a plus de pv alors c'est Game over.
Il existe 2 modes de vues : celui normal où l'on ne peut voir que les cases autour de nous et un mode lumière où l'on peut voir tout le labyrinthe.

## Installation

    python -m venv .venv
    .venv\Scripts\activate
    python -m pip install -r requirements.txt

## Lancer le jeu

    python main.py

## Commandes

z (nord), q (ouest), s (sud), d (est), x (quitter)

## Organisation du code

Le main permet de lancer le jeu. Le main permet de gérer les menus, le choix du personnage et aussi la difficulté de la partie.
La partie personnage contient la classe Personnage, qui regroupe les caractéristiques communes aux héros, comme leur nom, leurs points de vie, les soins et les dégâts.
La partie guerrier définit le personnage guerrier et ses atouts (armure,pv,dégats).
La partie archer définit le personnage archer et ses atouts (flèches,pv,dégats).
La partie magicien définit le personnage magicien et ses atouts (boule de feu, mana, pv,dégats).
La partie monstre définit le personnage monstre et permet de créer différents types de monstre.
La partie labyrinthe permet de créer le labyrinthe (couleur,mur) et de faire plusieurs labyrinthe selon la difficultés.
La partie jeu permet de gérer les combats et les cas où l'on rencontre un mur, un monstre ou une potion. Cette partie regroupe les règles du jeu.
La partie test permet de tester le fonctionnement des classes et de l'agent.
La partie niveau permet de stocker les différentes cartes du labyrinthe sous forme de fichier texte.
La partie agent gère l'agent chargé d'explorer le labyrinthe. Il construit un arbre représentant les chemins possibles et recherche notamment le chemin le plus court ou le chemin le plus sûr pour atteindre l'objectif.
La partie noeud  définit les noeuds utilisés pour représenter les chemins possibles dans le labyrinthe. Chaque noeud contient une position ainsi que des liens vers son parent et ses enfants.