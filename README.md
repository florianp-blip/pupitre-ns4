# Pupitre

Une page web pour lire et piloter un Nord Stage 4 relié en USB. Tout tient dans un seul fichier : `pupitre-ns4.html`.

## L'ouvrir

En ligne, avec Google Chrome sur ordinateur : https://florianp-blip.github.io/pupitre-ns4/

Ou sans Internet : télécharge `pupitre-ns4.html` et ouvre-le avec Chrome.

Ensuite, branche le Nord Stage 4 en USB et accepte l'accès MIDI.

## Ce qu'elle fait

- **Nord** : faders, réglages, scènes et Master Clock. Les barres d'une section éteinte sont grisées.
- **Programmes** : lecture des programmes du Nord.
- **Concert** : setlists.
- **Écoute** : trouve la tonalité, les notes à jouer et le tempo, et règle le Nord ou le looper sur ce tempo. Peut rendre muettes les notes hors tonalité.
- **Looper** : boucles MIDI ou audio. La vue live montre un carré par prise ; la vue détaillée donne tous les réglages.
- **Accords** : exercices.

## Le looper en live

- Un carré vide enregistre. Le même carré, pendant la prise, la termine. Un carré plein se coupe ou revient.
- Pendant une prise, choisir un autre carré vide enchaîne la prise suivante.
- Au clavier : la rangée des chiffres pour les carrés, Espace pour lire et arrêter, R ou une pédale tourne-page pour le prochain carré libre, Retour arrière pour annuler.

## À savoir

- Le Nord Stage 4 n'envoie pas de son par USB. Les prises audio passent par une carte son.
- « Ce que j'écoute » a besoin d'une entrée qui reçoit le son de l'ordinateur, par exemple une carte son qui renvoie sa sortie.
- Les notes muettes demandent « Local Control » sur Off (Shift + Program 7, page 1), à chaque allumage du Nord.
- Programmes, boucles et setlists restent dans le navigateur de chacun : rien n'est envoyé en ligne.
