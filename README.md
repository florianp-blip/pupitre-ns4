# Norrbro

Une page web pour lire et piloter un Nord Stage 4 relié en USB. Toute l'appli tient dans un seul fichier : `pupitre-ns4.html`. Les autres (`sw.js`, `manifest.webmanifest`, `icones`) servent seulement à ouvrir la version en ligne sans réseau et à l'installer.

Version 2.6, du 27 décembre 2026. L'appli s'appelait « Pupitre » : son adresse et le nom du fichier n'ont pas changé.

## L'ouvrir

En ligne, avec Google Chrome : https://florianp-blip.github.io/pupitre-ns4/

Ouverte une fois en ligne, cette adresse marche ensuite **sans Internet**, avec toutes tes données : voir « Sans Internet » plus bas.

Ensuite, branche le Nord Stage 4 en USB et accepte l'accès MIDI. L'écran tactile marche sur un ordinateur ou une tablette Android ou Windows avec Chrome. Safari sur iPad et iPhone ne donne pas accès au MIDI.

## Ce qu'elle fait

- **Mon Nord** : les programmes du Nord, à lire, chercher et lancer. Puis faders, réglages, effets, scènes et Master Clock. Une section ou une couche A, B, C éteinte est grisée, mais reste utilisable. « Décrire un son » laisse Claude choisir les réglages, puis joue une démo.
- **Concert** : setlists. Chaque morceau ouvre son programme, ou plusieurs à changer en jouant, sa scène, son tempo, sa session de boucles, son beat, sa page de samples, sa partition et son instantané du Nord. Les pistes du looper restent à l'écran.
- **Écoute** : écoute ta carte son et trouve la tonalité, les notes à jouer et le tempo. Écrit la grille de ce qu'elle entend. Peut rendre muettes les notes hors tonalité. La tonalité reste affichée en haut dans tous les onglets.
- **Looper** : jusqu'à six pistes de boucles, en notes ou en audio.
- **Beat** : une boîte à rythmes, seize styles et neuf kits, avec basse et synthé, au même tempo que le looper. Complexité, force, breaks et son d'ensemble se règlent d'un geste. Elle peut aussi jouer les kits de ton Boss RC-500. « Mes beats » garde ceux que tu fais.
- **Samples** : seize carrés par page, quatre pages, pour enregistrer un instrument ou importer tes sons, puis les lancer au doigt, à la souris ou au clavier.
- **Partitions** : tes PDF en pleine page. Un clic à droite pour la page d'après, un clic à gauche pour celle d'avant. Les flèches et les pédales tourne-page marchent aussi.
- **Exercices** : « Mon plan » pour un entraînement suivi, les accords en douze tons, et « Oreille vers main » pour rejouer des phrases à l'oreille.
- **Métronome** : la pastille du tempo, en haut à droite, dans tous les onglets.
- **Réglages** : liaison avec le Nord, noms des notes (do ré mi ou C D E), sauvegarde complète, numéro de version et mises à jour.

## Décrire un son

1. Onglet Mon Nord, « Décrire un son » : écris le son que tu veux, puis « Demander à Claude ». L'application Claude s'ouvre avec la demande déjà écrite. Envoie-la. Sans l'application, passe par claude.ai et colle la demande.
2. Claude répond avec un bloc de réglages. Copie-le.
3. Reviens dans Norrbro, « Coller et régler le Nord ». « Avant » et « Ce son » comparent les deux. « Garder en instantané » le range.

- Lis d'abord ton Nord (onglet Mon Nord, « Programmes ») : Claude choisit alors parmi tes vrais programmes, tes pianos et tes échantillons.
- Pour ajuster : « Retoucher le son actuel », ou continue la discussion avec Claude et copie sa nouvelle réponse.
- « Écouter une démo » joue une phrase sur le Nord : celle que Claude a composée pour ce son, ou une autre au choix. « Avant » et « Ce son » reprennent la même phrase. Dès que tu joues, elle s'arrête.
- L'octave, la hauteur de l'oscillateur et le partage du clavier ne se règlent pas ainsi. Un modèle de piano précis ou un échantillon vient du programme de départ.
- Pour garder le son dans le Nord lui-même, utilise son bouton Store.
- La demande contient ta description et les noms de tes programmes et de tes sons. Elle part chez Claude quand tu l'envoies.

## Mon plan

- **Où** : onglet Exercices, « Mon plan ».
- **Le créer** : ton but (les accords, l'impro, un concert, un peu de tout), tes jours, la durée d'une séance, et jusqu'à quand. L'estimation « semaine par semaine » se corrige avec ton vrai rythme.
- **La séance** s'enchaîne toute seule. Une note jouée lance l'exercice suivant : les mains restent au clavier. « J'ai 10 minutes » raccourcit celle du jour.
- **Le parcours** : seize étapes, du II-V-I à deux notes à l'anatole sans fondamentale à 144. Les tonalités arrivent quatre par quatre. Une tonalité est acquise après deux passages justes au tempo de l'étape. Si c'est trop dur, le tempo baisse, puis remonte.
- **Ce qui est acquis** revient en révision après 2, 5, 10, 21 puis 45 jours.
- **Déjà au point ?** « Passer le test » : quatre tonalités au hasard valident l'étape.
- **Improviser** : l'ordinateur joue la basse et les accords. Norrbro compte combien de fois tu tombes sur une note de l'accord quand il change.
- **Préparer un concert** : les morceaux de ta setlist. Tu notes chacun, les moins sûrs reviennent d'abord. La dernière semaine suit l'ordre du concert.
- **Rappels** : « Mettre dans mon agenda » crée un fichier pour Calendrier ou Google Agenda.

## Le métronome et le 1

- Touche la pastille du tempo, en haut à droite. La bande de lumière bat tout en haut de l'écran : ambre sur le 1, verte sur les autres temps.
- Il suit ce qui mène : la boucle, sinon Beat, sinon le son écouté. Si la musique s'arrête, il continue.
- **« C'est le 1 »**, ou la touche U : appuie sur le premier temps, le métronome, la boucle et Beat s'y calent. −1 et +1 décalent d'un temps.
- Norrbro cherche aussi le 1 tout seul, d'après les changements d'accords et la batterie. Avec une batterie seule il se trompe souvent : il demande alors de vérifier.

## Sans Internet

- **Où** : onglet Réglages, « Sans Internet ». « Prêt » : l'adresse s'ouvre même sans réseau, avec toutes tes données.
- Avec du réseau, c'est toujours la dernière version qui s'ouvre. S'il manque ou s'il est trop lent, Norrbro ouvre sa copie au bout de trois secondes au plus.
- **L'installer** : « Installer l'appli », ou l'icône au bout de la barre d'adresse de Chrome. Elle a alors son icône et sa propre fenêtre. Les données sont les mêmes que dans l'onglet.
- « Mettre à jour » télécharge toute la page avant de la remplacer. Si le réseau lâche, tu gardes la version que tu as.
- « Décrire un son » a toujours besoin d'Internet.
- Avant un concert : ouvre Norrbro une fois en ligne, puis coupe le Wi-Fi et vérifie qu'il s'ouvre.

## Mes beats

- **Où** : onglet Beat, en haut à droite.
- Donne un nom, « Garder ce beat ». Il garde tout : motifs, kit, sons, réglages, basse, synthé et tempo.
- **« Garder les changements »** remplace le beat gardé. **« Garder à part »** en fait un deuxième.
- Un beat modifié que tu remplaces sans le garder reste dans « Non gardés », en bas de la liste. Les cinq derniers y sont.
- Un son importé sur une ligne de batterie n'est pas gardé avec le beat : il ne reste que jusqu'à la fermeture de la page.

## Beat : le jeu et le son d'ensemble

- **Jeu** : glisse le point. À droite plus de coups, en haut plus fort. Au centre, le motif est joué comme il est écrit. « Écrire dans le motif » garde le résultat.
- **Breaks** (longueur et fréquence), **Swing** et **Humain** s'ajoutent sans toucher au motif.
- **Toute la batterie** : volume, hauteur, durée, grave, aigu, saturation, réverbe et écho pour l'ensemble, en plus des réglages de chaque ligne. L'export WAV les garde.

## Enregistrer un sample

- **Où** : onglet Samples, « Enregistrer », ou touche un carré vide.
- Joue : l'entrée où l'instrument est branché bouge. Choisis-la.
- **Début** : au premier son, tout de suite, ou sur le 1 pour une boucle d'une à huit mesures, à la bonne longueur.
- **Ensuite** : glisse le début et la fin, écoute, choisis le carré.
- Sur Mac, Chrome n'entend que les entrées 1 et 2 d'une carte.

## Sauvegarde complète

- **Où** : onglet Réglages, « Tes données ».
- Un seul fichier contient tout : réglages, setlists, plan, boucles et sessions, samples, kits du RC-500, partitions. La taille de chaque partie est affichée, et tu peux en décocher.
- « Reprendre une sauvegarde » remplace ce qui est là, ici ou sur un autre ordinateur. Rien n'est effacé avant que tout soit copié.
- Range le fichier ailleurs que sur l'ordinateur : effacer les données de Chrome efface aussi celles de Norrbro.

## Le looper

- **Pistes** : A et B au départ, jusqu'à six, de A à F. Chacune a quatre carrés, sa propre longueur et son propre volume. Une seule joue à la fois. En lancer une autre la fait partir à la fin de la boucle, à la fin de la mesure ou tout de suite, au choix. Un second appui annule.
- **Ajouter ou retirer une piste** : « Pistes », − et +, même pendant que ça joue. Seule la dernière piste se retire, et seulement si elle est vide. Les carrés changent alors de numéro, pas de contenu. Une session en mémoire garde son nombre de pistes.
- Un carré vide enregistre. Le même carré, pendant la prise, la termine. Un carré plein se coupe ou revient.
- **Carré plein** : choisis ce que fait un appui. Couper, Overdub (jouer par-dessus), Remplacer (refaire la prise) ou Copier (vers un autre carré, sur la même piste ou une autre).
- **Tonalité** : affiche la tonalité entendue, et sort un clavier en bas avec ses touches allumées.
- **Boucle** : un temps de plus ou de moins, moitié, double.
- **Tempo** : se change en direct, même avec des prises audio, sans changer la hauteur du son. « Caler maintenant » prend le tempo du son écouté. « Suivre » garde les boucles avec la musique qui joue, en se fiant surtout à la batterie.
- **Clic** : se coupe complètement, décompte compris.
- **Mémoire** : garde plusieurs sessions de boucles, à rouvrir ou à supprimer.
- **Exporter** : une piste en WAV ou en MP3, ou les prises séparées pour Logic Pro.
- Au clavier : la rangée des chiffres pour les carrés, Espace pour lire et arrêter, flèches haut et bas pour changer de piste, R ou une pédale tourne-page pour le prochain carré libre, Retour arrière pour annuler.

## Oreille vers main

- **Où** : onglet Exercices, bouton « Oreille vers main ».
- Norrbro joue une courte phrase, sur le Nord ou sur l'ordinateur. Rejoue-la dans l'octave que tu veux et à ton rythme : seules les notes comptent.
- Douze niveaux, de deux notes voisines au II-V-I en croches avec du chromatisme. Trois phrases justes du premier coup font monter, deux ratées de suite font redescendre.
- Une phrase ratée revient une fois. Les intervalles qui te résistent reviennent plus souvent.
- Sans réponse, la phrase est rejouée toute seule : les mains restent au clavier.
- Au clavier de l'ordinateur : Espace ou une pédale tourne-page pour réécouter, N pour passer, Échap pour arrêter.

## La tonalité, toujours en haut

- **Le bouton** : à côté du tempo, dans tous les onglets, et en haut de l'écran en concert. Il montre la tonalité trouvée. Son voyant est vert quand l'appli écoute.
- **Écouter** : appuie dessus, puis choisis « Carte son », « Micro » ou « Ce que je joue ». Il faut quelques secondes. Le volet montre aussi les notes à jouer et l'accord entendu.
- **Jusqu'à quand** : l'écoute continue d'un onglet à l'autre et en concert, jusqu'à « Arrêter ». Lancée depuis Écoute, elle continue aussi. Elle fait une pause pendant l'enregistrement d'un sample.
- **Le tempo** : cette écoute ne change ni le métronome, ni le looper. Pour qu'ils suivent la musique, il y a toujours le bouton du tempo et « Suivre ».
- **Garder, corriger** : « Garder cette tonalité » la fixe, « ou plutôt » propose les plus proches, « Choisir moi-même » donne toute la liste.
- En concert, la recherche repart de zéro à chaque morceau.

## Relevé de grille

- **Où** : onglet Écoute, bouton « Relevé de grille ». La grille s'écrit dès que l'écoute est lancée.
- Un accord par demi-mesure au plus. Elle se relit sans cesse : une mesure mal comprise au début peut se corriger toute seule.
- **Corriger** : touche une mesure, choisis un des accords proposés ou écris le tien. Tu peux aussi ajouter ou supprimer une mesure.
- **Mesures mal coupées** : « Regrouper par 2 », « Couper en 2 », ou décale les barres d'un temps.
- **Quand le morceau tourne** : « garder un tour » compare tous les tours entendus et n'en garde qu'un, plus juste.
- Si le looper ou Beat tourne, le relevé prend leurs mesures.
- « Travailler dans Exercices » ajoute la grille à tes grilles. Elle est aussi disponible dans les setlists.
- C'est un point de départ à vérifier à l'oreille, surtout sur un morceau chargé ou une basse qui se promène.

## Les kits du RC-500

- Les kits déjà sortis du RC-500 restent dans Norrbro. **Où** : onglet Beat, « Kits RC-500 », ou en bas de la liste « Kit ».
- L'extraction a été retirée en 2.4.1. Son code reste dans l'historique de ce dépôt, dans la version 2.4.
- **Dans Beat** : les kits s'ajoutent à la liste. Touche le nom d'une piste pour lui donner un autre son du kit. Changer de style garde ton kit.
- **Dans Samples** : seize sons d'un kit se placent d'un coup dans une page vide.
- **Emporter** : les kits s'exportent en WAV, pour Logic Pro. « Reprendre un export » les remet dans Norrbro, ici ou sur un autre ordinateur. La sauvegarde complète les contient aussi.

## En concert

- Passer en concert ne coupe pas la boucle, sauf si le morceau demande une autre session.
- Changer de morceau arrête la boucle, puis ouvre la session du morceau. Ce que tu as enregistré sans le mettre en mémoire y est rangé d'abord, sous « Concert : » et le titre du morceau.
- **Le beat du morceau** s'ouvre à son tempo et attend. Le gros bouton ou la touche T le lance et l'arrête. Dans la setlist, « Garder le beat en cours » garde celui de l'onglet Beat sous le titre du morceau.
- **Les samples du morceau** : les carrés de sa page se jouent au doigt, ou avec Maj et leur touche.
- **La partition du morceau** s'affiche à côté des commandes, ou en pleine page (« Pleine page »). Sur un écran étroit, elle s'ouvre avec « Partition en grand ». Le choix reste le même d'un morceau à l'autre.
- **Tourner les pages** : la même touche ou pédale que pour le morceau suivant. À la dernière page, appuie une deuxième fois pour passer au morceau suivant. N y passe tout de suite.
- **Plusieurs programmes dans un morceau** : dans la setlist, « + Autre » à côté de Programme, jusqu'à huit. Donne-leur un nom de scène (couplet, solo). En concert, un gros bouton pour chacun ; celui du Nord s'allume aussi si tu changes de programme sur le clavier. Deux parties sur le même programme peuvent ne changer que la scène, sans rien recharger.
- L'instantané du Nord et la scène choisis en haut du morceau ne concernent que son premier programme.
- Une boucle enregistrée par le câble USB change de son avec le programme : fige-la, ou donne-lui sa propre couche du Nord.
- Touches : flèche haut ou A pour la piste A, flèche bas ou B pour la piste B, C à F pour les suivantes, P et O pour le programme suivant ou précédent du morceau, S pour arrêter ou relancer, R pour enregistrer, la rangée des chiffres pour les carrés, T pour lancer ou arrêter Beat, Maj et une touche de Samples pour un carré, Espace ou flèche droite pour la page ou le morceau suivant, flèche gauche pour revenir, N pour passer tout de suite au morceau suivant.
- Pour une pédale : onglet Concert, « Touches et pédale », « Ajouter », puis appuie dessus. « Programme suivant, puis morceau suivant » suffit pour tout le concert avec une seule pédale.

## À savoir

- Pour les effets, les types et les modèles, le Nord doit être sur « CC & NRPN » (Shift + Program 7, page 7).
- Le Nord Stage 4 n'envoie pas de son par USB. Les prises audio passent par une carte son.
- Une prise faite par le câble USB contient des notes, pas du son. « Figer » la transforme en audio, pour l'exporter ou changer de programme.
- Pour « Suivre », place le micro près de la batterie et écoute la boucle au casque.
- Un MP3 est plus léger, un WAV tourne plus proprement en boucle.
- Les notes muettes demandent « Local Control » sur Off (Shift + Program 7, page 1), à chaque allumage du Nord.
- Programmes, boucles, setlists, samples, kits du RC-500 et partitions restent dans le navigateur de chacun : rien n'est envoyé en ligne, sauf la demande que tu envoies toi-même à Claude dans « Décrire un son ». Pense à la sauvegarde complète (Réglages).

## Merci

Application personnelle, sans lien avec Clavia ni Boss. Numéros de contrôleurs : midi.guide (CC BY-SA 4.0). Valeurs des sélecteurs et liste des ondes : ns4mcp de gbulfon (licence MIT). Lecture des programmes : ns4decode de Randy et guyd789 (licence MIT), via OpenNord. Lecteur de partitions : pdf.js 4.10.38 de Mozilla (licence Apache 2.0, voir `LICENSE-pdfjs.txt`).
