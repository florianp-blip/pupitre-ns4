# Norrbro

Une page web pour lire et piloter un Nord Stage 4 relié en USB. Toute l'appli tient dans un seul fichier : `pupitre-ns4.html`. Les autres (`sw.js`, `manifest.webmanifest`, `icones`) servent seulement à ouvrir la version en ligne sans réseau et à l'installer.

Version 3.7.45, du 31 décembre 2026. L'appli s'appelait « Pupitre » : le nom du fichier n'a pas changé.

Son adresse a changé le 28 décembre 2026. Les setlists, boucles et réglages restent attachés à l'ancienne : ils se retrouvent ici avec une sauvegarde complète, par les réglages (le point en haut à droite), « Tes données », « Reprendre une sauvegarde ».

## L'ouvrir

En ligne, avec Google Chrome sur un ordinateur, ou MIDIWeb Browser sur un iPad : https://norrbro-app.github.io/pupitre-ns4/

Ouverte une fois en ligne, cette adresse marche ensuite **sans Internet**, avec toutes tes données : voir « Sans Internet » plus bas.

Ensuite, branche le Nord Stage 4 en USB et accepte l'accès MIDI. L'écran tactile marche sur un ordinateur ou une tablette Android ou Windows avec Chrome. Sur un écran tactile, les touches sont plus grandes, et la mise en page tient compte de l'iPad, debout et couché. Safari, lui, ne donne pas accès au MIDI : voir « Sur iPad ».

## Sur iPad

- **L'ouvrir** : installe [MIDIWeb Browser](https://apps.apple.com/app/id6757226617), gratuit sur l'App Store, puis ouvre l'adresse de Norrbro dedans. Relie le Nord en USB à l'iPad.
- **Tes données** : l'iPad ne voit pas celles de l'ordinateur. Relie-les avec « Mes appareils », ou fais une sauvegarde complète sur l'un, puis « Reprendre une sauvegarde » sur l'autre.
- **Ce qui reste sur l'ordinateur** : « Son partagé », et la sauvegarde automatique dans un dossier. Sur l'iPad, fais la sauvegarde complète à la main.
- **Sans Internet** : dans MIDIWeb, sur la page de Norrbro, choisis « Make Available Offline ». Refais-le après chaque nouvelle version.
- **Avant un concert** : coupe le Wi-Fi, ferme l'appli, rouvre-la, et vérifie que Norrbro et ta setlist sont là, et que le Nord répond.

## Ce qu'elle fait

- **Mon Nord** : les programmes du Nord, à lire, chercher et lancer. Puis faders, réglages, effets, scènes et Master Clock. Une section ou une couche A, B, C éteinte est grisée, mais reste utilisable. « Décrire un son » laisse Claude choisir les réglages, puis joue une démo. « Mon ordre » range les programmes à ta façon.
- **En haut, dans tous les onglets** : l'accord que tu joues, une touche lecture/arrêt pour le métronome, Beat, les samples et la boucle, une autre pour tout, annuler et rétablir, volumes, tempo, tonalité et clavier.
- **L'accord que tu joues** s'affiche en vert dès trois notes différentes, en concert aussi. Quand tu lâches, il reste en gris quelques secondes. Deux notes ne suffisent pas à nommer un accord : rien ne s'affiche.
- **Concert** : un répertoire et des setlists qui y piochent. Chaque morceau ouvre son programme, sa scène, son tempo, sa session de boucles, son beat, sa page de samples, sa partition et son instantané du Nord. Couplet, refrain ou solo changent tout d'un appui. Un morceau se transpose, et la setlist s'imprime en « Feuille de scène ». « Vérifier » dit ce qui manque avant de jouer, et un chrono donne l'heure de fin. Les paroles et les repères défilent avec la musique. Après une coupure, le concert reprend au même endroit. Les pistes du looper restent à l'écran.
- **JamBro** (l'ancien onglet « Écoute ») : pour les jams. Il écoute les musiciens, trouve la tonalité, le tempo et la grille, annonce l'accord d'après, et montre quoi jouer, en solo ou en accompagnement. Peut rendre muettes les notes hors tonalité. La tonalité reste affichée en haut dans tous les onglets.
- **Looper** : jusqu'à six pistes de boucles, en notes ou en audio, une à la fois ou ensemble. Une phrase peut durer plusieurs tours de boucle, et un fondu termine le morceau. « Rattraper » garde ce que tu viens de jouer sans avoir enregistré, « Déroulé » enchaîne les pistes tout seul, et chaque piste a ses effets.
- **Beat** : une boîte à rythmes, seize styles et neuf kits, avec basse et synthé, au même tempo que le looper. Complexité, force, breaks et son d'ensemble se règlent d'un geste. Elle peut aussi jouer les kits de ton Boss RC-500. « Mes beats » garde ceux que tu fais.
- **Samples** : seize carrés par page, quatre pages, pour enregistrer un instrument ou importer tes sons, puis les lancer au doigt, à la souris ou au clavier. Chacun peut avoir ses effets.
- **Partitions** : tes PDF en pleine page. Un clic à droite pour la page d'après, un clic à gauche pour celle d'avant. Les flèches et les pédales tourne-page marchent aussi. « Demi-page » laisse le bas de la page sous tes yeux pendant que la suite arrive. « Annoter » pour surligner et écrire dessus.
- **Exercices** : « Mon plan » pour un entraînement suivi, les accords en seize étapes, « Oreille vers main » pour rejouer des phrases à l'oreille, et « Ralentir » pour travailler un passage d'un enregistrement.
- **Métronome** : la pastille du tempo, en haut à droite, dans tous les onglets.
- **Réglages** : ils s'ouvrent en touchant le point en haut à droite, vert quand le Nord est relié. Liaison avec le Nord, style de l'appli (Nord, Nord Stage, Graphite, Piano noir, Studio clair), noms des notes (do ré mi ou C D E), « Mes appareils » pour retrouver tes données sur ton Mac, ton iPad et ton téléphone, sauvegarde complète ou automatique, numéro de version et mises à jour.

## Ranger les programmes

- **Où** : onglet Mon Nord, « Programmes », « Réorganiser ».
- Glisse un programme à sa place, ou touche « 1er » pour le mettre en tête. Au doigt, appuie un peu longtemps avant de glisser. Les flèches du clavier marchent aussi.
- L'onglet « Mon ordre » garde cette liste, et les flèches ‹ › la suivent. Le Nord, lui, ne change pas : Norrbro ne fait que le lire.
- **Déplacer vraiment un programme** : utilise le menu Organize du Nord, puis « Relire mon Nord ». Les setlists, les parties et les instantanés suivent leur programme à sa nouvelle place, d'après son nom. Si deux programmes portent le même nom, vérifie-les toi-même.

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

## Lecture et arrêt

- **Où** : les cinq touches en haut, dans tous les onglets : « Métro », « Beat », « Sample », « Loop » et « Tout ».
- **Triangle** : un appui lance. **Vert, avec un carré** : ça joue, un appui l'arrête, et le reste continue. **« + »** : il n'y a rien à jouer encore, un appui ouvre l'onglet. « Loop » devient blanc et rouge pendant une prise.
- **« Beat »** se cale sur la boucle ou sur la musique écoutée, s'il y en a une.
- **« Sample »** relance les derniers sons qui jouaient ensemble, sinon le premier de la page. Un son réglé sur « Tant que j'appuie » se joue seulement dans Samples.
- **Appui long, au doigt** : sur « Beat », « Sample » ou « Loop », il ouvre l'onglet. Sur « Métro », il ouvre le volet du tempo. Le son ne change pas.
- **« Tout »**, ou la barre d'espace, arrête tout le son : boucles, Beat, samples, métronome, MP3, exercices. Appuie encore : ce qu'il vient d'arrêter repart. Si rien ne jouait, il lance ce que l'onglet ouvert sait jouer.
- **En concert aussi** : Espace arrête ou relance le son. Pour le morceau suivant : flèche droite, ou ta pédale.

## Annuler et rétablir

- **Où** : les deux flèches en haut, ou Cmd + Z et Maj + Cmd + Z.
- Setlists, morceaux, grilles, instantanés, samples, touches, partitions : la dernière modification revient en arrière, même une suppression. Dans Looper et Beat, les flèches annulent la dernière prise ou le dernier changement du beat.
- Ce qui a été envoyé au Nord n'est pas repris.

## Les volumes

- **Où** : le bouton aux trois curseurs, en haut. Boucles, Beat, samples, MP3 et métronome y sont côte à côte.
- **Équilibrer tout seul** : coché au départ. Ta boucle enregistrée sert de repère, et Beat, chaque sample et chaque MP3 se mettent à sa hauteur. Rien ne bouge pendant qu'un son joue.
- Les boucles du câble USB sont jouées par le Nord : leur volume se règle sur le Nord.
- **Un sample dans une boucle** : dans « Mémoire », touche un de tes samples, ou dans Samples, « Régler » puis « Mettre dans le looper ». Il va dans le prochain carré vide, avec sa hauteur, sa vitesse et son volume, sans ses effets. Il se cale sur la boucle ; un son de moins d'une seconde et demie n'est pas étiré et sonne une fois par tour.

## Au doigt

- **Changer d'onglet** : balaie l'écran vers la gauche ou la droite, d'un geste vif. Pars d'un endroit libre : sur un curseur, un carré, une touche ou une partition, rien ne se passe. Pendant une prise ou un exercice non plus.
- **Voir la taille d'un iPad depuis un ordinateur** : réglages, « Simuler un iPad 11 pouces ». Le cadre reste à 100 % ; si la fenêtre est plus petite, il défile. « Taille normale » revient à la fenêtre entière.

## Le métronome et le 1

- Touche la pastille du tempo, en haut à droite. La bande de lumière bat tout en haut de l'écran : ambre sur le 1, verte sur les autres temps. Elle s'éteint quand plus rien ne joue et qu'aucune écoute n'est en cours.
- **Le même volet lance Beat et règle le Nord** : « Régler le Nord » lui envoie le tempo affiché, « Rendre la main » lui rend le sien.
- **Le « E », à côté du BPM**, est allumé pendant une écoute. Touche-le pour arrêter l'écoute du tempo : le métronome et Beat continuent. Éteint, il relance l'écoute avec la dernière source. Quand le tempo est envoyé au Nord sans écoute, un carré le remplace : il arrête cet envoi.
- **Ouvrir Beat** : appui long sur n'importe quel bouton « Beat », en haut, dans ce volet, dans JamBro, dans le looper ou en concert. Un appui court le lance ou l'arrête. Depuis le concert, « Revenir au concert » ramène au même morceau, sans couper le beat ni la boucle.
- Il suit ce qui mène : la boucle, sinon Beat, sinon le son écouté. Si la musique s'arrête, il continue.
- **Casque ou enceinte Bluetooth** : le son y arrive un quart de seconde en retard. Norrbro en tient compte : le clic et Beat partent en avance, pour que tu les entendes sur le temps. Le Nord, lui, sonne tout de suite. S'il reste un écart, « Clic en retard ? » dans le volet du métronome le corrige, et ce réglage est retenu pour cette sortie-là.
- **Changer de sortie** : passe du casque aux haut-parleurs quand tu veux. Norrbro voit le nouveau retard et se recale en une seconde environ. Les prises audio déjà faites ne bougent pas.
- **« ÷ 2 » et « × 2 »** : si le tempo est compté deux fois trop vite ou trop lentement. Une musique écoutée et une boucle enregistrée gardent leur vitesse, seuls leurs temps sont recomptés. Le métronome ou Beat, seuls, vont vraiment deux fois moins vite ou plus vite.
- **Lancer ou arrêter le métronome** : « Métro », en haut. Le reste continue.
- **« C'est le 1 »**, ou la touche U : appuie sur le premier temps, le métronome, la boucle et Beat s'y calent. −1 et +1 décalent d'un temps.
- Norrbro cherche aussi le 1 tout seul, d'après les changements d'accords et la batterie. Avec une batterie seule il se trompe souvent : il demande alors de vérifier.

## Beat calé sur la musique

- **Dès qu'une écoute est en cours**, Beat et le looper passent tout seuls en suivi. Pour garder ton tempo, touche « Suivre » : il reste éteint jusqu'à la fin de cette écoute. Une boucle libre reste libre.
- **« Suivre l'écoute »**, dans Beat, à côté du tempo : le beat prend le tempo et le premier temps de ce que l'appli entend, puis accélère et ralentit avec. Si rien n'est écouté, la touche lance l'écoute.
- **Le 1** : Norrbro le cherche seul, surtout d'après les changements d'accords. S'il se trompe, appuie sur « C'est le 1 » quand il tombe.
- C'est le même réglage que « Suivre » dans le looper : s'il y a des boucles, elles suivent aussi.
- **Garder le tempo trouvé** : touche encore « Suivre l'écoute ». Le beat continue tout seul à ce tempo.

## Sans Internet

- Avec Chrome ou Edge, sur un ordinateur. Dans MIDIWeb, c'est différent : voir « Sur iPad ».
- **Où** : réglages (le point en haut à droite), « Sans Internet ». « Prêt » : l'adresse s'ouvre même sans réseau, avec toutes tes données.
- Avec du réseau, c'est toujours la dernière version qui s'ouvre. S'il manque ou s'il est trop lent, Norrbro ouvre sa copie au bout de trois secondes au plus.
- **L'installer** : « Installer l'appli », ou l'icône au bout de la barre d'adresse de Chrome. Elle a alors son icône et sa propre fenêtre. Les données sont les mêmes que dans l'onglet.
- « Mettre à jour » télécharge toute la page avant de la remplacer. Si le réseau lâche, tu gardes la version que tu as.
- « Décrire un son » a toujours besoin d'Internet.
- Avant un concert : ouvre Norrbro une fois en ligne, puis coupe le Wi-Fi et vérifie qu'il s'ouvre.

## Mes beats

- **Où** : onglet Beat, sous les grilles, à gauche. Au téléphone, juste après les grilles.
- Donne un nom, « Garder ce beat ». Il garde tout : motifs, kit, sons, réglages, basse, synthé et tempo.
- **« Garder les changements »** remplace le beat gardé. **« Garder à part »** en fait un deuxième.
- Un beat modifié que tu remplaces sans le garder reste dans « Non gardés », en bas de la liste. Les cinq derniers y sont.
- Un son importé sur une ligne de batterie est gardé avec le beat. Il part aussi dans la sauvegarde complète et dans « Sauver le projet ».

## Beat : le jeu et le son d'ensemble

- **Motifs A à D** : chaque style remplit les quatre. A est le rythme, B sa variante, C est plus aéré, D plus chargé.
- **Jeu** : glisse le point dans le carré. Vers la droite, plus de coups. Vers la gauche, moins. En haut plus fort, en bas plus doucement. Au centre, le motif est joué tel quel. Ta grille ne change pas.
- **Revenir à mon motif** : la batterie rejoue exactement les coups de ta grille. **Garder ce jeu dans mon motif** : les coups ajoutés s'écrivent dans la grille.
- **Mesure** : à côté du style et du kit, de 2/4 à 7/4, 5/8, 7/8, 6/8, 9/8 et 12/8. La grille change de longueur, et les motifs s'y adaptent : une mesure plus courte les coupe, une plus longue les reprend au début. Si tu reviens à la mesure d'avant sans rien changer, ton motif revient entier.
- En 6/8, 9/8 et 12/8, le tempo compte la noire pointée, et le swing ne sert plus. En 5/8 et 7/8, il compte la noire : le métronome et le looper comptent alors deux mesures à la fois.
- **Une mesure par motif** : au départ, A, B, C et D ont la même. En bas de la liste « Mesure », « Une par motif » les sépare : touche un motif, puis choisis sa mesure. En « Morceau » ou en concert, elles s'enchaînent sans trou. Le métronome et le looper prennent celle du motif choisi. Avec une boucle, le beat repart au 1 à chaque tour. « La même partout » donne aux quatre la mesure du motif affiché.
- La mesure est gardée avec le beat. Le métronome et le looper la prennent, sauf si une boucle est déjà enregistrée : elle garde alors la sienne. Un beat d'avant ce choix suit, comme toujours, les temps par mesure du looper.
- **Breaks** : toutes les 8, 4 ou 2 mesures. Ils sont écrits un par un, pour chaque famille de styles : caisse claire, trois toms, puis la crash et la grosse caisse sur le 1. Courts au milieu d'une phrase, longs à la fin, et jamais deux fois le même de suite. Le jeu « Simple » les raccourcit, « Fort » les appuie.
- **Écouter un break** : à chaque appui, le suivant. Pendant la lecture, il tombe à la fin de la mesure.
- Avec un kit du RC-500, les breaks prennent ses toms et sa crash, s'il en a.
- **Swing** et **Humain** s'ajoutent sans toucher au motif.
- **Toute la batterie** : volume, hauteur, durée, grave, aigu, saturation, réverbe et écho pour l'ensemble, en plus des réglages de chaque ligne. L'export WAV les garde.

## Enregistrer un sample

- **Où** : onglet Samples, « Enregistrer », ou touche un carré vide.
- Joue : l'entrée où l'instrument est branché bouge. Choisis-la.
- **Début** : au premier son, tout de suite, ou sur le 1 pour une boucle d'une à huit mesures, à la bonne longueur.
- **Ensuite** : glisse le début et la fin, écoute, choisis le carré.
- Sur Mac, Chrome n'entend que les entrées 1 et 2 d'une carte.
- **Prendre une chanson de ton répertoire** : « Répertoire », en haut. La liste montre les MP3 de tes morceaux : écoute, puis « Mettre ici ».

## Jouer et régler un sample

- Un appui lance le son, un deuxième l'arrête. Un son très court, une demi-seconde au plus, repart à chaque appui : tu peux le frapper vite.
- **Déplacer** : glisse un carré vers un autre, au doigt ou à la souris. S'il est plein, les deux échangent leur place. Pour changer de page, arrête-toi un instant sur son numéro : elle s'ouvre, et tu poses le carré.
- **Régler un son** : la touche en haut à droite du carré ouvre ses réglages. S'il joue, il continue, et tu entends ce que tu changes. « Régler », en haut, sert à passer d'un carré à l'autre d'un seul appui.
- **Vitesse** : de 50 à 200 %, sans changer la hauteur des notes. « Hauteur », elle, change aussi la vitesse. Double-clic : vitesse d'origine.
- **Effets** : dans les réglages du carré. Filtre, réverbe, écho calé sur le tempo et balance, gardés avec le son. « Sans effet » les enlève.

## Scanner une partition

- **Où** : onglet Partitions, « Scanner une partition ». Le navigateur demande l'accès à la caméra la première fois.
- Cadre toute la page : elle est entourée en vert quand elle est trouvée. Le gros bouton rond, ou Espace, la prend.
- La page est redressée et nettoyée. « Noir et blanc » convient aux partitions, « Couleur » garde les annotations, « Photo » ne nettoie rien.
- Sur une table aussi claire que le papier, les bords ne se voient pas : place les quatre coins toi-même, ou « Régler les coins » ensuite.
- « Garder la page » revient à la caméra pour la suivante. « Terminer » montre toutes les pages : change leur ordre, touche une page pour la reprendre, donne un nom, puis « Ranger dans Partitions ».
- « Choisir des photos » part d'images déjà prises, plusieurs à la fois. On peut aussi les glisser sur l'onglet. Il faut du JPEG ou du PNG.
- Sur un Mac, la caméra d'un iPhone posé à côté peut apparaître dans la liste des caméras : l'image est bien plus nette que celle du Mac.
- Tout se fait sur l'appareil. Aucune image n'est envoyée.

## Tourner par demi-page

- **Où** : ouvre une partition, puis « Demi-page ». En concert, le bouton apparaît sur la partition quand on bouge la souris.
- Un premier appui fait venir le haut de la page suivante, au-dessus du bas de celle que tu lis encore. Un deuxième affiche la page entière. Une ligne marque la coupure.
- La pédale, les flèches et le clic marchent de la même façon. Le choix vaut pour toutes les partitions.

## Annoter une partition

- **Où** : onglet Partitions, ouvre une partition, puis « Annoter ».
- Surligneur, crayon, texte et gomme, quatre couleurs. « Annuler » revient en arrière.
- Avec un stylet, la main posée sur l'écran ne dessine pas.
- Les annotations s'affichent aussi en concert. Le PDF d'origine n'est jamais modifié.

## Mes appareils

- **Où** : réglages (le point en haut à droite), « Tes données », « Mes appareils ».
- **Le premier appareil** : « Commencer », coche ce que tu veux envoyer, puis « Envoyer en ligne ». Norrbro affiche alors une image à scanner et un code de vingt caractères. Il n'y a pas de compte à créer.
- **Les autres** : scanne l'image avec l'appareil photo. Si l'appareil a déjà Norrbro : « J'ai déjà un code », puis « Scanner le code », ou tape-le. Choisis ce que cet appareil doit suivre, puis « Relier cet appareil ». Ce qu'il contient déjà est gardé, et rejoint le reste.
- **Ce qui est suivi** : setlists, morceaux, beats et programmes, sessions de boucles, samples, kits du RC-500, partitions, morceaux à ralentir. Les prises audio, le style et la pédale restent propres à chaque appareil.
- Un changement part tout seul, au bout de quelques dizaines de secondes. Jamais pendant un concert, ni quand du son joue.
- Sur l'autre appareil, il s'affiche à l'ouverture de Norrbro, ou avec la touche « Du nouveau » en haut. Sur un écran étroit, une pastille sur ce point l'annonce, et « Afficher ici » se trouve dans les réglages.
- Deux appareils ont changé des choses différentes : les deux changements sont gardés. S'ils ont changé la même chose, le plus récent l'emporte.
- Une suppression est suivie aussi. **« Revenir en arrière »** reprend une version des deux dernières semaines, sur tous tes appareils.
- Si un navigateur perd ses données, rien n'est supprimé ailleurs : ce qui manque revient depuis l'espace en ligne.
- Sans réseau, tout marche comme d'habitude : l'envoi se fait au retour du réseau.
- **Le code** : tout est chiffré sur l'appareil avant de partir. Le code ne quitte pas tes appareils, donc personne d'autre ne peut lire ce qui est en ligne. Ne le donne à personne, et garde-le aussi ailleurs : sans lui, ce qui est en ligne est perdu.
- **iPad et iPhone** : Safari peut effacer les données d'un site resté une semaine sans visite. « Partager », « Sur l'écran d'accueil » l'évite. L'icône a ses propres données : ouvre-la, et scanne ou tape le code une fois.
- L'espace en ligne est gratuit et limité : la place prise est affichée. Presque pas utilisé pendant une semaine, il peut s'endormir : Supabase prévient par mail avant. Il se réveille sur supabase.com, « Resume project », pendant un an. Rien ne s'efface sur tes appareils.
- Il est réservé à la personne qui a fait Norrbro. Un deuxième espace est refusé.
- Ce n'est pas une sauvegarde : garde aussi un fichier à toi.

## Sauvegarde complète

Dans les réglages, touche « Sauvegarde » pour ouvrir cette partie, et encore une fois pour la replier.

- **Où** : réglages (le point en haut à droite), « Tes données ».
- Un seul fichier contient tout : réglages, répertoire et setlists, plan, boucles et sessions, samples, kits du RC-500, partitions, morceaux à ralentir. La taille de chaque partie est affichée, et tu peux en décocher.
- « Reprendre une sauvegarde » remplace ce qui est là, ici ou sur un autre ordinateur. Rien n'est effacé avant que tout soit copié.
- Range le fichier ailleurs que sur l'ordinateur : effacer les données de Chrome efface aussi celles de Norrbro.

## Sauvegarde automatique

- **Où** : réglages (le point en haut à droite), « Tes données », « Choisir le dossier ». Avec Chrome ou Edge sur un ordinateur seulement : ni l'iPad ni les autres navigateurs ne le permettent.
- Crée un dossier à toi, « Norrbro » par exemple. Dans iCloud Drive, la copie survit même à une panne du Mac.
- Norrbro y écrit une copie complète quand quelque chose a changé, au plus toutes les dix minutes, moins souvent si elle est lourde. Jamais pendant un concert, ni quand du son joue.
- Un fichier par jour. Les sept derniers restent, ou les trois derniers au-delà de 60 Mo. Norrbro n'efface que les siens.
- **« Reprendre la sauvegarde »**, en haut : après un redémarrage, Chrome redemande l'accès au dossier. Choisis « Autoriser à chaque visite » pour ne plus avoir à le faire.
- Pour en reprendre une : « Reprendre une sauvegarde », puis choisis le fichier. La copie du jour n'est pas écrasée par la suivante.

## Le looper

- **Pistes** : A et B au départ, jusqu'à six, de A à F. Chacune a quatre carrés, sa propre longueur et son propre volume. Au départ, une seule joue à la fois. En lancer une autre la fait partir à la fin de la boucle, à la fin de la mesure ou tout de suite, au choix. Un second appui annule. Pour les faire jouer en même temps : « Ensemble », plus bas.
- **Ajouter ou retirer une piste** : « Pistes », − et +, même pendant que ça joue. Seule la dernière piste se retire, et seulement si elle est vide. Les carrés changent alors de numéro, pas de contenu. Une session en mémoire garde son nombre de pistes.
- Un carré vide enregistre. Le même carré, pendant la prise, la termine. Un carré plein se coupe ou revient.
- **Carré plein** : choisis ce que fait un appui. Couper, Overdub (jouer par-dessus), Remplacer (refaire la prise), Copier (vers un autre carré, sur la même piste ou une autre) ou Régler (voir « Régler un carré »). En Overdub, l'ancien son peut baisser à chaque passage : « Réglages », « En ajoutant sur un carré ».
- **Prochaine prise** : « Câble USB » garde tes notes. « Carte son » enregistre ta carte, jamais le micro : sans carte branchée, rien n'est enregistré. « Micro » enregistre la pièce, avec le micro de l'appareil où Norrbro est ouvert. Sur un Mac, celui de l'iPhone n'est jamais pris. Le navigateur appelle « micro » l'autorisation pour toute entrée audio : accepte-la aussi pour la carte.
- **Fin de prise** : toucher le carré termine la prise, et la boucle joue aussitôt. « Arrêter », Espace et la pédale coupent tout, ou lancent aussi la lecture : choisis « Lecture » dans « Fin de prise ». Un second appui arrête.
- **Overdub et Remplacer partent au début de la mesure** : touche le carré avant, le décompte s'affiche. Un deuxième appui annule. Dans « Réglages » du looper, ou à côté de « Carré plein » : « Début de la boucle » attend le prochain tour, « Tout de suite » part sans attendre.
- **Carré vide** : un appui enregistre, le clavier ou l'entrée audio choisie. Pour mettre un son de ton ordinateur : « Mémoire », « Importer un son ».
- **Prise sur** : la durée des prises que tu ajoutes à une boucle. Voir « Une phrase sur plusieurs tours ».
- **Départ auto** : avant la première prise, à la place du décompte. L'enregistrement part au premier son, en audio, ou à la première note, par le câble USB. L'attaque n'est pas coupée. Norrbro mesure d'abord le bruit de fond. S'il part tout seul : « Réglages », « En audio, partir », « Son fort ». Si Beat tourne déjà, c'est lui qui donne le départ.
- **Joué par** : le son du Nord qui joue une prise faite par le câble USB. La touche « Joué par » du haut vaut pour la prochaine prise. Celle qui est dans un carré plein change une prise déjà enregistrée, même pendant qu'elle tourne. « Toute la piste » change toutes ses prises d'un coup. Une couche doit d'abord avoir son canal sur le Nord : « Régler les couches du Nord ». Une prise audio garde le son enregistré. À partir de trois pistes, les carrés sont trop petits pour cette touche : passe par « Joué par » en haut, puis choisis le carré.
- **Enregistrer le son du Mac** : « Prochaine prise », « Son partagé ». Un carré enregistre alors ce que joue le Mac : un morceau dans un autre onglet, une vidéo, un autre logiciel. Ta boucle, le clic et Beat n'y sont pas réenregistrés. Si l'écoute utilise déjà le son partagé, Chrome ne redemande rien. Le retard d'un casque Bluetooth est compté tout seul. Prise en retard sur le clic : augmente le délai, dans « Vue détaillée ».
- **Vue détaillée** : à gauche de « Mémoire ». Entrée audio, sons par prise, délai.
- **Boucle** : un temps de plus ou de moins, moitié, double.
- **Tempo** : se change en direct, même avec des prises audio, sans changer la hauteur du son. « Caler maintenant » prend le tempo du son écouté. « Suivre » garde les boucles avec la musique qui joue, en se fiant surtout à la batterie. La même touche est dans le volet du tempo, en haut, quand un son est écouté.
- **Tempo auto** : à côté de « Départ auto », avant la première prise. Joue sans clic, touche le carré sur le 1 pour finir : Norrbro compte les temps de ta boucle et trouve son tempo. Beat, le clic et les prises suivantes le prennent. Le son n'est pas étiré. S'il est deux fois trop lent ou trop rapide, touche « × 2 » ou « ÷ 2 ». Autre compte : « Tempo », « Temps comptés dans ta boucle ». Si Beat, le métronome ou une musique suivie tourne déjà, c'est son tempo qui est pris. Marche aussi avec « Rattraper ».
- **Boucle libre** : dès que tu demandes un tempo ou « Suivre », Norrbro compte ses temps, puis l'étire. Si le compte est faux, choisis le bon dans « Tempo ».
- **Clic** : chaque appui passe au choix suivant. « Coupé » : aucun clic, décompte compris. « Décompte » : le clic donne le départ, puis se tait. « Aux prises » : il continue pendant que tu enregistres. « Toujours », dans « Réglages », le garde aussi à la lecture. Il peut aussi sortir à part : voir « Le clic dans tes oreilles ».
- **Mémoire** : garde plusieurs sessions de boucles, à rouvrir ou à supprimer.
- **Déplacer une prise** : dans l'onglet ou en concert, glisse son carré vers un autre, sur la même piste ou une autre. Si l'autre est plein, ils échangent leur place. Sur un téléphone, appuie un peu longtemps avant de glisser.
- **Quantisation** : sur la page du looper, et en concert dans « Options ». Elle cale les notes jouées : noire, croche, triolet ou double-croche, pour les prises du câble USB. Un accord reste ensemble, les notes liées restent liées, et les doubles suivent le swing de Beat. Avec « Auto », Norrbro choisit lui-même. Si toute la prise est un peu en retard, ce retard est enlevé d'abord. Au départ, c'est « Non ». Ta prise d'origine est gardée : tu peux changer d'avis. Un carré peut avoir son propre calage, dans « Régler ».
- **Exporter** : une piste, toutes les pistes ensemble ou tout le déroulé, en WAV ou en MP3. Ou les prises séparées pour Logic Pro. Avec des prises du câble USB : voir « Un WAV avec le son du Nord ». Et toute la séance : voir « Enregistrer la séance ».
- Au clavier : la rangée des chiffres pour les carrés, Espace pour lire et arrêter, K pour rattraper, G pour le fondu de fin, flèches haut et bas pour changer de piste, R ou une pédale tourne-page pour le prochain carré libre, Retour arrière pour annuler.
- **En concert**, deux flèches sous « Lire » : la première annule la dernière prise, la seconde la rétablit. Plusieurs appuis de suite remontent ou redescendent prise par prise. Une nouvelle prise efface ce qui restait à rétablir.
- **En concert**, tout le looper est là. Les touches sous l'état de la boucle reprennent chaque réglage de l'onglet, avec les mêmes volets : réglages, boucle, tempo, pistes, effets, clic, carré plein, quantisation, source. Elles sont toutes visibles, rien ne défile de côté. Sur un écran large, « Carré plein », « Prise sur », « Fin de prise » et « Quantisation » se changent d'un appui, sans liste ; dans moins de place, c'est « Carré plein ». « Options » replie le tout, et une ligne garde ce qui sert en jouant. « Métronome » le lance et l'arrête d'un appui. Échap ferme d'abord le volet ouvert. « Mémoire », « Déroulé », « Exporter » et la vue détaillée restent dans l'onglet.

## Rattraper

- **Où** : onglet Looper et écran de concert, « Rattraper », ou la touche K. Pour une pédale : onglet Concert, « Touches et pédale », « Rattraper ce que tu viens de jouer ».
- **À quoi ça sert** : tu joues sans rien lancer. Si c'est bien, un appui le met en boucle, dans le prochain carré vide.
- **Quand une boucle tourne** : il prend le dernier tour, à sa place. Juste après le départ d'un tour, c'est le tour d'avant. Vers la fin d'un tour, il attend qu'il se finisse. Avec « Prise sur » 2 tours ou plus, il en prend autant.
- **Quand rien ne tourne, avec Beat ou le métronome** : il prend les dernières mesures, au nombre choisi dans « Boucle », et repart en mesure.
- **Quand rien ne tourne, sans tempo** : il prend ta dernière phrase, depuis le silence d'avant. Appuie sur le 1 qui suit : c'est ton appui qui donne la longueur. Touche ensuite « Boucle » pour compter ses temps.
- **Ce qu'il garde** : les notes des cinq dernières minutes par le câble USB, et les quarante dernières secondes en audio, dès que l'entrée est ouverte. Rien n'est envoyé ni écrit.

## Régler un carré

- **Où** : « Régler », à côté de Couper et Overdub, puis touche un carré. Dans la vue détaillée : « Régler », sur la prise.
- **Une fois** : la prise ne tourne plus. Touche son carré pendant que la boucle joue : elle part à la mesure suivante, joue en entier, puis se tait. Un second appui l'arrête.
- **À l'envers, demi-vitesse, double vitesse** : en audio, la vitesse change aussi la hauteur, d'une octave, comme une bande. En notes, la hauteur ne bouge pas. « Annuler la prise » ou « Version d'avant » revient en arrière.
- **Étirer** : la durée d'une prise audio dans la boucle, d'un quart de tour à huit tours, sans changer sa hauteur.
- **Seul** : les autres carrés se taisent. Un second appui les remet.
- **Importer un son** : touche un carré vide, ou glisse le fichier dessus. WAV, MP3, M4A, AIFF ou FLAC, quatre minutes au plus. Il s'étire pour tomber juste sur la boucle. S'il n'y a pas encore de boucle, il en crée une, au tempo déduit de sa durée, ou écrit dans son nom (« riff 92 bpm »).

## Les effets par piste

- **Où** : onglet Looper, « Effets ». Un filtre (à gauche il coupe les aigus, à droite les graves), une réverbe, un écho à la croche pointée et une balance. Double-clic sur un curseur : remis à zéro.
- **Seulement les prises audio.** Une prise du câble USB sort du Nord : règle ses effets sur le Nord, ou fige-la d'abord.
- Ils suivent le tempo, sont gardés avec la session, et s'entendent dans l'export WAV ou MP3. « Prises séparées » reste sans effet.
- Les plugins AUv3 de l'iPad ne s'ouvrent pas dans une page web.

## Une phrase sur plusieurs tours

- **Où** : onglet Looper, « Prise sur », dès qu'une boucle existe. 1 tour, 2, 3, 4, 8 ou « Libre ».
- **Sur 2 tours ou plus** : pendant que la boucle tourne, touche un carré vide et joue. La phrase s'enregistre sur ce nombre de tours, se ferme toute seule, puis tourne en entier par-dessus la boucle. Le carré affiche « Sur 2 tours ».
- **« Libre »** : joue aussi longtemps que tu veux, puis touche le carré. La phrase s'arrondit au tour entier.
- **Sur 1 tour** : comme avant, ce que tu rejoues se superpose.
- **Quand appuyer** : juste avant le départ de la boucle, ou jusqu'à un temps après. Plus tôt dans le tour, la phrase commence au départ suivant, et ce que tu joues avant est gardé comme une levée.
- **Enchaîner** : pendant la prise, touche un autre carré vide. Il s'enregistre à la suite.
- **À la relecture**, la phrase repart de son début. S'il y en a plusieurs, elles gardent leur place l'une par rapport à l'autre.
- Overdub, Remplacer, Copier, Figer, le tempo et la transposition marchent sur toute la phrase. L'export fait assez de tours pour l'entendre en entier.
- **Changer la longueur de la boucle** ensuite : seulement si la phrase tombe encore juste. Sinon, Norrbro le dit et ne change rien.
- **Limite** : quatre minutes par phrase en audio, soixante-quatre tours en notes.

## Les pistes ensemble

- **Où** : onglet Looper, « Ensemble ». Un second appui revient à une piste à la fois.
- **« Lire »** lance toutes les pistes pleines. Le bouton d'une piste la fait entrer ou sortir, les autres continuent. Le moment se règle dans « Réglages », « Une piste entre ou sort ».
- **Chacune garde sa longueur** : 4 mesures en A et 3 en B, par exemple. Le tempo est commun.
- **Enregistrer une piste neuve pendant que les autres tournent** : touche son bouton, règle sa longueur avec « Boucle », puis touche un de ses carrés. Elle part au prochain départ de boucle.
- **Le cadre blanc** montre la piste choisie : « Boucle », « Effacer la piste » et la touche R agissent sur elle.
- Une session gardée en mémoire retient ce choix.
- **En concert**, les touches A à F font entrer et sortir les pistes. Une partie du morceau peut demander une piste seule, ou « Toutes les pistes ».

## Les groupes

- **Où** : « Réglages » du looper, « Groupes », quand « Ensemble » est allumé. Groupe 1, Groupe 2, ou aucun.
- Dans un groupe, une seule piste joue à la fois. Mets couplet, refrain et pont dans le même : lancer l'un fait sortir l'autre, au même instant. Les pistes sans groupe, une basse ou une rythmique, continuent.
- La piste qui entre part de son début, si ce qui continue de jouer retombe juste à ce moment-là. Sinon elle entre en place, comme sans groupe.

## Le déroulé

- **Où** : onglet Looper, « Déroulé ». « Ajouter une étape », puis choisis ses pistes et sa durée. ↑ la remonte, × l'enlève.
- **« Lire »** suit le déroulé tant que « Suivre le déroulé » est allumé. L'étape en cours, les mesures qui restent et la suite s'affichent, en concert aussi.
- **À la fin** : tout s'arrête, recommence, ou finit en fondu.
- **Étape suivante** : passe à la suite à la prochaine mesure. Le bouton est aussi sur l'écran de concert, et une pédale peut le faire : « Touches et pédale », « Étape suivante du déroulé ».
- Lancer ou couper une piste à la main reste possible : l'étape suivante reprend la main. Pendant une prise, l'étape s'allonge.
- Le déroulé fait jouer les pistes « Ensemble » : il l'allume s'il le faut. Il est gardé avec la session.

## Le clic dans tes oreilles

- **Où** : « Réglages » du looper, « Sortie du clic ». Le métronome suit ce réglage.
- **Clic à gauche, musique à droite** : pour une carte son à deux sorties. Envoie la droite à la sono, et garde la gauche pour ton casque. La musique passe alors en mono.
- **Sorties 3 et 4** : pour une carte à quatre sorties, si le navigateur les voit. La musique reste en stéréo sur 1 et 2.

## Un WAV avec le son du Nord

- Une prise du câble USB contient des notes, pas du son. Pour en faire un WAV, Norrbro rejoue la boucle une fois et enregistre le Nord par ta carte son. Cela dure le temps de la boucle.
- **Il faut** : le Nord allumé, sa sortie audio branchée sur la carte son USB. Ne joue pas pendant ce temps. Norrbro ouvre l'entrée et la referme tout seul.
- Si le Nord ne s'entend pas, l'export s'arrête et le dit. Si le son sature aussi. Le micro du Mac est refusé.
- Beat est dans le fichier s'il tourne à ce moment-là.

## Enregistrer la séance

- **Où** : onglet Looper, « Exporter », « Enregistrer la séance ». « Séance » s'affiche en rouge tant que ça enregistre. Un second appui arrête, et le fichier part dans tes téléchargements.
- **Garder** : « Un seul WAV » pour écouter ou envoyer tout de suite, « Un WAV par piste » pour Logic Pro.
- **Ce que contient « Un WAV par piste »** : un WAV pour chaque piste, les effets, Beat, Samples, l'entrée audio et le mélange, tous de la même longueur, à poser côte à côte dans Logic Pro. Les pistes sont sans leur réverbe ni leur écho, qui sont dans « effets ». Le clic n'y est pas. Tes notes et celles des boucles sont dans un fichier MIDI.
- Le son du Nord passe par ta carte son, que Norrbro ouvre au départ : le câble USB ne le transporte pas.
- **Limite** : une heure et demie. Garde la page ouverte jusqu'à la fin : une séance pas encore arrêtée se perd si tu la fermes.

## Le fondu de fin

- **Où** : « Fondu de fin » dans le Looper, « Fondu » en concert, ou la touche G. Pour une pédale : onglet Concert, « Touches et pédale », « Finir en fondu ».
- Les boucles et Beat baissent ensemble, puis s'arrêtent. Un second appui y renonce, et le volume revient.
- **Durée** : 1, 2, 4 ou 8 mesures, dans « Réglages » du looper.
- Ton jeu au clavier ne baisse pas. Les prises du câble USB baissent par la force des notes : l'orgue n'y réagit pas, fige-les avant pour un vrai fondu.

## Les accords, étape par étape

- **Où** : onglet Exercices, « Accords ». Seize étapes, en quatre groupes : trouver les accords, les enchaîner sans saut, jouer sans la fondamentale, puis plus vite. Tu peux ouvrir celle que tu veux.
- **Chaque étape** dit ce qu'on apprend et le geste à faire. **L'exemple** se choisit dans ta tonalité : « Écouter » le joue sur le clavier de l'écran, touche un accord pour voir ses notes, ou joue-le, il s'allume quand il est juste.
- **Aide** : « Montre-moi les notes » pour découvrir, « Aide-moi si je bloque » ensuite, puis « Sans aide ».
- **Tonalités** : quatre pour commencer, puis les autres quand les premières sont sûres. Une tonalité est acquise après deux passages sans hésiter. L'étape est réussie aux deux tiers.
- **À la fin**, Norrbro dit où tu en es et propose une seule suite : reprendre sans les notes, plus lentement, plus vite, ou l'étape d'après.
- **Notes de la gamme** : pendant l'exercice, à gauche de « Boucler cette tonalité ». Elles s'allument sur le clavier, avec leur nom. Si l'accord en cours a une note hors de la gamme, elle prend la place de sa voisine : sol♯ au lieu de sol sur le V de la mineur.
- **Régler moi-même** : tous les choix d'avant, retrouvés comme tu les avais laissés.

## Oreille vers main

- **Où** : onglet Exercices, bouton « Oreille vers main ».
- Norrbro joue une courte phrase, sur le Nord ou sur l'ordinateur. Rejoue-la dans l'octave que tu veux et à ton rythme : seules les notes comptent.
- **L'échelle des niveaux** s'affiche avant de commencer : touche celui que tu veux. Douze niveaux, de deux notes voisines au II-V-I en croches avec du chromatisme. Trois phrases justes du premier coup font monter, deux ratées de suite font redescendre.
- À la deuxième erreur sur une note, Norrbro nomme l'intervalle et montre la touche. « Aide » fait entendre les principaux intervalles.
- Une phrase ratée revient une fois. Les intervalles qui te résistent reviennent plus souvent.
- Sans réponse, la phrase est rejouée toute seule, deux fois au plus, sans compter comme une écoute. Si tu as déjà trouvé des notes, elles restent : prends ton temps.
- Tu peux reprendre la phrase du début, dans l'octave que tu veux.
- Au clavier de l'ordinateur : Espace ou une pédale tourne-page pour réécouter, N pour passer, Échap pour arrêter.

## Ralentir un passage

- **Où** : onglet Exercices, « Ralentir ». Importe un morceau en MP3, M4A ou WAV, de vingt minutes au plus. Il reste dans ce navigateur.
- **Choisir le passage** : glisse sur l'onde, ou écoute et touche « Début ici » puis « Fin ici » (D et F au clavier). Les limites se calent sur le temps marqué le plus proche.
- **Vitesse** : de 50 à 125 %, sans changer de ton. La boucle tourne sans trou.
- **Monter tout seul** : commence lentement. Tous les quatre tours, la vitesse gagne 5 %, jusqu'à la vraie.
- **Combien de mesures ?** Dis-le, et le tempo s'affiche, à la vitesse d'origine et à la tienne. « Suivant » avance d'autant. « ÷ 2 » et « × 2 » changent la longueur.
- **Garder ce passage** : il revient avec sa vitesse.
- Au clavier : Espace pour lire ou arrêter, flèches haut et bas pour la vitesse, gauche et droite pour le passage précédent ou suivant.
- Un passage de plus de quatre-vingt-dix secondes tourne avec un léger trou à chaque tour.
- Quand le clavier est affiché en bas, le cadre noir se réduit pour laisser les réglages visibles.

## JamBro

- **Où** : onglet JamBro, « Écouter la jam ». Choisis d'où vient la musique : « Carte son », « Micro », « Ce que je joue », « Samples » ou « Son partagé ».
- **La grille** s'écrit toute seule. Dès qu'elle tourne, « Ensuite » annonce l'accord d'après. Si tu connais la grille, choisis-la dans la liste : elle se met dans le ton entendu. « Début », ou la touche D, la recale quand elle recommence.
- **J'improvise** : les notes de la gamme sont en couleur, celles de l'accord du moment ont un point jaune.
- **J'accompagne** : une position facile, au plus près de l'accord d'avant. Avec un bassiste, elle laisse la note grave.
- **Beat** joue une batterie calée sur vous, et « Rattraper » met en boucle ce que tu viens de jouer.
- « Nouveau morceau » efface la tonalité et la grille, et recommence à chercher.

## La tonalité, toujours en haut

- **Écouter** : touche « Tonalité », à côté du tempo dans tous les onglets, et en haut de l'écran en concert. Son volet s'ouvre : choisis d'où vient la musique. La fenêtre de partage de Chrome ne s'ouvre que si tu choisis « Son partagé ». Il faut quelques secondes. Le voyant est vert quand l'appli écoute.
- **Le volet** : appuie encore, une fois l'écoute lancée. Il montre les notes à jouer, l'accord et le tempo entendus. C'est là qu'on change de source : « Carte son », « Micro », « Ce que je joue », « Samples » ou « Son partagé ».
- **Le son que joue le Mac** : « Son partagé ». La première fois, Chrome ouvre sa fenêtre, avec la case du son déjà cochée : choisis ton écran, puis « Partager ». Ensuite l'écoute repart d'une seule touche, sans fenêtre, même après « Arrêter », tant que Norrbro reste ouvert. « Fermer le partage », dans le volet Tonalité ou dans JamBro, le coupe vraiment. Chrome redemande à la prochaine ouverture de Norrbro : une page web ne peut pas répondre à sa place.
- **Sans aucune fenêtre** : « Carte son », si la tienne renvoie à l'ordinateur ce qu'il joue (« loopback »).
- **Jusqu'à quand** : l'écoute continue d'un onglet à l'autre et en concert, jusqu'à « Arrêter ». Lancée depuis JamBro, elle continue aussi. Elle fait une pause pendant l'enregistrement d'un sample.
- **Ce qui joue dans Samples** : « Samples ». Lance un son dans l'onglet Samples, Norrbro en trouve la tonalité, les accords et le tempo. Le bouton n'apparaît que s'il y a au moins un son dans tes carrés.
- **Le tempo** : il s'écoute en même temps. La pastille du tempo et la bande de lumière suivent la musique, sauf si une boucle ou Beat tourne. « Métronome » fait entendre le clic. Pour que le métronome ne suive plus, touche la source allumée dans son volet. Beat et le looper suivent aussi, tant que « Suivre » est allumé.
- **Garder, corriger** : « Garder cette tonalité » la fixe, « ou plutôt » propose les plus proches, « Choisir moi-même » donne toute la liste.
- En concert, la recherche repart de zéro à chaque morceau. **« Attribuer au morceau en cours »**, dans le volet, garde la tonalité entendue ou choisie avec le morceau : elle s'affiche ensuite dans la setlist et sur la feuille de scène. Si le morceau est transposé, Norrbro en tient compte. « Annuler » remet celle d'avant.

## Le clavier en bas

- **Le sortir** : la touche en forme de clavier, en haut de tous les onglets, en concert, et « Clavier » sur une partition ouverte. La même touche, ou « Ranger », l'enlève.
- **Une tonalité** : choisis-la dans la liste, ses touches se colorent. Vert vif : notes sûres. Vert pâle : notes de passage.
- **La gamme** : à côté de la tonalité. En majeur : majeure, pentatonique, blues, lydienne, mixolydienne. En mineur : naturelle, harmonique, mélodique, pentatonique, blues, dorienne, phrygienne. La mélodique est la même en montant et en descendant. Prendre une gamme mineure sur un ton majeur, ou l'inverse, change aussi la tonalité, qui est alors gardée. « Rendre muettes les notes hors tonalité », dans JamBro, suit la gamme choisie.
- **Pendant une écoute** : ce sont les notes de la tonalité entendue, avec un point sur celles de l'accord. Ce que tu joues s'allume en bleu, en rouge si la note est hors tonalité.
- L'onglet JamBro a déjà ce clavier, en plus grand.

## Le tempo pendant une écoute

- **Fixer le tempo** : une fois trouvé, touche « Fixer », dans JamBro, le volet du tempo, celui de Tonalité ou la fiche Tempo du looper. Il ne bouge plus, même si l'écoute continue. −, +, ÷ 2 et × 2 le retouchent. « Libérer » le laisse suivre à nouveau, « Nouveau morceau » aussi.
- **« Suivre »**, dans Beat et le looper, s'éteint quand il n'y a plus d'écoute. Ce qui joue garde le dernier tempo.
- **Au micro** : Norrbro s'entend lui-même quelques secondes et mesure le vrai retard, pour que Beat tombe sur la musique. Au casque, il ne s'entend pas : approche une fois le casque du micro pendant que Beat joue. Le retard est retenu pour ce micro et cette sortie.
- **Arrêter le tempo** : le « E » à côté du BPM arrête le tempo écouté. Quand rien ne joue, le même bouton arrête ensuite le tempo envoyé au Nord. À tout moment, touche le tempo, puis « Rendre la main ».
- **Le BPM sur fond jaune, en haut** : ce tempo est envoyé au Nord. Un simple contour jaune : le Nord reçoit un autre tempo que celui affiché. Pour lui rendre le sien, touche le tempo, puis « Rendre la main ».
- **Les arpégiateurs du Nord** : « Régler le Nord », dans JamBro, lui envoie le tempo. Sur le Nord, maintiens Shift et tourne Rate, dans l'arpégiateur, jusqu'à ce que MST CLK s'allume, puis Store. Le « ? » à côté du bouton le rappelle. Le Nord n'accepte pas ce réglage par le câble USB.

## Relevé de grille

- **Où** : onglet JamBro, bouton « Relevé de grille ». La grille s'écrit dès que l'écoute est lancée.
- Un accord par demi-mesure au plus. Elle se relit sans cesse : une mesure mal comprise au début peut se corriger toute seule.
- **Corriger** : touche une mesure, choisis un des accords proposés ou écris le tien. Tu peux aussi ajouter ou supprimer une mesure.
- **Mesures mal coupées** : « Regrouper par 2 », « Couper en 2 », ou décale les barres d'un temps.
- **Quand le morceau tourne** : « garder un tour » compare tous les tours entendus et n'en garde qu'un, plus juste.
- Si le looper ou Beat tourne, le relevé prend leurs mesures.
- « Travailler dans Exercices » ajoute la grille à tes grilles. Elle est aussi disponible dans les setlists.
- C'est un point de départ à vérifier à l'oreille, surtout sur un morceau chargé ou une basse qui se promène.

## Les kits du RC-500

- Les kits déjà sortis du RC-500 restent dans Norrbro : ils sont dans la liste « Kit » de Beat, sous « Boss RC-500 ». Touche le nom d'une piste pour lui donner un autre son du kit. Changer de style garde ton kit.
- La sauvegarde complète les contient, et « Mes appareils » aussi.
- L'extraction a été retirée en 2.4.1, la page « Kits RC-500 » en 3.3. Leur code reste dans l'historique de ce dépôt, dans les versions 2.4 et 3.2.

## Le répertoire et les setlists

- **Où** : onglet Concert. La liste en haut à gauche passe du répertoire à une setlist.
- **Un morceau se règle une seule fois** : le changer dans une setlist ou dans le répertoire le change partout. L'ordre et la liste, eux, sont propres à chaque setlist.
- **Changer le nom d'une setlist** : « Renommer », à côté de son nom.
- **« Importer »**, dans le répertoire, ajoute des morceaux, leurs MP3 et des setlists depuis un fichier préparé. Un titre déjà là est complété là où c'était vide, jamais remplacé. « Annuler » défait tout l'ajout.
- « Ajouter un morceau » cherche dans le répertoire. Un titre inconnu crée un nouveau morceau, avec le programme en cours sur le Nord et la session de boucles ouverte.
- **Programme** : tape le début de son nom, la liste ne garde que ceux qui commencent ainsi. Sa place marche aussi, par exemple « A:2 ».
- **Beat « Aucun »** : pour un morceau sans beat. Sa touche disparaît de l'écran de concert, et rien ne peut partir par erreur. « Tel quel » et, pour les boucles, « Telles quelles » laissent ce qui est déjà en place.
- ✕ retire le morceau de la setlist, pas du répertoire. Pour l'effacer partout : dans le répertoire, « Modifier », « Supprimer du répertoire ».
- **« Vue courte »** : une ligne par morceau, à glisser pour changer l'ordre. En vue complète, glisse par le numéro.
- **Pense-bête** : s'il est long, « Tout lire » l'ouvre en entier en concert.
- **Une autre version d'un morceau** pour un seul concert : dans le répertoire, « Dupliquer ».
- Au premier passage à la 2.8, tes setlists remplissent le répertoire. Un même titre réglé autrement dans deux setlists y reste deux fois : garde le bon.

## Les MP3 d'un morceau

- **Où** : dans un morceau, « Ajouter un MP3 ». L'original pour travailler, ou un accompagnement pour jouer avec. Un morceau peut en avoir plusieurs.
- Il se lance depuis le morceau et en concert. Il est aussi dans Exercices, « Ralentir ». La sauvegarde complète le contient.

## Vérifier avant de jouer

- **Où** : onglet Concert, « Vérifier ». Seul ce qui manque est affiché : programme, session ou prise audio, beat, son, motif vide, page de samples, instantané, partition, grille, Nord non relié, batterie, copie sans Internet, sauvegarde ancienne.
- « Corriger » mène au réglage en cause.
- Norrbro connaît les programmes par sa dernière lecture : relis ton Nord si tu l'as rangé depuis.

## Paroles et repères

- **Où** : onglet Concert, dans un morceau, « + Paroles ». Écris ou colle le texte.
- **Un repère** est une ligne entre crochets, avec sa longueur : `[Refrain, 16]`. « Refrain » seul sur une ligne marche aussi. Sans paroles, les repères suffisent.
- **Des accords** : `[Am7]` au milieu d'une ligne, ou une ligne d'accords entière. Ils suivent la transposition du morceau.
- **Longueur inconnue** : elle est devinée d'après la durée du morceau. En jouant, « Repère suivant » la mesure et la retient. Si tu l'écris, c'est elle qui compte.
- **En concert**, les paroles prennent la moitié de l'écran, et la ligne chantée reste au milieu. Le repère en cours, la mesure et le suivant restent en haut. Le texte part avec la boucle ou le beat du morceau. S'il n'en a pas, il part à la première note, au BPM du morceau. Tu peux aussi choisir de le lancer toi-même.
- **Il se recale** : sur les mesures de la boucle et du beat, à chaque partie du même nom (« Couplet » trouve « Couplet 2 »), avec la touche V, ou en touchant une ligne. X revient en arrière. « Page suivante » avance d'un repère, puis change de morceau au dernier.
- Avec un batteur, sans boucle ni beat, le texte compte au BPM écrit : un appui sur V au bon moment le remet en place.
- **Ranger le volet**, paroles ou partition : la flèche dans son coin. Il reste une barre au bord de l'écran, un appui dessus le rouvre. Le texte continue d'avancer pendant ce temps.
- Si le morceau a aussi une partition : « Voir les paroles », « Voir la partition ».

## Si quelque chose lâche en concert

- **La page se ferme ou se recharge** : rouvre Norrbro. Il revient au même morceau, à la même partie, à la même page et au même endroit du texte. Le chrono a continué. Le programme n'est pas renvoyé au Nord : le son ne se coupe pas.
- **La boucle et le beat** reprennent là où ils seraient sans la coupure. Tout de suite si le navigateur l'accepte, sinon avec « Relancer en place » ou un appui sur la pédale.
- **Le câble USB lâche** : un bandeau rouge prévient. Au retour du câble, Norrbro retrouve le Nord, relâche les notes restées tenues, et envoie le programme seulement s'il a changé entre-temps. Si le Nord s'est éteint : « Renvoyer ».
- **La carte son est débranchée** : le son passe par l'ordinateur, puis y revient.
- Au-delà d'un quart d'heure, le concert interrompu est proposé dans l'onglet Concert. « Quitter » met fin au concert : rien ne se rouvre.
- Ce qui n'est pas gardé : une prise en cours d'enregistrement au moment de la coupure, l'écoute de la tonalité et le métronome.

## En concert

- **Le chrono** part à la première note, au premier beat ou à la première boucle. Il affiche l'heure de fin prévue, et l'écart avec la « Durée du set » si tu l'as donnée. Deux touchers le remettent à zéro.
- **Durée d'un morceau** : écris « 4:10 » dans la setlist. Sinon, Norrbro retient le temps passé dessus au dernier concert, applaudissements compris. Sans aucune des deux, il compte la moyenne des autres.
- Passer en concert ne coupe pas la boucle, sauf si le morceau demande une autre session.
- Changer de morceau arrête la boucle, puis ouvre la session du morceau. Ce que tu as enregistré sans le mettre en mémoire y est rangé d'abord, sous « Concert : » et le titre du morceau.
- **Le beat du morceau** s'ouvre à son tempo et attend. Le gros bouton ou la touche T le lance et l'arrête. Dans la setlist, « Garder le beat en cours » garde celui de l'onglet Beat sous le titre du morceau.
- **Le looper** est visible si le morceau a sa session de boucles. Sur « Telles quelles » ou « Carrés vides », il est caché à l'ouverture du morceau : « Looper » l'ouvre. Si une boucle joue déjà quand tu passes en concert, il reste visible. Les touches des pistes et la pédale marchent dans tous les cas ; les chiffres, qui lancent les carrés, seulement quand il est visible.
- **Les samples** sont là pour tous les morceaux. Les carrés de la page se jouent au doigt, ou avec Maj et leur touche. Un morceau réglé sur « Page en cours » garde la page ouverte, ou prend la première qui a des sons. Avec le looper ouvert, ses carrés tiennent sur une rangée : « Tout voir » montre les autres.
- **La partition du morceau** s'affiche à côté des commandes, ou en pleine page (« Pleine page »). Sur un écran étroit, elle s'ouvre avec « Partition en grand ». Le choix reste le même d'un morceau à l'autre.
- **Tourner les pages** : la même touche ou pédale que pour le morceau suivant. À la dernière page, appuie une deuxième fois pour passer au morceau suivant. N y passe tout de suite.
- **Les parties d'un morceau** : dans la setlist, « + Partie » à côté de Programme, jusqu'à huit. Donne-leur un nom (couplet, solo), puis choisis pour chacune le programme, la scène, le motif du beat (A à D, ou arrêté) et la piste du looper (ou arrêtée). « Même… » ne change rien.
- **En concert**, un gros bouton par partie. Le programme change tout de suite. Le motif et la boucle changent ensemble, au moment où la boucle passe le relais, sinon au prochain 1. Si les pistes jouent ensemble, une partie peut aussi demander « Toutes les pistes ». Deux parties sur le même programme ne le rechargent pas : le son ne se coupe pas.
- **À l'ouverture du morceau**, rien ne part tout seul : la première partie affiche « Appuie pour lancer ». La touche P la lance, puis passe à la suivante.
- L'instantané du Nord et la scène choisis en haut du morceau ne concernent que sa première partie.
- **Transposer** : choisis « Transposer » dans la setlist, ou touche la tonalité en concert. En bas de l'onglet Concert, dis comment tu fais au clavier :
  - « Je joue dans le nouveau ton » : Norrbro transpose les boucles du câble USB et la grille. Laisse Transpose à zéro sur le Nord.
  - « Je mets Transpose sur le Nord » : tu gardes tes doigtés, et Norrbro te rappelle la valeur à mettre. Le Nord transpose lui-même les boucles USB, si « Transpose MIDI at » est sur In, son réglage d'usine.
  - Dans les deux cas, les prises audio du looper, la basse et le synthé de Beat suivent. Les samples et les PDF gardent leur ton.
  - L'enregistrement d'origine n'est jamais modifié : la prise retrouve son ton quand le morceau revient à zéro. Deux ou trois demi-tons s'entendent peu ; à cinq ou six, une voix ou un piano sonnent moins naturels.
  - Changer de ton pendant qu'une prise joue : l'ancienne continue, une seconde environ, le temps que la nouvelle soit prête.
- **Feuille de scène** : un PDF de la setlist, avec les tonalités, les tempos et les pense-bêtes. En option : les parties, les programmes et les grilles d'accords.
- Une boucle enregistrée par le câble USB change de son avec le programme : fige-la, ou donne-lui sa propre couche du Nord.
- Touches : flèche haut ou A pour la piste A, flèche bas ou B pour la piste B, C à F pour les suivantes, P et O pour la partie suivante ou précédente du morceau, S pour arrêter ou relancer, G pour le fondu de fin, R pour enregistrer, K pour rattraper ce que tu viens de jouer, la rangée des chiffres pour les carrés, T pour lancer ou arrêter Beat, Maj et une touche de Samples pour un carré, Espace pour arrêter ou relancer tout le son, flèche droite pour la page ou le morceau suivant, flèche gauche pour revenir, N pour passer tout de suite au morceau suivant, V et X pour le repère suivant ou précédent du texte.
- **Supprimer une touche ou une pédale** : onglet Concert, « Touches et pédale », la croix à côté de son nom. Elle ne fait alors plus rien en concert. « Annuler » la remet, « Remettre les touches d'origine » remet tout.
- Pour une pédale : onglet Concert, « Touches et pédale », « Ajouter », puis appuie dessus. « Partie suivante, puis morceau suivant » suffit pour tout le concert avec une seule pédale. Pour revenir en arrière avec une deuxième : « Partie d'avant, puis morceau d'avant ». Le morceau d'avant s'ouvre alors à son début.

## La pédale M-Vave

- **La brancher** : en USB à l'ordinateur, pas au Nord. Elle est reconnue toute seule, sous le nom « SINCO ». Elle n'est jamais prise pour le clavier.
- **Ses boutons, au départ** : A pour la page ou le morceau d'avant, B pour la page ou le morceau d'après, C pour enregistrer, D pour lire ou arrêter la boucle.
- **Les changer** : onglet Concert, « Touches et pédale », « Ajouter », puis appuie sur le bouton. Hors concert, un appui dans cet onglet montre ce que fait le bouton.
- **Dans les autres onglets** : C et D enregistrent et lisent dans Looper, D lance et arrête Beat. A et B tournent les pages dans Partitions, et agissent comme une pédale tourne-page dans Exercices.
- **L'appui long** : tiens le bouton une demi-seconde, l'action part sans attendre que tu lèves le pied. Au départ, A long pour la partie d'avant puis le morceau d'avant, B long pour le morceau suivant. Un bouton qui a un appui long fait son action brève quand le pied se lève : évite-le sur « Enregistrer ». C et D n'en ont pas au départ.
- **Deux boutons ensemble** : A et B lancent ou arrêtent Beat, C et D arrêtent tout ou relancent ce qui jouait. Seules ces deux paires existent sur la pédale.
- **Ses modes** : l'appui long demande « Manufacturer Control », à choisir dans CubeSuite, l'appli de la pédale. En « Program Change », tout le reste marche, mais la pédale ne dit pas quand le pied se lève. Dans un mode à contrôleurs choisis soi-même, passe par « Ajouter » pour chaque bouton. En mode clavier, elle agit comme les touches de l'ordinateur.
- **Les groupes de quatre** : en « Program Change », A et B, ou C et D, ensemble changent aussi de groupe. Un groupe que tu n'as pas réglé fait comme le premier. Si tu en as réglé un, A+B et C+D n'ont plus d'action au départ, sauf si tu leur en donnes une.
- **Débranchée en concert** : un bandeau prévient, et elle est retrouvée toute seule. « Vérifier » dit aussi si elle manque.
- **Pas reconnue** : réglages, « Prises et canal », « Pédale MIDI ». « Messages échangés » montre ce qu'elle envoie.

## À savoir

- Un bouton du Nord tourné qui ne bouge pas dans l'appli : active ses contrôleurs MIDI, éteints d'usine. Shift + Program 7, page 7, « Control Change Mode » sur « Send & Receive ». C'est aussi écrit dans les réglages.
- Pour les effets, les types et les modèles, le Nord doit être sur « CC & NRPN » (Shift + Program 7, page 7).
- Le Nord Stage 4 n'envoie pas de son par USB. Les prises audio passent par une carte son.
- Une prise faite par le câble USB contient des notes, pas du son. « Figer » la transforme en audio, pour l'exporter ou changer de programme.
- Pour « Suivre », place le micro près de la batterie et écoute la boucle au casque.
- Un MP3 est plus léger, un WAV tourne plus proprement en boucle.
- Les notes muettes demandent « Local Control » sur Off (Shift + Program 7, page 1), à chaque allumage du Nord.
- Programmes, boucles, setlists, samples, kits du RC-500 et partitions restent dans le navigateur de chacun : rien n'est envoyé en ligne, sauf la demande que tu envoies toi-même à Claude dans « Décrire un son », et ce que tu choisis de suivre dans « Mes appareils », chiffré avant de partir. Pense à la sauvegarde complète (Réglages).
- **« Aide »** : dans chaque onglet, les explications sont repliées sous ce mot. Un appui les ouvre.
- **Un autre clavier que le Nord** peut servir dans JamBro et Exercices. Le voyant du haut n'est vert que pour le Nord, et rien n'est envoyé à un autre appareil.

## Merci

Application personnelle, sans lien avec Clavia ni Boss. Numéros de contrôleurs : midi.guide (CC BY-SA 4.0). Valeurs des sélecteurs et liste des ondes : ns4mcp de gbulfon (licence MIT). Lecture des programmes : ns4decode de Randy et guyd789 (licence MIT), via OpenNord. Titres des styles Graphite, Piano noir et Studio clair : Sofia Sans Extra Condensed (licence SIL Open Font 1.1). Lecteur de partitions : pdf.js 4.10.38 de Mozilla (licence Apache 2.0, voir `LICENSE-pdfjs.txt`).
