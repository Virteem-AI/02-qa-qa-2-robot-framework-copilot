# Script vidéo - QA-2

## Alignement avec `New_training_content.md`

"Ce script s'appuie sur la section `Translation cheat sheet: TypeScript → Python → Robot Framework`, qui explique comment les mêmes concepts de test se traduisent entre Playwright TypeScript, Playwright Python et Robot Framework."

"Il reprend aussi les principes de `Script — Ensuring Quality and Compliance` : un test doit être pertinent, fiable, indépendant, lisible, maintenable, rapide et traçable. Le framework SAFE reste applicable, même avec une syntaxe keyword-driven."

## Concept couvert

"Ce Hands On couvre la transposition des principes QA vers Robot Framework. Le concept clé est que la stratégie de test reste la même même si le framework change : on veut toujours des tests lisibles, fiables, traçables et centrés sur le comportement."

"Robot Framework apporte une approche keyword-driven. Les tests deviennent plus proches d'un langage métier, ce qui facilite la lecture par des profils QA, PDA ou business analysts."

"Il faut bien distinguer deux niveaux. Les Test Cases décrivent les scénarios métier : 'Add Task And Verify It Appears'. Les Keywords décrivent les actions réutilisables : 'Add Task', 'Clear Tasks', 'Task Should Be Visible'. Cette séparation rend la suite plus maintenable."

"Copilot est utile pour générer cette structure, mais il faut contrôler le niveau d'abstraction. Si les keywords sont trop techniques, ils perdent l'intérêt de Robot Framework. S'ils sont trop vagues, ils deviennent difficiles à maintenir."

## Mise en situation

"Nous reprenons l'application TaskFlow. Les parcours fonctionnels sont les mêmes que dans l'exercice précédent : chargement de page, ajout de tâche, priorité, mark done, suppression et filtrage."

"La différence est dans la forme du test. Avec Robot Framework, on cherche à produire des scénarios lisibles et des keywords réutilisables."

"À l'écran, montrez rapidement l'application, puis expliquez que les actions utilisateur seront exprimées en mots-clés. Par exemple, remplir le champ titre et cliquer sur Add peut devenir un keyword `Add Task`."

"Expliquez aussi la valeur du rapport Robot Framework. Le rapport HTML rend les résultats lisibles et partageables, ce qui est très utile dans un contexte QA ou acceptance testing."

## Démonstration du début

"Je lance l'application Flask, puis je crée un fichier `tests/robot/taskflow.robot`. Je demande à Copilot de structurer le fichier avec les sections Settings, Variables, Test Cases et Keywords."

"Je vérifie ensuite que les noms de tests et de keywords décrivent clairement les actions métier : `Add Task`, `Mark Task As Done`, `Task Should Be Visible`."

"Montrez la structure du fichier `.robot`. Commencez par `*** Settings ***`, puis `*** Variables ***`, puis `*** Test Cases ***`, puis `*** Keywords ***`. Expliquez brièvement le rôle de chaque section."

"Quand Copilot génère le fichier, faites une pause sur les assertions. Vérifiez que les tests lisent bien le contenu attendu, le nombre d'éléments ou la classe `done`, et pas seulement que la page ne plante pas."

"Montrez ensuite l'exécution avec `robot --outputdir results tests/robot/taskflow.robot`. Expliquez que le rapport est une partie importante du workflow, car il permet de communiquer les résultats."

## Consignes pour l'exercice

"Vous devez générer les premiers tests Robot Framework, les relire avec les mêmes critères SAFE, puis exécuter la suite pour produire le rapport HTML."

"Votre objectif n'est pas seulement d'avoir des tests qui passent, mais d'obtenir une suite lisible par une personne qui n'a pas écrit le code de l'application."

## Erreurs fréquentes à mentionner

"Première erreur : créer des keywords trop proches du DOM, par exemple `Click Css Button Primary`. Il vaut mieux utiliser un vocabulaire métier : `Submit Task Form` ou `Delete Task`."

"Deuxième erreur : utiliser `Sleep` partout. Robot Framework et Browser Library disposent d'attentes plus robustes. Quand un `Sleep` est nécessaire dans l'exercice, expliquez pourquoi et limitez son usage."

"Troisième erreur : ne pas nettoyer les données entre les tests. Des tests d'acceptance doivent rester indépendants."

## Conclusion

"Ce Hands On montre que Copilot peut s'adapter à différents frameworks, mais que la stratégie de test reste le point central. La valeur de Robot Framework est la lisibilité et la collaboration entre profils techniques et non techniques."

"Le réflexe à retenir : utilisez Copilot pour accélérer l'écriture, mais gardez la maîtrise du vocabulaire métier et de la qualité des assertions."
