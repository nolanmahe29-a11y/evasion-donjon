import os
from turtle import position


from colorama import Fore, Style, just_fix_windows_console

just_fix_windows_console()   
print(Fore.RED + "G" + Style.RESET_ALL)  # pour que les couleurs marchent dans le terminal Windows

# Les symboles de la carte
MUR = "#"
VIDE = "."
DEPART = "H"
SORTIE = "S"
POTION = "P"

# touche -> (nom de la direction, déplacement en ligne, déplacement en colonne)
DIRECTIONS: dict[str, tuple[str, int, int]] = {
    "z": ("nord", -1, 0),
    "s": ("sud", 1, 0),
    "q": ("ouest", 0, -1),
    "d": ("est", 0, 1),
}


class Labyrinthe:
    """Une grille de caractères lue dans un fichier texte (voir le dossier niveaux/).
    Une position est un tuple (ligne, colonne) ; la case en haut à gauche est (0, 0)."""

    def __init__(self, chemin_fichier: str) -> None:
        # chemin pris depuis le dossier de ce fichier : marche même si Python est lancé ailleurs
        chemin_fichier = os.path.join(os.path.dirname(os.path.abspath(__file__)), chemin_fichier)
        self._grille: list[list[str]] = []
        with open(chemin_fichier, encoding="utf-8") as fichier:
            for ligne in fichier:
                if ligne.strip() != "":                          # on ignore les lignes vides
                    self._grille.append(list(ligne.rstrip("\n")))  # une ligne = une liste de caractères
        self._depart: tuple[int, int] = (0, 0)
        for l in range(len(self._grille)):
            for c in range(len(self._grille[l])):
                if self._grille[l][c] == DEPART:
                    self._depart = (l, c)
                    self._grille[l][c] = VIDE


    def get_depart(self) -> tuple[int, int]:
        return self._depart

    def get_case(self, l: int, c: int) -> str:
        """Le contenu de la case (l, c). En dehors de la grille : on fait comme si c'était un mur."""
        if 0 <= l < len(self._grille) and 0 <= c < len(self._grille[l]):
            return self._grille[l][c]
        return MUR

    def vider_case(self, l: int, c: int) -> None:
        """La case devient un couloir (monstre vaincu, potion bue)."""
        self._grille[l][c] = VIDE

    def decrire(self, position: tuple[int, int]) -> None:
        """Vue du héros, qui ne voit que immédiatement autour de sa case. Exemple d'affichage :
        Les passages possibles sont : nord, sud."""
        l, c = position
        print("Vous êtes ici :")
        for dl in range(-1, 2):
            ligne = ""
            for dc in range(-1, 2):
                case = self.get_case(l + dl, c + dc)
                if (dl, dc) == (0, 0):
                    ligne += Fore.GREEN + "@" + Style.RESET_ALL
                elif case == MUR:
                    ligne += Fore.WHITE + "#" + Style.RESET_ALL
                elif case == SORTIE:
                    ligne += Fore.YELLOW + "S" + Style.RESET_ALL
                elif case == POTION:
                    ligne += Fore.MAGENTA + "P" + Style.RESET_ALL
                elif case in ("G", "K", "D"):
                    ligne += Fore.RED + case + Style.RESET_ALL
                else:
                    ligne += "."
            print(ligne)

    def afficher(self, position_heros: tuple[int, int]) -> None:
        """Vue du héros, en mode lumière : affichage de toute la carte, en couleur (héros @ en vert, monstres en rouge...)."""
        for l in range(len(self._grille)):
            ligne = ""
            for c in range(len(self._grille[l])):
                case = self.get_case(l, c)
                if (l, c) == position_heros:
                    ligne += Fore.GREEN + "@" + Style.RESET_ALL
                elif case == MUR:
                    ligne += Fore.WHITE + "#" + Style.RESET_ALL
                elif case == SORTIE:
                    ligne += Fore.YELLOW + "S" + Style.RESET_ALL
                elif case == POTION:
                    ligne += Fore.MAGENTA + "P" + Style.RESET_ALL
                elif case in ("G", "K", "D"):
                    ligne += Fore.RED + case + Style.RESET_ALL
                else:
                    ligne += "."
            print(ligne)

    # ---------------- Jalon 2 ----------------

    def voisins(self, position: tuple[int, int]) -> list[tuple[int, int]]:
        """Les cases voisines (nord, sud, ouest, est) qui ne sont pas des murs."""
        l, c = position
        voisins = []
        # Les 4 cases autour : haut, bas, gauche, droite
        for case in [(l - 1, c), (l + 1, c), (l, c - 1), (l, c + 1)]: # on regarde les 4 cases autour de nous
          if self.get_case(case[0], case[1]) != MUR: 
            voisins.append(case) # on ajoute la case à la liste des voisins si ce n'est pas un mur
        return voisins
