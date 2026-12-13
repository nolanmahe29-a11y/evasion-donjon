"""JALON 2 : un agent qui connaît toute la carte et joue tout seul (toujours un Guerrier)."""
import math
import time

from guerrier import Guerrier
from monstre import BESTIAIRE, creer_monstre
from labyrinthe import Labyrinthe, POTION, SORTIE
from jeu import entrer_case
from noeud import Noeud


class Agent:
    def __init__(self, heros: Guerrier, labyrinthe: Labyrinthe) -> None:
        self._heros: Guerrier = heros
        self._labyrinthe: Labyrinthe = labyrinthe

    def construire_arbre(self, a_eviter: list[tuple[int, int]] | None = None) -> Noeud:
        """Construit l'arbre de tous les chemins possibles depuis le départ, en évitant les murs.
        Les cases de a_eviter sont traitées comme des murs.
        Retourne la racine de l'arbre."""
        racine = Noeud(self._labyrinthe.get_depart())
        visitees = [racine.get_position()]  # liste des positions déjà visitées (pour éviter les cycles)
        file = [racine]
        while file:
            noeud = file.pop(0)
            position = noeud.get_position()
            for voisin in self._labyrinthe.voisins(position):
                if voisin not in visitees and (a_eviter is None or voisin not in a_eviter):
                    visitees.append(voisin)
                    enfant = Noeud(voisin)
                    noeud.ajouter_enfant(enfant)
                    file.append(enfant)
        return racine

    def chercher_sortie(self, racine: Noeud) -> Noeud | None:
        """Parcours en largeur de l'arbre, comme affichage_largeur() au TD9-10, mais au lieu d'afficher
        chaque nœud, on s'arrête au premier nœud qui est sur la SORTIE et on le retourne.
        None si la sortie n'est pas dans l'arbre."""
        file = [racine]
        while file:
            noeud = file.pop(0)
            if self._labyrinthe.get_case(*noeud.get_position()) == SORTIE:
                return noeud
            for enfant in noeud.get_enfants():
                file.append(enfant)
        return None

    def plus_court_chemin(
        self, a_eviter: list[tuple[int, int]] | None = None
    ) -> list[tuple[int, int]]:
        """Construit l'arbre, cherche le nœud de la sortie, puis remonte de parent en parent
        jusqu'à la racine. Les cases de a_eviter sont considérées comme des murs."""
        racine = self.construire_arbre(a_eviter)
        sortie = self.chercher_sortie(racine)
        if sortie is None:
            return []
        chemin = []
        noeud = sortie
        while noeud is not None:
            chemin.append(noeud.get_position())
            noeud = noeud.get_parent()
        chemin.reverse()
        return chemin

    def suivre(self, chemin: list[tuple[int, int]], pause: float = 0.2) -> None:
        """Joue le chemin pour de vrai, case par case, avec entrer_case() (les mêmes règles que le joueur),
        en affichant toute la carte à chaque pas (time.sleep(pause) pour avoir le temps de voir).
        S'arrête si le héros meurt ou atteint la sortie."""
        for l, c in chemin:
            case = self._labyrinthe.get_case(l, c)
            if case in BESTIAIRE:
                monstre = creer_monstre(case)
                print(f"Combat contre {monstre.get_nom()} ({monstre.get_pv()} PV, {monstre.get_degats_max()} dégâts max)")
            elif case == POTION:
                print("Potion trouvée !")
            elif case == SORTIE:
                print("Sortie atteinte !")
            entrer_case(self._heros, self._labyrinthe, (l, c))
            self._labyrinthe.afficher((l, c))
            time.sleep(pause)
            if self._heros.get_pv() <= 0:
                print("Le héros est mort...")
                return

    # ---------------- Étape 6 : le chemin sûr ----------------

    def pertes_au_pire(self, symbole: str) -> int:
        """PV perdus par le guerrier contre ce monstre si le monstre frappe toujours au maximum.
        Le guerrier frappe en premier : il lui faut tours = math.ceil(pv_du_monstre / force) coups,
        donc le monstre riposte (tours - 1) fois, de (degats_max - armure) à chaque fois (jamais négatif).
        Exemple : contre un Dragon -> 35."""
        monstre = creer_monstre(symbole)
        tours = math.ceil(monstre.get_pv() / self._heros.get_force())
        degats = max(0, monstre.get_degats_max() - self._heros.get_armure())
        return (tours - 1) * degats

    def pv_au_pire(self, chemin: list[tuple[int, int]]) -> int:
        """PV restants à la sortie si on suit ce chemin « au pire » :
        un monstre enlève ses pertes au pire, une potion rend 15 PV (sans dépasser le maximum).
        Retourne 0 si le guerrier meurt en route."""
        pv = self._heros.get_pv()
        cases_consommees: set[tuple[int, int]] = set()
        for l, c in chemin:
            case = self._labyrinthe.get_case(l, c)
            position = (l, c)
            if position not in cases_consommees and case in BESTIAIRE:
                pv -= self.pertes_au_pire(case)
                cases_consommees.add(position)
            elif position not in cases_consommees and case == POTION:
                pv = min(pv + 15, self._heros.get_pv_max())
                cases_consommees.add(position)
            if pv <= 0:
                return 0
        return pv
