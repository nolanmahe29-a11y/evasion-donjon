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
