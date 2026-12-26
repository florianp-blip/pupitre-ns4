# Norrbro

Une page web pour lire et piloter un Nord Stage 4 relié en USB. Toute l'appli tient dans un seul fichier : `pupitre-ns4.html`.

Version 2.1, du 26 décembre 2026. L'appli s'appelait « Pupitre » : son adresse et le nom du fichier n'ont pas changé.

## L'ouvrir

En ligne, avec Google Chrome : https://florianp-blip.github.io/pupitre-ns4/

Ou sans Internet : télécharge `pupitre-ns4.html` et ouvre-le avec Chrome.

Ensuite, branche le Nord Stage 4 en USB et accepte l'accès MIDI. L'écran tactile marche sur un ordinateur ou une tablette Android ou Windows avec Chrome. Safari sur iPad et iPhone ne donne pas accès au MIDI.

## Ce qu'elle fait

- **Nord** : faders, réglages, effets, scènes et Master Clock. Une section ou une couche A, B, C éteinte est grisée, mais reste utilisable.
- **Programmes** : lecture des programmes du Nord.
- **Concert** : setlists. Chaque morceau ouvre son programme, sa scène, son tempo, sa session de boucles et son instantané du Nord. Les pistes A et B du looper restent à l'écran.
- **Écoute** : trouve la tonalité, les notes à jouer et le tempo. Peut rendre muettes les notes hors tonalité.
- **Looper** : deux pistes de boucles, en notes ou en audio.
- **Beat** : une boîte à rythmes, seize styles et neuf kits, avec basse et synthé, au même tempo que le looper.
- **Samples** : seize carrés par page, quatre pages, pour lancer tes propres sons au doigt, à la souris ou au clavier.
- **Partitions** : tes PDF en pleine page. Un clic à droite pour la page d'après, un clic à gauche pour celle d'avant. Les flèches et les pédales tourne-page marchent aussi.
- **Accords** : exercices.
- **Réglages** : liaison avec le Nord, copie des données, numéro de version et mises à jour.

## Le looper

- **Pistes A et B** : quatre carrés chacune, sa propre longueur et son propre volume. Une seule joue à la fois. Lancer l'autre la fait partir à la fin de la boucle, à la fin de la mesure ou tout de suite, au choix. Un second appui annule.
- Un carré vide enregistre. Le même carré, pendant la prise, la termine. Un carré plein se coupe ou revient.
- **Carré plein** : choisis ce que fait un appui. Couper, Overdub (jouer par-dessus), Remplacer (refaire la prise) ou Copier (vers un autre carré, sur l'une ou l'autre piste).
- **Tonalité** : affiche la tonalité entendue, et sort un clavier en bas avec ses touches allumées.
- **Boucle** : un temps de plus ou de moins, moitié, double.
- **Tempo** : se change en direct, même avec des prises audio, sans changer la hauteur du son. « Caler maintenant » prend le tempo du son écouté. « Suivre » garde les boucles avec la musique qui joue, en se fiant surtout à la batterie.
- **Clic** : se coupe complètement, décompte compris.
- **Mémoire** : garde plusieurs sessions de boucles, à rouvrir ou à supprimer.
- **Exporter** : une piste en WAV ou en MP3, ou les prises séparées pour Logic Pro.
- Au clavier : la rangée des chiffres pour les carrés, Espace pour lire et arrêter, flèches haut et bas pour lancer A ou B, R ou une pédale tourne-page pour le prochain carré libre, Retour arrière pour annuler.

## En concert

- Passer en concert ne coupe pas la boucle, sauf si le morceau demande une autre session.
- Changer de morceau arrête la boucle, puis ouvre la session du morceau. Ce que tu as enregistré sans le mettre en mémoire y est rangé d'abord, sous « Concert : » et le titre du morceau.
- Touches : flèche haut ou A pour la piste A, flèche bas ou B pour la piste B, S pour arrêter ou relancer, R pour enregistrer, la rangée des chiffres pour les carrés, Espace ou flèche droite pour le morceau suivant, flèche gauche pour le précédent.
- Pour une pédale : onglet Concert, « Touches et pédale », « Ajouter », puis appuie dessus.

## À savoir

- Pour les effets, les types et les modèles, le Nord doit être sur « CC & NRPN » (Shift + Program 7, page 7).
- Le Nord Stage 4 n'envoie pas de son par USB. Les prises audio passent par une carte son.
- Une prise faite par le câble USB contient des notes, pas du son. « Figer » la transforme en audio, pour l'exporter ou changer de programme.
- Pour « Suivre », place le micro près de la batterie et écoute la boucle au casque.
- Un MP3 est plus léger, un WAV tourne plus proprement en boucle.
- Les notes muettes demandent « Local Control » sur Off (Shift + Program 7, page 1), à chaque allumage du Nord.
- Programmes, boucles, setlists, samples et partitions restent dans le navigateur de chacun : rien n'est envoyé en ligne. La copie des données (Réglages) ne contient ni les boucles, ni les samples, ni les partitions.

## Merci

Application personnelle, sans lien avec Clavia. Numéros de contrôleurs : midi.guide (CC BY-SA 4.0). Valeurs des sélecteurs et liste des ondes : ns4mcp de gbulfon (licence MIT). Lecture des programmes : ns4decode de Randy et guyd789 (licence MIT), via OpenNord. Lecteur de partitions : pdf.js 4.10.38 de Mozilla (licence Apache 2.0, voir `LICENSE-pdfjs.txt`).
