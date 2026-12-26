# Pupitre

Une page web pour lire et piloter un Nord Stage 4 relié en USB. Toute l'appli tient dans un seul fichier : `pupitre-ns4.html`.

Version 2.1, du 26 décembre 2026.

## L'ouvrir

En ligne, avec Google Chrome : https://florianp-blip.github.io/pupitre-ns4/

Ou sans Internet : télécharge `pupitre-ns4.html` et ouvre-le avec Chrome.

Ensuite, branche le Nord Stage 4 en USB et accepte l'accès MIDI. L'écran tactile marche sur un ordinateur ou une tablette Android ou Windows avec Chrome. Safari sur iPad et iPhone ne donne pas accès au MIDI.

## Ce qu'elle fait

- **Nord** : faders, réglages, effets, scènes et Master Clock. Une section ou une couche A, B, C éteinte est grisée, mais reste utilisable.
- **Programmes** : lecture des programmes du Nord.
- **Concert** : setlists.
- **Écoute** : trouve la tonalité, les notes à jouer et le tempo. Peut rendre muettes les notes hors tonalité.
- **Looper** : deux pistes de boucles, en notes ou en audio.
- **Batterie** : sort les kits d'un Boss RC-500 et joue avec, calée sur le looper.
- **Accords** : exercices.
- **Réglages** : liaison avec le Nord, copie des données, numéro de version et mises à jour.

## Le looper

- **Pistes A et B** : quatre carrés chacune, sa propre longueur et son propre volume. Une seule joue à la fois. Lancer l'autre la fait partir à la fin de la boucle, à la fin de la mesure ou tout de suite, au choix. Un second appui annule.
- Un carré vide enregistre. Le même carré, pendant la prise, la termine. Un carré plein se coupe ou revient.
- **Boucle** : un temps de plus ou de moins, moitié, double.
- **Tempo** : se change en direct, même avec des prises audio, sans changer la hauteur du son. « Caler maintenant » prend le tempo du son écouté. « Suivre » garde les boucles avec la musique qui joue, en se fiant surtout à la batterie.
- **Clic** : se coupe complètement, décompte compris.
- **Mémoire** : garde plusieurs sessions de boucles, à rouvrir ou à supprimer.
- **Exporter** : une piste en WAV ou en MP3, ou les prises séparées pour Logic Pro.
- Au clavier : la rangée des chiffres pour les carrés, Espace pour lire et arrêter, flèches haut et bas pour lancer A ou B, R ou une pédale tourne-page pour le prochain carré libre, Retour arrière pour annuler.

## La batterie

- **Sortir les sons** : le RC-500 ne donne pas ses sons de batterie par USB. Pupitre les lui fait jouer un par un en MIDI pendant qu'il s'enregistre lui-même, puis ouvre son disque, reconnaît chaque kit, découpe et range les sons. L'onglet guide pas à pas. Compte 26 minutes pour les 16 kits, sans carte son.
- **Changer de kit** : tout seul si ASSIGN1 relie CC#80 à KIT sur le RC-500, sinon à la main avec « Kit par kit ». Si le RC-500 n'a pas changé de kit, Pupitre le voit et le dit.
- **Jouer** : onze rythmes et trois motifs libres, une ou deux mesures, swing, trois forces par case. Espace pour lire et arrêter.
- **Avec le looper** : la batterie suit les pistes A et B, leur tempo et leurs mesures, et entre dans l'export WAV ou MP3. Lancée seule d'abord, elle continue sans trou quand une boucle démarre. Elle ne suit pas une boucle libre tant que ses temps ne sont pas comptés.
- **Emporter** : les kits s'exportent en WAV, pour Logic Pro ou pour les reprendre sur un autre ordinateur.

## À savoir

- Pour les effets, les types et les modèles, le Nord doit être sur « CC & NRPN » (Shift + Program 7, page 7).
- Le Nord Stage 4 n'envoie pas de son par USB. Les prises audio passent par une carte son.
- Une prise faite par le câble USB contient des notes, pas du son. « Figer » la transforme en audio, pour l'exporter ou changer de programme.
- Pour « Suivre », place le micro près de la batterie et écoute la boucle au casque.
- Un MP3 est plus léger, un WAV tourne plus proprement en boucle.
- Les notes muettes demandent « Local Control » sur Off (Shift + Program 7, page 1), à chaque allumage du Nord.
- Programmes, boucles, setlists et kits de batterie restent dans le navigateur de chacun : rien n'est envoyé en ligne.

## Merci

Application personnelle, sans lien avec Clavia ni Boss. Numéros de contrôleurs : midi.guide (CC BY-SA 4.0). Valeurs des sélecteurs et liste des ondes : ns4mcp de gbulfon (licence MIT). Lecture des programmes : ns4decode de Randy et guyd789 (licence MIT), via OpenNord.
