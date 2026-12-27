# Norrbro

Une page web pour lire et piloter un Nord Stage 4 relié en USB. Toute l'appli tient dans un seul fichier : `pupitre-ns4.html`.

Version 2.3, du 27 décembre 2026. L'appli s'appelait « Pupitre » : son adresse et le nom du fichier n'ont pas changé.

## L'ouvrir

En ligne, avec Google Chrome : https://florianp-blip.github.io/pupitre-ns4/

Ou sans Internet : télécharge `pupitre-ns4.html` et ouvre-le avec Chrome.

Ensuite, branche le Nord Stage 4 en USB et accepte l'accès MIDI. L'écran tactile marche sur un ordinateur ou une tablette Android ou Windows avec Chrome. Safari sur iPad et iPhone ne donne pas accès au MIDI.

## Ce qu'elle fait

- **Nord** : faders, réglages, effets, scènes et Master Clock. Une section ou une couche A, B, C éteinte est grisée, mais reste utilisable. « Décrire un son » laisse Claude choisir les réglages.
- **Programmes** : lecture des programmes du Nord.
- **Concert** : setlists. Chaque morceau ouvre son programme, sa scène, son tempo, sa session de boucles et son instantané du Nord. Les pistes A et B du looper restent à l'écran.
- **Écoute** : trouve la tonalité, les notes à jouer et le tempo. Écrit la grille de ce qu'elle entend. Peut rendre muettes les notes hors tonalité.
- **Looper** : deux pistes de boucles, en notes ou en audio.
- **Beat** : une boîte à rythmes, seize styles et neuf kits, avec basse et synthé, au même tempo que le looper. Elle peut aussi jouer les kits de ton Boss RC-500.
- **Samples** : seize carrés par page, quatre pages, pour lancer tes propres sons au doigt, à la souris ou au clavier.
- **Partitions** : tes PDF en pleine page. Un clic à droite pour la page d'après, un clic à gauche pour celle d'avant. Les flèches et les pédales tourne-page marchent aussi.
- **Accords** : exercices d'accords en douze tons, et « Oreille vers main » pour rejouer des phrases à l'oreille.
- **Réglages** : liaison avec le Nord, copie des données, numéro de version et mises à jour.

## Décrire un son

1. Onglet Nord, « Décrire un son » : écris le son que tu veux, puis « Demander à Claude ». L'application Claude s'ouvre avec la demande déjà écrite. Envoie-la. Sans l'application, passe par claude.ai et colle la demande.
2. Claude répond avec un bloc de réglages. Copie-le.
3. Reviens dans Norrbro, « Coller et régler le Nord ». « Avant » et « Ce son » comparent les deux. « Garder en instantané » le range.

- Lis d'abord ton Nord (onglet Programmes) : Claude choisit alors parmi tes vrais programmes, tes pianos et tes échantillons.
- Pour ajuster : « Retoucher le son actuel », ou continue la discussion avec Claude et copie sa nouvelle réponse.
- L'octave, la hauteur de l'oscillateur et le partage du clavier ne se règlent pas ainsi. Un modèle de piano précis ou un échantillon vient du programme de départ.
- Pour garder le son dans le Nord lui-même, utilise son bouton Store.
- La demande contient ta description et les noms de tes programmes et de tes sons. Elle part chez Claude quand tu l'envoies.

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

## Oreille vers main

- **Où** : onglet Accords, bouton « Oreille vers main ».
- Norrbro joue une courte phrase, sur le Nord ou sur l'ordinateur. Rejoue-la dans l'octave que tu veux et à ton rythme : seules les notes comptent.
- Douze niveaux, de deux notes voisines au II-V-I en croches avec du chromatisme. Trois phrases justes du premier coup font monter, deux ratées de suite font redescendre.
- Une phrase ratée revient une fois. Les intervalles qui te résistent reviennent plus souvent.
- Sans réponse, la phrase est rejouée toute seule : les mains restent au clavier.
- Au clavier de l'ordinateur : Espace ou une pédale tourne-page pour réécouter, N pour passer, Échap pour arrêter.

## Relevé de grille

- **Où** : onglet Écoute, bouton « Relevé de grille ». La grille s'écrit dès que l'écoute est lancée.
- Un accord par demi-mesure au plus. Elle se relit sans cesse : une mesure mal comprise au début peut se corriger toute seule.
- **Corriger** : touche une mesure, choisis un des accords proposés ou écris le tien. Tu peux aussi ajouter ou supprimer une mesure.
- **Mesures mal coupées** : « Regrouper par 2 », « Couper en 2 », ou décale les barres d'un temps.
- **Quand le morceau tourne** : « garder un tour » compare tous les tours entendus et n'en garde qu'un, plus juste.
- Si le looper ou Beat tourne, le relevé prend leurs mesures.
- « Travailler dans Accords » ajoute la grille à tes grilles. Elle est aussi disponible dans les setlists.
- C'est un point de départ à vérifier à l'oreille, surtout sur un morceau chargé ou une basse qui se promène.

## Les kits du RC-500

- **Où** : onglet Beat, « Kits RC-500 », ou en bas de la liste « Kit ».
- **Sortir les sons** : le RC-500 ne donne pas ses sons de batterie par USB. Norrbro les lui fait jouer un par un en MIDI pendant qu'il s'enregistre lui-même, puis ouvre son disque, reconnaît chaque kit, découpe et range les sons. La page guide pas à pas. Compte 26 minutes pour les 16 kits, sans carte son.
- **Changer de kit** : tout seul si ASSIGN1 relie CC#80 à KIT sur le RC-500, sinon à la main avec « Kit par kit ». Si le RC-500 n'a pas changé de kit, Norrbro le voit et le dit.
- **Dans Beat** : les kits s'ajoutent à la liste. Touche le nom d'une piste pour lui donner un autre son du kit. Changer de style garde ton kit.
- **Dans Samples** : seize sons d'un kit se placent d'un coup dans une page vide.
- **Emporter** : les kits s'exportent en WAV, pour Logic Pro ou pour les reprendre sur un autre ordinateur.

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
- Programmes, boucles, setlists, samples, kits du RC-500 et partitions restent dans le navigateur de chacun : rien n'est envoyé en ligne, sauf la demande que tu envoies toi-même à Claude dans « Décrire un son ». La copie des données (Réglages) ne contient ni les boucles, ni les samples, ni les kits, ni les partitions.

## Merci

Application personnelle, sans lien avec Clavia ni Boss. Numéros de contrôleurs : midi.guide (CC BY-SA 4.0). Valeurs des sélecteurs et liste des ondes : ns4mcp de gbulfon (licence MIT). Lecture des programmes : ns4decode de Randy et guyd789 (licence MIT), via OpenNord. Lecteur de partitions : pdf.js 4.10.38 de Mozilla (licence Apache 2.0, voir `LICENSE-pdfjs.txt`).
