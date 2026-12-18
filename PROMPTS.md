# Journal d'utilisation de l'IA (prompt log) - L'Évasion du Donjon

Binôme : Nolan Mahe(A) - Aloïs Oreac (B)
Répartition du code 50/50

Outil(s) d'IA utilisé(s) : Copilot

**AGENTS.md donné à l'IA (OBLIGATOIRE)** : comment ?

Dans notre cas, nous avons fait en sorte que Copilot lise agents.md automatiquement. Nous avons fait le choix d'utiliser Copilot car il est directement intégrer dans vs code.

> Une entrée par échange **significatif** avec l'IA, écrite **au fil de l'eau** et committée avec le code
> concerné. Le plus important : ce que vous avez **gardé**, **rejeté**, **vérifié** et **appris**.
> Signalez aussi ce que vous avez codé **sans IA**.

---
## Initialisation des personnages

La partie initialisation des personnages a été faite par nous sans IA.

## Entrée 1 - 2026-12-07 - Couleur (auteur B)

- **Objectif** : Je comprenais pas pourquoi le test de la couleur pour le G ne fonctionnait pas et j'ai donc demandais a colipot
- **Prompt**  :

Je ne comprend pas coment faire le teste de labyrinthe pour vérifier la couleur, le code est bon mais quans je lance rien ne se passe

- **Résultat** : ce que l'IA a produit :

J’ai lancé tests.py : ton test du labyrinthe est bien dans tests.py, mais il ne s’exécute pas jusqu’au bout pour deux raisons :

L’import du labyrinthe échoue : No module named 'colorama'. Le Python utilisé ne trouve pas cette bibliothèque, dont labyrinthe.py a besoin. Dans VS Code, essaie de sélectionner l’interpréteur Python de ton projet avec Ctrl+Maj+P → Python: Select Interpreter, puis relance le test.
Juste avant, un ancien test affiche KO pour Merlin. Il commence avec 12 mana ; après une attaque qui coûte 5, il lui en reste 7, donc sa deuxième attaque fait encore 12 dégâts — pas 2. Ce KO est indépendant du test du labyrinthe

- **Gardé / rejeté** : ce que j'ai accepté, ce que j'ai refusé, et pourquoi :

j'ai accepté d'appliquer les conseils de copilot pour voir ce qui allez changer 

- **Vérifié** : comment j'ai vérifié  :
une fois la manip fait j'ai revérifier avec le test.py et cette fois le lettre G en rouge ets bien apparue 
- **Appris** : ce que j'ai compris grâce à cet échange : 
J'ai compris que j'avais pas bien fait l'étape sur le interpréteur mais j'ai maintenant compris pourquoi cela ne marchait pas et qu'il fallait sélectionner l'interpréteur anaconda pour que colorama fonctionne 

---

## Entrée 2 - 2026-12-07 - Codé sans IA : ...

- **Ce que j'ai codé moi-même** :
Archer,Guerrier,magicien,monstre,test,noeud,main et un peu jeu et labyrinthe
- **Difficulté rencontrée et comment je l'ai résolue** : Les probleme qu'on a eu on les a demandé a l'ia il sont donc détailler dans les entrée 

---

## Entrée 3 - 2026-12-11 - Déplacement dans main.py (auteur : A)

D'où vient le probleme dans notre main => utilisation de l'ia

- **Objectif** : Trouver notre erreur dans le main lorsqu'on veut bouger car ça ne marche pas
- **Prompt** : Nous ne comprenons pas pourquoi le déplacement ne marche pas. D'où vient le probleme ? Es-ce sur le dl/dc ?
- **Résultat** :

Oui, le problème vient du déballage dans main.py, pas des valeurs de dl et dc : chaque direction contient trois éléments (nom, déplacement de ligne, déplacement de colonne), mais le code n’en récupérait que deux. Cela provoquait une erreur dès la première touche de déplacement.

- **Gardé / rejeté** : Donc on a répéré le probleme il manque un élément nom devant donc on garde cette explication et on va faire la modification

- **Vérifié** : après avoir fait la modification en rajoutant _, pour récupérer la donner mais pas l'utiliser car c'est juste du texte on obtient _, dl, dc = DIRECTIONS[deplacement] et le déplacement refonctionne

- **Appris** : Cela nous a appris a bien vérifié la forme des données et meme si une valeurs nous emble inutile tant qu'elle est la il faut la mettre pour éviter les erreurs

---

## Entrée 4 - 2026-12-11 - Affichage de la carte et des monstres (auteur : B)

D'où vient le probleme dans notre main => utilisation de l'ia

- **Objectif** : Trouver notre erreur dans le main lorsqu'on lance le jeu et qu'on ne voit pas les monstre et qu'en mode lumiere la map ne s'affiche pas.
- **Prompt** : Lorsque je lance le main et que je mets jouer en lumiere je ne vois pas les monstres et la carte ne rafraichie pas et pareil lorsque je met pas en lumiere je peux allez au bout sans croiser de monstre pourquoi ?
- **Résultat** :

Il y a deux problèmes d’affichage dans labyrinthe.py :

La fonction _symbole affiche les murs, la sortie et les potions, mais renvoie . pour les autres cases. Les monstres (G, K, D) sont donc invisibles, en mode lumière comme dans la vue rapprochée.
En mode lumière, jouer affiche la carte une seule fois avant les déplacements : elle ne se rafraîchit pas ensuite.
Pour les rencontres, entrer_case lance bien un combat quand le héros entre sur une case monstre. J’ai vérifié les deux cartes actuelles : aucune route vers la sortie ne permet d’éviter tous les monstres. Donc, si tu atteins la sortie sans voir le message de combat, vérifie que tu lances bien cette version du jeu et le niveau attendu.

Je n’ai pas modifié le code, puisque tu demandais pourquoi.

- **Gardé / rejeté** : On garde ce que dit l'IA

- **Vérifié** : L'ia avait juste, après avoir vérifié et fait les changement dans la fonction symbole les monstre s'affichent bien sur la carte et en faisant en sorte que l'appel afficher de la carte soit dans la boucle plutot que avant on a réussi à ce que la carte se rafraichissent bien.

- **Appris** : On a appris que il faut bien mettre l'affichage de la carte dans la boucle après chaque déplacement pour qu'elle se mette à jour.
On a également appris qu'il faut bien suivre le trajet et les cases traversées pour réaliser si il y a un problème d’affichage ou qu'il s'agissent d'un problème de collision ou de combat.

---

## Bilan du jalon 1 (fin du TD13-14)

- Ce que l'IA nous a fait gagner : Elle nous a aidés à repérer le problème d'interpréteur qui empêchait l'import de colorama, à comprendre le déballage des directions dans main.py, et à trouver pourquoi les monstres ne s'affichaient pas et pourquoi la carte ne se rafraîchissait pas.
- Ce qu'elle a mal fait / ce qu'on a dû corriger : Dans la réponse sur la couleur du labyrinthe, l'IA a aussi signalé un ancien KO du test de Merlin, indépendant du problème demandé. Il a fallu distinguer ce diagnostic secondaire et vérifier les conseils avec les tests et l'affichage du jeu.

## Entrée 5 - 2026-12-11 - Aides pour l'agent (auteur : A )

**Objectif** :Essayer de bien comprendre comment l'agent va fonctionner
**Prompt** :
Peux-tu expliquer comment l'agent doit choisir les cases dans le labyrinthe ?
Explique le principe simplement, sans modifier le code.
- **Résultat** : L'agent part de la position de départ, explore les cases voisines accessibles sans revisiter les mêmes cases et organise l'exploration dans un arbre. Une file permet de traiter les cases dans l'ordre de leur découverte.
- **Gardé / rejeté** : Nous avons retenu l'explication de l'exploration des cases et de l'arbre. Aucun changement de code n'était demandé dans cet échange.
- **Vérifié** : Pas de vérification technique à ce stade, puisque le prompt demandait une explication sans modification.
- **Appris** : Un agent doit garder la trace des cases déjà visitées pour ne pas tourner en boucle et pouvoir retrouver un chemin.

## Entrée 6 - 2026-12-11 - Aides pour l'agent 2 (auteur : A )

**Objectif** :Essayer de bien comprendre comment la fonction chemin le plus sûr va marcher
**Prompt** :
Peux-tu nous aider à comprendre et a faire la fonction chemin le plus sûr dans agent.py ?
- **Résultat** : L'IA a expliqué que `pv_au_pire(chemin)` évalue les PV restants sur un chemin donné, mais ne cherche pas elle-même un chemin sûr. Il faut donc comparer les chemins possibles selon les PV qui resteraient, puis retenir le meilleur.Puis elle nous a proposer une solution
- **Gardé / rejeté** : Nous avons gardé la distinction entre évaluer un chemin existant et rechercher un chemin sûr. On a également gardé la propositon faite.
- **Vérifié** : Après les modifications de l'agent, les tests ont été exécutés et le mode « chemin le plus sûr » a atteint la sortie.
- **Appris** : Une fonction qui évalue un chemin ne le choisit pas automatiquement : la recherche doit comparer plusieurs chemins.

## Entrée 7 - 2026-12-11 - Aides pour l'agent 3 (auteur : B )
**Objectif** :Essayer de bien comprendre comment la méthode de déplacement de l'agent est utiliser
**Prompt** :
Concretement comment fonctionne le déplacement de l'agent et comment faire la fonction dans agent.py ?
Utilise uniquement des boucles, conditions, listes et dictionnaires,
comme dans les exemples vus en cours.
- **Résultat** : L'agent doit parcourir les cases du chemin trouvé, mettre à jour sa position et traiter les cases traversées. La recherche utilise une liste pour mémoriser les cases à explorer et éviter de revisiter les mêmes positions.Ensuite l'ia nous a proposer une solution.
- **Gardé / rejeté** : Nous avons gardé la solution proposer basée sur des listes et des boucles, conforme à ce qu'on a déja vues en cours.
- **Vérifié** : Le déplacement de l'agent a ensuite été testé dans le jeu ; lors d'une vérification ultérieure, il a atteint la sortie avec le chemin le plus sûr.
- **Appris** : Le calcul d'un chemin et son exécution sont deux étapes distinctes : l'agent doit ensuite suivre les positions du chemin en mettant à jour son état.

## Entrée 8 - 2026-12-13 - Choix mode de jeu (auteur : A )

**Objectif** :Essayer de comprendre pourquoi le le choix pour l'agent ne marche pas
**Prompt** :
Regarde dans le main j'ai fait un choix 3 pour décider si on  veut jouer avec l'agent en plus des 2 chois de base puis des choix 4 et 5 pour chemin plus sur et chemin plus court mais lorsque je prend le choix 5 ça bug tu sais pourquoi ? Mais ne modifie pas le main juste dis moi.
- **Résultat** : L'IA a expliqué que le choix du mode de jeu, du niveau, du héros puis de l'action de l'agent devait être séparé. Le menu utilisait des valeurs incompatibles avec les conditions, et l'agent devait être créé avec un héros et le labyrinthe. À ce moment-là, l'évaluation de l'agent était conçue pour un Guerrier.
- **Gardé / rejeté** : Nous avons gardé la séparation entre le choix du héros et celui de l'agent, ainsi que l'idée de réserver le mode agent au Guerrier tant que ses calculs utilisent sa force et son armure.
- **Vérifié** : Le menu et le mode agent ont ensuite été corrigés ; les tests et un lancement du mode « chemin le plus sûr » ont confirmé que l'agent pouvait atteindre la sortie.
- **Appris** : Le héros est le personnage contrôlé, tandis que l'agent est le contrôleur : ce sont deux rôles différents qui ne doivent pas être confondus dans le menu.

## Entrée 9 - 2026-12-13 - Aides pour l'agent 4 (auteur : B )
**Objectif** :Essayer de debuger l'agent qui ne fonctionne pas pour chemin le plus sur
**Prompt** :
Quand je lance le main en choisissant 4.chemin le plus sur en utilisant l'agent, une erreur apparait
Peux-tu expliquer l'erreur et propose uniquement les lignes à changer dans agent.py.
- **Résultat** : Le test révélait une erreur `NameError` : `construire_arbre()` appelait `File()`, qui n'était ni défini ni importé. La méthode ne retournait pas non plus la racine de l'arbre, ce qui empêchait `chercher_sortie()` de recevoir le résultat attendu. Le parcours a été corrigé pour utiliser une liste comme file FIFO et retourner la racine.
- **Gardé / rejeté** : Nous avons gardé la correction avec une liste pour le parcours et le retour de la racine ; aucun élément rejeté n'est indiqué dans l'échange.
- **Vérifié** : Après la correction, `tests.py` s'est terminé sans erreur ni message `KO`.
- **Appris** : Une erreur de nom (`File` non défini) et l'absence d'une valeur de retour peuvent empêcher le parcours de l'agent de fonctionner, même si d'autres tests passent.


## Entrée 10 - 2026-12-17 - Vérification des consignes (auteur : A )
**Objectif** :Vérifier si notre code suit bien les consignes tu projet et qu'on a pas fait du hors sujet
**Prompt** :
Peux-tu vérifier si notre code respecte les consignes du TD13-16 ?
Ne modifie aucun fichier pour l'instant.
Explique uniquement les différences entre le code actuel et les consignes.
- **Résultat** : L'analyse a relevé plusieurs écarts avec le sujet, notamment que la recherche du chemin sûr n'utilisait pas l'algorithme demandé avec le paramètre `a_eviter`. Elle a aussi signalé des points à vérifier dans la structure du dépôt, l'affichage des directions accessibles et les tests.
- **Gardé / rejeté** : Nous avons retenu les écarts liés aux exigences du sujet et demandé ensuite les corrections correspondantes. Les parties déjà conformes n'ont pas été changées volontairement.
- **Vérifié** : Après les corrections, les tests ont passé et le mode agent sûr a atteint la sortie du niveau 2 après avoir écarté le plus court chemin dangereux.
- **Appris** : Comparer le code à chaque étape du sujet permet de repérer une solution qui fonctionne mais ne suit pas exactement l'algorithme demandé.


## Bilan du jalon 2 (fin du TD15-16)

- Ce que l'IA nous a fait gagner : Elle nous a aidés à diagnostiquer les problèmes de parcours de l'agent et de menu, à comprendre le calcul du chemin sûr, à vérifier les exigences du sujet et tout simplement à faire agent.py presque entierement. Les corrections ont notamment permis à l'agent d'atteindre la sortie en évitant un chemin dangereux.
- Ce qu'elle a mal fait / ce qu'on a dû corriger : Une première approche du chemin sûr ne suivait pas exactement l'algorithme demandé par le sujet ; il a fallu reprendre la recherche pour utiliser `a_eviter` dans `plus_court_chemin()`. Il a aussi fallu clarifier que le mode agent était prévu pour un Guerrier et corriger le parcours qui appelait `File()` sans définition.
