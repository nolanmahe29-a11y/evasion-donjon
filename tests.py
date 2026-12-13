"""Tests : lancer « python tests.py ». À compléter avec VOS propres tests (au moins un par classe)."""
from guerrier import Guerrier
from magicien import Magicien
from archer import Archer
from labyrinthe import Labyrinthe, MUR, VIDE
from monstre import Monstre
from agent import Agent

print("avec Conan")
conan = Guerrier("Conan", 40, 6)
conan.subir_degats(5)
assert conan.get_pv() == 37, "KO1 : l'armure doit absorber 2 dégâts"
conan.subir_degats(1)
assert conan.get_pv() == 37, "KO2 : l'armure doit absorber tous les dégâts"
conan.subir_degats(100)
assert conan.get_pv() == 0, "KO3 : les PV ne doivent pas être négatifs"
assert conan.attaquer() == 6, "KO4 : l'attaque du guerrier doit correspondre à sa force"

print("avec Merlin")
merlin = Magicien("Merlin", 30, 12)
assert merlin.attaquer() == 12, "KO1 : la boule de feu doit infliger 12 dégâts"
assert merlin.attaquer() == 12, "KO2 : il reste assez de mana pour une deuxième boule de feu"
assert merlin.attaquer() == 2, "KO3 : sans assez de mana, le magicien donne un coup de bâton"
merlin.boire_potion()
assert merlin.get_mana() == 12, "KO4 : la potion doit restaurer le mana"

# À COMPLÉTER : des tests pour Archer, Monstre, Labyrinthe...
print("avec Isidor")
isidor = Archer("Isidor", 35, 1.0, 10)
assert isidor.attaquer() == 10, "L'archer doit toucher avec une dextérité de 1"
assert isidor.get_fleches() == 9, "L'archer doit consommer une flèche"
isidor.subir_degats(100)
assert isidor.get_pv() == 0, "Les PV de l'archer ne doivent pas être négatifs"

print("avec Godfrey")
godfrey = Monstre("Godfrey", 45,2,8)
degats_godfrey = godfrey.attaquer()
assert 2 <= degats_godfrey <= 8, "Les dégâts du monstre doivent rester dans leur intervalle"


labyrinthe = Labyrinthe("niveaux/niveau1.txt")
assert labyrinthe.get_depart() == (1, 1)
assert labyrinthe.get_case(1, 1) == VIDE
assert labyrinthe.get_case(1, 2) == MUR
assert labyrinthe.voisins(labyrinthe.get_depart()) == [(2, 1)]
labyrinthe.decrire(labyrinthe.get_depart())  # doit afficher uniquement « sud »
print ("Avec le labyrinthe tout marche bien")


# Jalon 2 : enlever les # devant les lignes suivantes
print("Jalon 2")
agent = Agent(Guerrier("Agent", 40, 6), Labyrinthe("niveaux/niveau2.txt"))
assert agent.pertes_au_pire("D") == 35, "KO11 : les pertes au pire contre le dragon doivent valoir 35"
sortie = agent.chercher_sortie(agent.construire_arbre())
assert sortie is not None and sortie.profondeur() == 20, "KO12 : la sortie doit être à 20 pas"
assert len(agent.plus_court_chemin()) - 1 == 20, "KO13 : le plus court chemin doit faire 20 pas"
chemin_court = agent.plus_court_chemin()
chemin_alternatif = agent.plus_court_chemin(chemin_court[1:-1])
assert chemin_alternatif, "KO14 : un chemin alternatif doit être trouvé"
assert not any(case in chemin_court[1:-1] for case in chemin_alternatif[1:-1]), (
    "KO15 : le chemin alternatif ne doit pas repasser par les cases évitées"
)
assert agent.pv_au_pire(chemin_alternatif) > 0, "KO16 : le chemin alternatif doit être survivable"


print("Fin des tests. Se sont-ils tous bien passés ???")
