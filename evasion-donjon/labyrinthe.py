import os
from turtle import position
from colorama import Fore, Style, just_fix_windows_console
from monstre import BESTIAIRE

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
        """Vue du héros dans le noir : il ne voit que les cases juste autour de lui (carré 3 x 3)."""
        l, c = position
        print("Vous êtes ici :")

        # Les 3 lignes autour du héros : au-dessus (l-1), la sienne (l), en dessous (l+1)
        # (range s'arrête AVANT l+2, donc on obtient bien l-1, l, l+1)
        for ligne in range(l - 1, l + 2):
            texte = ""
            # Les 3 colonnes : à gauche (c-1), la sienne (c), à droite (c+1)
            for colonne in range(c - 1, c + 2):
                texte += self._symbole(ligne, colonne, position)
            print(texte)

    def afficher(self, position_heros: tuple[int, int]) -> None:
        """Vue du héros en mode lumière : toute la carte, en couleur."""

        # On parcourt toutes les lignes de la grille...
        for ligne in range(len(self._grille)):
            texte = ""
            # ...et toutes les colonnes de cette ligne
            for colonne in range(len(self._grille[ligne])):
                texte += self._symbole(ligne, colonne, position_heros)
            print(texte)

    def _symbole(self, l: int, c: int, position_heros: tuple[int, int]) -> str:
        """Le symbole à afficher pour la case (l, c) : en couleur si c'est le héros, sinon selon le contenu de la case."""
        if (l, c) == position_heros:
            return Fore.RED + "H" + Style.RESET_ALL # Fore.Couleur = couleur du texte, Style.RESET_ALL = on revient à la couleur par défaut
        case = self.get_case(l, c)
        if case == MUR:
            return Fore.WHITE + "#" + Style.RESET_ALL
        elif case == SORTIE:
            return Fore.GREEN + "S" + Style.RESET_ALL
        elif case == POTION:
            return Fore.MAGENTA + "P" + Style.RESET_ALL
        elif case in BESTIAIRE:
            return Fore.YELLOW + case + Style.RESET_ALL
        else:
            return "." # c'est un point sans couleur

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
