# Journal d'utilisation de l'IA (prompt log) - L'Évasion du Donjon

Binôme : Nolan Mahe(A) - Aloïs Oreac (B)
Outil(s) d'IA utilisé(s) : (ex. Copilot, Claude, ChatGPT... dans VS Code ou dans le navigateur)
**AGENTS.md donné à l'IA (OBLIGATOIRE)** : comment ? (ex. lu automatiquement par Copilot / copié en CLAUDE.md /
collé au début de chaque conversation ChatGPT)
Dans notre cas, nous avons fait en sorte que Copilot lise agents.md automatiquement. Nous avons fait le choix d'utiliser Copilot car il est directement intégrer dans vs code.

> Une entrée par échange **significatif** avec l'IA, écrite **au fil de l'eau** et committée avec le code
> concerné. Le plus important : ce que vous avez **gardé**, **rejeté**, **vérifié** et **appris**.
> Signalez aussi ce que vous avez codé **sans IA**.

---
## Initialisation des personnages
La partie initialisation des personnages a été faite par nous sans IA.

## Entrée 1 - AAAA-MM-JJ - Titre court (auteur : A ou B)

- **Objectif** : Je comprenais pas pourquoi le test de la couleur pour le G ne fonctionnait pas et j'ai donc demandais a colipot 
- **Prompt** (copier le prompt exact) :
1 er prompt :
Je souhaite maintenant travailler sur la classe Labyrinthe dans labyrinthe.py.

Le labyrinthe est stocké dans un fichier texte et doit être transformé en grille (liste de listes de caractères).

Aide-moi à compléter progressivement les méthodes suivantes :

init() : lire le fichier et repérer la position H du départ ;
get_depart() ;
get_case() : retourner "#" si les coordonnées sont en dehors de la grille ;
vider_case() ;
decrire() : afficher uniquement les directions accessibles depuis une position ;
afficher() : afficher toute la carte avec les couleurs de colorama et la position actuelle du héros.
Je veux comprendre comment parcourir une liste de listes et gérer les coordonnées.
Commence uniquement par init(), explique-moi le fonctionnement et attends ma validation avant de passer à la méthode suivante.

Prompt suivant :
Je ne comprend pas coment faire le teste de labyrinthe pour vérifier la couleur le code est bon mais quans je lance rien ne se passe
  ...
  ```
- **Résultat** : ce que l'IA a produit (résumé, fichiers modifiés): 

J’ai lancé py tests.py : ton test du labyrinthe est bien dans tests.py, mais il ne s’exécute pas jusqu’au bout pour deux raisons :

L’import du labyrinthe échoue : No module named 'colorama'. Le Python utilisé ne trouve pas cette bibliothèque, dont labyrinthe.py a besoin. Dans VS Code, essaie de sélectionner l’interpréteur Python de ton projet avec Ctrl+Maj+P → Python: Select Interpreter, puis relance le test.
Juste avant, un ancien test affiche KO pour Merlin. Il commence avec 12 mana ; après une attaque qui coûte 5, il lui en reste 7, donc sa deuxième attaque fait encore 12 dégâts — pas 2. Ce KO est indépendant du test du labyrinthe

- **Gardé / rejeté** : ce que j'ai accepté, ce que j'ai refusé, et pourquoi :
j'ai accepté d'appliquer les conseils de copilot pour voir ce qui allez changer 
- **Vérifié** : comment j'ai vérifié (assert, partie jouée, débogueur...) :
une fois la manip fait j'ai revérifier avec le test.py et cette fois le lettre G en rouge ets bien apparue 
- **Appris** : ce que j'ai compris grâce à cet échange : 
J'ai compris que j'avais pas bien fait l'étape sur le interpréteur mais j'ai maintenant compris pourquoi cela ne marchait pas et qu'il fallait sélectionner l'interpréteur anaconda pour que colorama fonctionne 

---

## Entrée 2 - AAAA-MM-JJ - Codé sans IA : ...

- **Ce que j'ai codé moi-même** :
- **Difficulté rencontrée et comment je l'ai résolue** :

---

## Bilan du jalon 1 (fin du TD13-14)

- Ce que l'IA nous a fait gagner :
- Ce qu'elle a mal fait / ce qu'on a dû corriger :

## Bilan du jalon 2 (fin du TD15-16)

- Ce que l'IA nous a fait gagner :
- Ce qu'elle a mal fait / ce qu'on a dû corriger :








Prompt ia Jalon 2:
D'où vient le probleme dans notre main => utilisation de l'ia
Objetcif :  Trouver notre erreur dans le main lorsqu'on veut bouger car ça ne marche pas
Prompt : Nous ne comprenons pas pourquoi le déplacement ne marche pas. D'où vient le probleme ? Es-ce sur le dl/dc ?
Résultat : 
Oui, le problème vient du déballage dans main.py, pas des valeurs de dl et dc : chaque direction contient trois éléments (nom, déplacement de ligne, déplacement de colonne), mais le code n’en récupérait que deux. Cela provoquait une erreur dès la première touche de déplacement.

Gardé / rejeté : Donc on a répéré le probleme il manque un élément nom devant donc on garde cette explication et on va faire la modification 

Vérifié: après avoir fait la modification en rajoutant _, pour récupérer la donner mais pas l'utiliser car c'est juste du texte on obtient _, dl, dc = DIRECTIONS[deplacement] et le déplacement refonctionne 

Appris: Cela nous a appris a bien vérifié la forme des données et meme si une valeurs nous emble inutile tant qu'elle est la il faut la mettre pour éviter les erreurs 







Prompt ia Jalon 2:
D'où vient le probleme dans notre main => utilisation de l'ia
Objetcif :  Trouver notre erreur dans le main lorsqu'on lance le jeu et qu'on ne voit pas les monstre et qu'en mode lumiere la map ne s'affiche pas.
Prompt : Lorsque je lance le main et que je mets jouer en lumiere je ne vois pas les monstres et la carte ne rafraichie pas et pareil lorsque je met pas en lumiere je peux allez au bout sans croiser de monstre pourquoi ?
Résultat : 
Il y a deux problèmes d’affichage dans labyrinthe.py :

La fonction _symbole affiche les murs, la sortie et les potions, mais renvoie . pour les autres cases. Les monstres (G, K, D) sont donc invisibles, en mode lumière comme dans la vue rapprochée.
En mode lumière, jouer affiche la carte une seule fois avant les déplacements : elle ne se rafraîchit pas ensuite.
Pour les rencontres, entrer_case lance bien un combat quand le héros entre sur une case monstre. J’ai vérifié les deux cartes actuelles : aucune route vers la sortie ne permet d’éviter tous les monstres. Donc, si tu atteins la sortie sans voir le message de combat, vérifie que tu lances bien cette version du jeu et le niveau attendu.

Je n’ai pas modifié le code, puisque tu demandais pourquoi.

Gardé / rejeté : On garde ce que dit l'IA  

Vérifié: L'ia avait juste, après avoir vérifié et fait les changement dans la fonction symbole les monstre s'affichent bien sur la carte et en faisant en sorte que l'appel afficher de la carte soit dans la boucle plutot que avant on a réussi à ce que la carte se rafraichissent bien.

Appris: On a appris que il faut bien mettre l'affichage de la carte dans la boucle après chaque déplacement pour qu'elle se mette à jour.
On a également appris qu'il faut bien suivre le trajet et les cases traversées pour réaliser si il y a un problème d’affichage ou qu'il s'agissent d'un problème de collision ou de combat.

