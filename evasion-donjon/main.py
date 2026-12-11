"""L'Évasion du Donjon - point d'entrée du jeu : python main.py"""
from personnage import Personnage
from guerrier import Guerrier
from archer import Archer
from magicien import Magicien
from labyrinthe import Labyrinthe, DIRECTIONS, SORTIE
from jeu import entrer_case
from agent import Agent         
    

def choisir(question: str, reponses: list[str]) -> str:
    """Pose la question jusqu'à obtenir une des réponses autorisées (fourni)."""
    choix = ""
    while choix not in reponses:
        choix = input(question).strip().lower()
    return choix


def choisir_heros() -> Personnage:
    """Demande la classe et le nom du héros, et le crée.
    Héros conseillés : Guerrier(nom, 40, 6), Archer(nom, 40, 0.85, 15), Magicien(nom, 30, 40)."""
    choix = choisir("Votre héros : 1. Guerrier   2. Archer   3. Magicien\n> ", ["1", "2", "3"])
    nom = input("Son nom : ").strip()
    if choix == "1":
        return Guerrier(nom, 40, 6)
    elif choix == "2":
        return Archer(nom, 40, 0.85, 15)
    elif choix == "3":
        return Magicien(nom, 30, 40)
    elif choix == "4":
        return Agent(nom, 40, 6)  


def jouer(heros: Personnage, labyrinthe: Labyrinthe, lumiere: bool) -> None:
    """Jalon 1 : la boucle de jeu, le joueur se déplace à la main.
    Tant que le héros est vivant :
      - afficher la vue du héros (labyrinthe.decrire) ou, en mode lumiere, toute la carte (labyrinthe.afficher),
        puis le héros (print(heros)) ;
      - lire une touche : choisir("Déplacement (z/q/s/d), x pour quitter : ", list(DIRECTIONS) + ["x"]) ;
      - calculer la case de destination grâce à DIRECTIONS, puis appeler entrer_case() ;
      - si le héros est entré : il change de position ; si c'est la SORTIE -> VICTOIRE !
    Si le héros meurt : GAME OVER."""
    position = labyrinthe.get_depart()
    while heros.get_pv() > 0:
        if lumiere:
                labyrinthe.afficher(position)
        if not lumiere:
            labyrinthe.decrire(position)
        print(heros)
        deplacement = choisir("Déplacement (z/q/s/d), x pour quitter : ", list(DIRECTIONS) + ["x"])
        if deplacement == "x":
            print("Vous quittez")
            return
        l, c = position
        _, dl, dc = DIRECTIONS[deplacement]
        nouvelle_position = (l + dl, c + dc)
        if entrer_case(heros, labyrinthe, nouvelle_position):
            position = nouvelle_position
            if labyrinthe.get_case(*position) == SORTIE:
                print("VICTOIRE ! Vous avez trouvé la sortie !")
                return
    else:
        print("GAME OVER !")

def main() -> None:
    print("=== L'Évasion du Donjon ===")
    mode = choisir("1. Jouer seul   2. Jouer seul (mode lumière)   3. Utiliser un agent\n> ",["1", "2", "3"])
    niveau = choisir("1. Niveau 1   2. Niveau 2\n> ", ["1", "2"])
    if mode in ("1", "2"):
        jouer(choisir_heros(), labyrinthe, lumiere=(mode == "2"))
    else:
        choix_agent = choisir("3. Agent : plus court chemin   4. Agent : chemin sûr\n> ",["3", "4"])
    if niveau == "1":
        labyrinthe = Labyrinthe("niveaux/niveau1.txt")
    else:
        labyrinthe = Labyrinthe("niveaux/niveau2.txt")
    if mode in ("1", "2"):
        jouer(choisir_heros(), labyrinthe, lumiere=(mode == "2"))
    elif choix_agent == "3":
        heros = choisir_heros()
        agent = Agent(heros, labyrinthe)
        chemin = agent.plus_court_chemin()
        if chemin:
            print("Chemin trouvé :")
            for l, c in chemin:
                print(f"  ({l}, {c})")
        else:
            print("Aucun chemin trouvé.")
    elif choix_agent == "4":
        heros = choisir_heros()
        agent = Agent(heros, labyrinthe)
        chemin = agent.plus_court_chemin()
        if chemin:
            pv_restants = agent.pv_au_pire(chemin)
            print(f"PV restants à la sortie : {pv_restants}")
        else:
            print("Aucun chemin trouvé.")


if __name__ == "__main__":
    main()
