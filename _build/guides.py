"""Pages « guides » : pages de contenu qui répondent aux recherches Google les plus fréquentes (Search Console).

  ecole-hoteliere-abidjan          « école hôtelière abidjan », « école d’hôtellerie », « formation hôtellerie pour adulte »,
                                   « formation qualifiante hôtellerie », « centre de formation hôtellerie restauration »
  ecole-de-cuisine-abidjan         « école de cuisine abidjan cocody », « école de cuisine en côte d’ivoire », « formation cuisine »,
                                   « école de cuisine prix », « formation pâtisserie », « cours de cuisine »
  metiers-hotellerie-restauration  « hôtellerie », « hôtellerie et restauration », « tourisme hôtellerie restauration »
  emploi-hotellerie-restauration-abidjan
                                   « les hôtels qui recrutent à abidjan », « je cherche un travail dans un restaurant »,
                                   « emploi hôtellerie restauration logé », « travail de nuit », « restaurant qui cherche serveuse »

Mêmes règles que contenu.py : uniquement des faits déjà présents sur le site (adresse, horaires, certification, stage,
niveaux, programme, fiche candidat) ; aucun prix, durée de formation, salaire, partenaire ni hôtel nommé.

Clé facultative « parent » : (page, nom) inséré dans le fil d'Ariane entre l'accueil et la page.

Blocs du texte principal (rendus par build.py) :
  ('p', html)                 paragraphe
  ('h2', texte)               intertitre
  ('points', [html, …])       liste à coches sur deux colonnes
  ('liste', [(titre, html)])  liste numérotée en cartes (titre en gras, texte)
  ('metiers', [catégories])   les formations de ces catégories, avec lien, résumé et niveau
  ('programme', slug)         le programme (modules) d'une formation
  ('carriere', slug)          l'évolution de carrière d'une formation
  ('lieux', slug)             les lieux de travail d'une formation
  ('savoir', slug)            « ce que vous saurez faire » d'une formation (liste à coches)
  ('journee', slug)           la journée type d'une formation
  ('qualites', slug)          les qualités qui comptent pour une formation
  ('h3', texte)               sous-titre (par exemple avant une évolution de carrière)
  ('debouches', None)         les lieux de travail (page d'accueil : « Où travailler après la formation ? »)
  ('profils', None)           le guide « Quelle formation choisir selon votre profil ? » (page Formations)
Le sommaire en haut de chaque guide est construit à partir des intertitres ('h2').
"""

TEL = '+225 07 68 84 20 38'

GUIDES = [
    # ================================================================ École hôtelière
    {
        'fichier': 'ecole-hoteliere-abidjan.html',
        'h1': 'École hôtelière à Abidjan : se former à l’hôtellerie et à la restauration',
        'fil': 'École hôtelière à Abidjan',
        'fond': 'images/formations-bandeau.jpg',
        'sous_titre': 'Formations, admission, certification et stage : tout ce qu’il faut savoir pour choisir votre école d’hôtellerie à Abidjan.',
        'image': ('apropos-diplomes.jpg', 'Remise des diplômes des stagiaires de l’école hôtelière EchoResta à Abidjan'),
        'blocs': [
            ('p', 'EchoResta est une <b>école hôtelière à Abidjan</b>, située à Angré Star 14, dans la commune de Cocody. Elle forme aux '
                  'métiers de l’hôtellerie et de la restauration : hébergement, réception, cuisine, service en salle, bar, management et '
                  'anglais professionnel. Chaque parcours associe cours, ateliers pratiques et immersion en entreprise, et se termine par '
                  'une double certification internationale (Côte d’Ivoire et Australie) et un stage de 6 mois garanti dans les plus grands hôtels.'),
            ('h2', 'Pourquoi entrer dans une école hôtelière à Abidjan ?'),
            ('p', 'Abidjan accueille chaque année de nombreux voyageurs d’affaires, touristes et grands événements, et de nouveaux hôtels et '
                  'restaurants y ouvrent régulièrement. Ces établissements recherchent du personnel formé aux standards internationaux : '
                  'des gestes précis, une présentation soignée, le sens du service et le respect des règles d’hygiène et de sécurité.'),
            ('p', 'Une école d’hôtellerie vous apprend ce savoir-faire de façon structurée, avec des professionnels qui corrigent vos gestes, '
                  'et vous ouvre les portes des établissements grâce au stage. C’est le moyen le plus sûr de débuter dans le métier, ou '
                  'd’évoluer vers un poste d’encadrement.'),
            ('h2', 'Comment choisir la meilleure école hôtelière à Abidjan ?'),
            ('p', 'Avant de vous inscrire, vérifiez six points essentiels. Voici ce que propose EchoResta pour chacun d’eux.'),
            ('liste', [
                ('Une certification reconnue', 'Une double certification internationale (Côte d’Ivoire et Australie) à la fin de chaque parcours.'),
                ('Un stage en entreprise', 'Un stage de 6 mois garanti dans les plus grands hôtels pour chaque stagiaire qui valide sa formation.'),
                ('La pratique avant tout', 'Des ateliers en cuisine, en salle, au bar et en chambre, en petits groupes, avec un formateur qui corrige en direct.'),
                ('Des formateurs du métier', 'Chefs, maîtres d’hôtel, gouvernantes : des professionnels qui exercent dans les établissements d’Abidjan.'),
                ('Un large choix de métiers', 'Dix formations, du métier de femme de chambre à celui de directeur d’hôtel.'),
                ('Un accompagnement vers l’emploi', 'Un espace recrutement qui met en relation les établissements et les candidats.'),
            ]),
            ('p', 'Le meilleur moyen de vous faire une idée reste de venir sur place : <a class="link" href="rendez-vous.html">prenez '
                  'rendez-vous</a> pour visiter l’école et rencontrer un conseiller.'),
            ('h2', 'Les formations en hôtellerie et tourisme'),
            ('metiers', ['hotellerie', 'langues']),
            ('h2', 'Les formations en restauration et arts culinaires'),
            ('metiers', ['restauration']),
            ('p', 'Vous hésitez entre plusieurs métiers ? <a class="link" href="index.html#quiz">Faites le test d’orientation</a> en trois '
                  'questions, ou découvrez les <a class="link" href="metiers-hotellerie-restauration.html">métiers de l’hôtellerie et de la '
                  'restauration</a>. Pour la cuisine, consultez la page de notre <a class="link" href="ecole-de-cuisine-abidjan.html">école de cuisine</a>.'),
            ('h2', 'Après l’école hôtelière : où travailler ?'),
            ('p', 'Les métiers enseignés à l’école s’exercent dans des établissements très variés, à Abidjan comme dans toute la Côte d’Ivoire.'),
            ('debouches', None),
            ('p', 'Vos débuts se font pendant le stage de 6 mois garanti dans les plus grands hôtels. Ensuite, l’<a class="link" '
                  'href="recrutement.html">espace recrutement</a> de l’école met en relation les candidats et les établissements qui '
                  'recrutent. Postes recherchés et conseils pour postuler : <a class="link" '
                  'href="emploi-hotellerie-restauration-abidjan.html">emploi en hôtellerie-restauration à Abidjan</a>.'),
            ('h2', 'Une formation qualifiante en hôtellerie, aussi pour les adultes'),
            ('p', 'Vous cherchez une formation qualifiante en hôtellerie à Abidjan ? Chaque parcours d’EchoResta prépare à un métier précis '
                  'et donne les compétences attendues dès la prise de poste. L’école ne s’adresse pas seulement aux jeunes : elle accueille '
                  'des élèves et étudiants, des personnes sans emploi, des salariés de l’hôtellerie ou d’un autre secteur qui veulent se '
                  'reconvertir, et des entrepreneurs qui préparent l’ouverture d’un établissement.'),
            ('points', [
                'Formations de niveau débutant accessibles sans diplôme',
                'La plupart des formations ouvertes dès 16 ans',
                'Parcours d’encadrement et de direction pour les professionnels',
                'Paiement possible en plusieurs fois',
                'Candidats de toute la Côte d’Ivoire et d’Afrique de l’Ouest',
                'Cours du lundi au vendredi, à Cocody',
            ]),
            ('h2', 'Admission : comment s’inscrire à l’école hôtelière ?'),
            ('liste', [
                ('Choisissez votre formation', 'Consultez les fiches métiers ou faites le test d’orientation.'),
                ('Remplissez la fiche en ligne', 'La <a class="link" href="inscription.html">fiche d’inscription</a> se remplit en quelques minutes ; nous vous rappelons sous 48 h.'),
                ('Passez l’entretien', 'Un entretien de motivation permet de vérifier que la formation correspond à votre projet.'),
                ('Complétez votre dossier', '2 photos d’identité récentes, 1 copie de la pièce d’identité et 1 CV.'),
            ]),
            ('h2', 'Vous habitez hors d’Abidjan ?'),
            ('p', 'Bouaké, Yamoussoukro, San-Pédro, Daloa, Korhogo… Les formations sont ouvertes aux candidats de tout le pays et des '
                  'pays d’Afrique de l’Ouest. Remplissez la fiche d’inscription en ligne depuis chez vous : notre équipe vous rappelle '
                  f'pour l’entretien d’inscription. Pour toute question sur votre situation, appelez-nous ou écrivez-nous sur WhatsApp au {TEL}.'),
            ('h2', 'Où se trouve l’école hôtelière ?'),
            ('p', 'L’école est à Angré Star 14, dans la commune de Cocody, à Abidjan (code de localisation Google : 92JH+FW). Elle vous '
                  'accueille du lundi au vendredi, de 8h à 17h, et reçoit des stagiaires de toutes les communes : Cocody, Yopougon, Abobo, '
                  'Adjamé, Plateau, Marcory, Koumassi, Treichville, Port-Bouët, Bingerville… <a class="link" href="contact.html">Voir le plan d’accès</a>.'),
        ],
        'faq_titre': 'Questions fréquentes sur l’école hôtelière',
        'faq': [
            ('Quelle est la meilleure école hôtelière d’Abidjan ?',
             'La meilleure école est celle qui vous prépare réellement au métier que vous visez. Comparez la certification délivrée, la '
             'place de la pratique, l’expérience des formateurs et le stage proposé. EchoResta délivre une double certification '
             'internationale (Côte d’Ivoire et Australie), garantit un stage de 6 mois dans les plus grands hôtels et fait enseigner des '
             'professionnels en activité. Venez visiter l’école sur rendez-vous pour vous faire votre propre avis.'),
            ('Quelles formations propose l’école hôtelière EchoResta ?',
             'Dix formations réparties en deux pôles. Hôtellerie et tourisme : valet et femme de chambre, gouvernante, réceptionniste et '
             'audit de nuit, directeur d’hôtel, anglais pour l’hôtellerie et le tourisme. Restauration : serveur et hôtesse, maître '
             'd’hôtel, cuisinier, barman et mixologie, directeur de restaurant.'),
            ('Peut-on entrer dans une école hôtelière sans le BAC ?',
             'Oui. Les formations de niveau débutant (valet / femme de chambre, serveur / hôtesse, cuisinier) et celles ouvertes à tous '
             'les niveaux (bar et mixologie, anglais) ne demandent pas de diplôme. Le niveau BAC est conseillé pour la réception ; la '
             'direction d’hôtel demande un BAC+2 ou une expérience en hôtellerie.'),
            ('Combien coûte une formation à l’école hôtelière ?',
             f'Le tarif dépend de la formation choisie. Un conseiller vous le communique par téléphone, sur WhatsApp au {TEL} ou lors '
             'de l’entretien d’inscription. Un échéancier peut être mis en place pour payer en plusieurs fois.'),
            ('Existe-t-il une formation en hôtellerie pour adultes à Abidjan ?',
             'Oui. EchoResta accueille des adultes sans emploi, des salariés qui veulent se reconvertir ou évoluer et des entrepreneurs. '
             'Le niveau demandé est précisé sur chaque formation, et un entretien de motivation permet de choisir le parcours adapté à '
             'votre expérience.'),
            ('EchoResta est-elle un lycée hôtelier ?',
             'Non. EchoResta est une école de formation professionnelle aux métiers de l’hôtellerie et de la restauration, située à '
             'Cocody (Angré Star 14). Chaque parcours prépare à un métier précis et associe cours, ateliers pratiques et immersion en entreprise.'),
            ('École hôtelière ou formation sur le tas : quelle différence ?',
             'Sur le tas, on apprend les habitudes d’un seul établissement, souvent sans explication. À l’école, on apprend les standards '
             'du métier et les raisons de chaque geste, avec des formateurs qui corrigent en direct, puis on les applique pendant le '
             'stage. La double certification internationale (Côte d’Ivoire et Australie) atteste ensuite de votre niveau auprès des employeurs.'),
            ('Peut-on combiner plusieurs formations ?',
             'Oui. L’anglais, par exemple, est un bon complément d’une formation métier (réception, service, bar) pour être à l’aise '
             'avec une clientèle étrangère. Pour organiser un parcours associant plusieurs formations, contactez-nous : un conseiller vous renseigne.'),
        ],
        'encadre': ('L’école en bref', [
            ('i-pin', 'Adresse', 'Angré Star 14, Cocody'),
            ('i-clock', 'Horaires', 'Lun – Ven, 8h – 17h'),
            ('i-award', 'Certification', 'Double : Côte d’Ivoire &amp; Australie'),
            ('i-building', 'Stage', '6 mois garanti, grands hôtels'),
        ]),
        'boutons': [('inscription.html', 'S’inscrire en ligne'), ('rendez-vous.html', 'Visiter l’école')],
        'wa': 'Bonjour EchoResta, je souhaite des informations sur votre école hôtelière.',
        'cta': ('Prêt(e) à rejoindre l’école ?', 'Les inscriptions pour la prochaine session sont ouvertes. Réservez votre place dès maintenant.',
                [('inscription.html', 'Je m’inscris'), ('formations.html', 'Voir les formations')]),
    },

    # ================================================================ École de cuisine
    {
        'fichier': 'ecole-de-cuisine-abidjan.html',
        'h1': 'École de cuisine à Abidjan : devenez cuisinier professionnel',
        'fil': 'École de cuisine',
        'parent': ('formations.html', 'Formations'),
        'fond': 'images/cuisinier.jpg',
        'sous_titre': 'Cuisine ivoirienne et internationale, pâtisserie, hygiène HACCP : une formation pratique encadrée par des chefs, à Cocody.',
        'image': ('hero-cuisine.jpg', 'Brigade de cuisine en formation à l’école hôtelière EchoResta d’Abidjan'),
        'blocs': [
            ('p', 'Vous cherchez une <b>école de cuisine à Abidjan</b> ? EchoResta, école de l’hôtellerie et de la restauration installée '
                  'à Angré Star 14, dans la commune de Cocody, forme des cuisiniers prêts à travailler en restaurant, en hôtel ou chez un '
                  'traiteur. La formation est de niveau débutant : aucun diplôme ni expérience n’est exigé pour commencer.'),
            ('h2', 'Ce que vous apprenez à l’école de cuisine'),
            ('programme', 'cuisinier'),
            ('h2', 'Ce que vous saurez faire à la fin de la formation'),
            ('savoir', 'cuisinier'),
            ('h2', 'Cuisine ivoirienne, cuisine internationale et pâtisserie'),
            ('p', 'Le programme associe les deux cuisines que demandent les établissements d’Abidjan : la cuisine ivoirienne et africaine '
                  '(garba, kedjenou, sauce graine, attiéké revisités) et la cuisine internationale, avec les classiques français, '
                  'méditerranéens et asiatiques. La pâtisserie fait aussi partie de la formation : pâtes de base, crèmes et desserts à '
                  'l’assiette, les bases qu’un cuisinier doit maîtriser en restaurant comme en hôtel.'),
            ('h2', 'Des cours de cuisine en conditions réelles'),
            ('p', 'À l’école, la cuisine s’apprend en cuisinant. Les ateliers se déroulent en petits groupes, encadrés par des chefs en '
                  'activité qui corrigent vos gestes en direct : taillage, cuissons, sauces, dressage, organisation du poste. Vous apprenez '
                  'aussi à travailler en brigade, avec la mise en place, les fiches techniques et le calcul du coût matière, comme dans une '
                  'vraie cuisine professionnelle.'),
            ('p', 'Les règles d’hygiène et de sécurité alimentaire (méthode HACCP, chaîne du froid, plan de nettoyage) sont enseignées dès '
                  'le premier module : elles sont exigées par tous les restaurants, hôtels et traiteurs.'),
            ('h2', 'Une journée type en cuisine'),
            ('p', 'Voici le rythme d’un cuisinier dans un restaurant. Vous le découvrez en conditions réelles pendant le stage de 6 mois '
                  'garanti dans les plus grands hôtels.'),
            ('journee', 'cuisinier'),
            ('h2', 'Les qualités d’un bon cuisinier'),
            ('qualites', 'cuisinier'),
            ('p', 'Pas besoin de toutes les avoir au départ : l’organisation, la rapidité et la résistance au stress se travaillent en '
                  'cuisine, séance après séance.'),
            ('h2', 'Une école de cuisine ouverte à toute la Côte d’Ivoire'),
            ('p', 'La formation s’adresse aux débutants passionnés de cuisine, aux personnes qui veulent se reconvertir et aux porteurs de '
                  'projet qui préparent l’ouverture d’un restaurant, d’un maquis ou d’une activité de traiteur. Elle est ouverte aux '
                  'candidats de toutes les communes d’Abidjan, de l’intérieur du pays et des pays d’Afrique de l’Ouest.'),
            ('points', [
                'Niveau débutant : sans diplôme ni expérience',
                'Ateliers pratiques encadrés par des chefs',
                'Double certification internationale (Côte d’Ivoire et Australie)',
                'Stage de 6 mois garanti dans les plus grands hôtels',
                'Paiement possible en plusieurs fois',
                'École à Cocody, Angré Star 14',
            ]),
            ('h2', 'Après l’école de cuisine : quels débouchés ?'),
            ('p', 'Après la formation, vous débutez comme commis de cuisine, puis vous évoluez avec l’expérience vers les postes de chef '
                  'de partie, de sous-chef et de chef de cuisine.'),
            ('carriere', 'cuisinier'),
            ('lieux', 'cuisinier'),
            ('p', 'Vous voulez ouvrir votre propre restaurant ? Complétez la cuisine par la formation <a class="link" '
                  'href="formation-directeur-restaurant.html">directeur de restaurant</a> : coût matière, carte, rentabilité et management. '
                  'Découvrez aussi les autres métiers de la restauration : <a class="link" href="formation-serveur-hotesse.html">serveur et '
                  'hôtesse</a>, <a class="link" href="formation-maitre-hotel.html">maître d’hôtel</a> et <a class="link" '
                  'href="formation-bar-mixology.html">barman</a>.'),
        ],
        'faq_titre': 'Questions fréquentes sur l’école de cuisine',
        'faq': [
            ('Quelle école de cuisine choisir à Abidjan ?',
             'Choisissez une école où l’on cuisine à chaque séance, encadré par des chefs en activité, qui enseigne l’hygiène HACCP et '
             'qui vous ouvre les portes des établissements. À EchoResta, la formation de cuisinier se termine par une double '
             'certification internationale (Côte d’Ivoire et Australie) et un stage de 6 mois garanti dans les plus grands hôtels. '
             'Vous pouvez visiter l’école sur rendez-vous.'),
            ('Faut-il savoir cuisiner avant d’entrer à l’école de cuisine ?',
             'Non. La formation est de niveau débutant et commence par l’hygiène et les techniques de base : taillage des légumes, '
             'fonds, sauces et cuissons. La passion du goût et l’envie d’apprendre comptent plus que l’expérience.'),
            ('Quel est le prix de l’école de cuisine ?',
             f'Le tarif de la formation de cuisinier vous est communiqué par un conseiller, par téléphone ou sur WhatsApp au {TEL}, '
             'ou lors de l’entretien d’inscription. Un échéancier peut être mis en place pour payer en plusieurs fois.'),
            ('Combien de temps dure la formation en cuisine ?',
             'Le calendrier de la prochaine session vous est présenté lors de l’entretien d’inscription. Après la formation, chaque '
             'stagiaire qui la valide effectue un stage de 6 mois garanti dans les plus grands hôtels, pour mettre en pratique ce qu’il a appris.'),
            ('Peut-on apprendre la pâtisserie ?',
             'Oui. La pâtisserie est un module de la formation de cuisinier : pâtes de base, crèmes et desserts à l’assiette. Elle donne '
             'les bases attendues d’un cuisinier en restaurant, en hôtel ou chez un traiteur.'),
            ('Proposez-vous des cours de cuisine ?',
             'Les cours de cuisine d’EchoResta font partie de la formation professionnelle de cuisinier : ils préparent à exercer le '
             'métier en restaurant, en hôtel ou chez un traiteur. Pour toute autre demande, appelez-nous ou écrivez-nous sur WhatsApp : '
             'un conseiller vous répond.'),
            ('Où se trouve l’école de cuisine ?',
             'À Angré Star 14, dans la commune de Cocody, à Abidjan (code de localisation Google : 92JH+FW). L’école vous accueille du '
             'lundi au vendredi, de 8h à 17h. Les candidats de l’intérieur du pays et d’Afrique de l’Ouest peuvent s’inscrire en ligne.'),
        ],
        'encadre': ('La formation en bref', [
            ('i-level', 'Niveau', 'Débutant'),
            ('i-award', 'Certification', 'Double : Côte d’Ivoire &amp; Australie'),
            ('i-building', 'Stage', '6 mois garanti, grands hôtels'),
            ('i-pin', 'Lieu', 'Angré Star 14, Cocody'),
        ]),
        'boutons': [('inscription.html?formation=cuisinier', 'S’inscrire à la formation'), ('rendez-vous.html?formation=cuisinier', 'Prendre rendez-vous')],
        'wa': 'Bonjour EchoResta, je suis intéressé(e) par votre école de cuisine.',
        'cta': ('Faites de votre passion un métier', 'Les inscriptions pour la prochaine session sont ouvertes. Réservez votre place dès maintenant.',
                [('inscription.html?formation=cuisinier', 'Je m’inscris'), ('formation-cuisinier.html', 'Voir la fiche cuisinier')]),
    },

    # ================================================================ Hôtellerie et restauration
    {
        'fichier': 'metiers-hotellerie-restauration.html',
        'h1': 'Hôtellerie et restauration : les métiers et les formations à Abidjan',
        'fil': 'Hôtellerie et restauration',
        'fond': 'images/hero-cuisine.jpg',
        'sous_titre': 'Réception, étages, cuisine, salle, bar, direction : comprendre le secteur et trouver le métier qui vous correspond.',
        'image': ('maitre-hotel.jpg', 'Maître d’hôtel accueillant les clients dans la salle d’un restaurant d’hôtel'),
        'blocs': [
            ('p', 'L’<b>hôtellerie et la restauration</b> regroupent les métiers de l’accueil, de l’hébergement et du repas. C’est un '
                  'secteur au cœur du tourisme, qui offre à la fois des postes accessibles rapidement et de vraies carrières '
                  'd’encadrement et de direction. Voici comment il s’organise, et comment s’y former à Abidjan.'),
            ('h2', 'L’hôtellerie : accueillir et héberger'),
            ('p', 'L’hôtellerie désigne l’activité des établissements qui hébergent des clients : hôtels, résidences hôtelières, resorts '
                  'et lodges. Un hôtel s’organise en plusieurs services qui travaillent ensemble : la réception (ou front office) accueille '
                  'les clients, gère les réservations et la facturation ; les étages, dirigés par la gouvernante, préparent les chambres ; '
                  'la restauration et le bar servent les repas et les boissons ; la direction pilote l’ensemble.'),
            ('metiers', ['hotellerie']),
            ('h2', 'La restauration : cuisiner et servir'),
            ('p', 'La restauration regroupe les établissements qui servent des repas : restaurants indépendants et gastronomiques, '
                  'restaurants d’hôtel, chaînes de restauration, maquis, traiteurs et événementiel, mais aussi bars et lounges. Deux '
                  'équipes y travaillent main dans la main : la cuisine, organisée en brigade autour du chef, et la salle, où l’on '
                  'accueille, conseille et sert les clients, sous la responsabilité du maître d’hôtel et du directeur de restaurant.'),
            ('metiers', ['restauration']),
            ('h2', 'Des métiers où l’on évolue'),
            ('p', 'Dans l’hôtellerie-restauration, on peut débuter sans diplôme et progresser avec l’expérience et la formation. Voici '
                  'quatre parcours types, du premier poste aux fonctions d’encadrement.'),
            ('h3', 'Aux étages'),
            ('carriere', 'valet-femme-chambre'),
            ('h3', 'À la réception'),
            ('carriere', 'audit-nuit'),
            ('h3', 'En salle'),
            ('carriere', 'serveur-hotesse'),
            ('h3', 'En cuisine'),
            ('carriere', 'cuisinier'),
            ('h2', 'Tourisme, hôtellerie et restauration'),
            ('p', 'Hôtels et restaurants sont au cœur du tourisme. À Abidjan, ils accueillent des voyageurs d’affaires, des touristes et '
                  'les participants de grands événements, souvent venus de l’étranger. Savoir les recevoir dans leur langue est un atout : '
                  'la formation <a class="link" href="formation-anglais-tourisme-hotellerie.html">anglais tourisme et hôtellerie</a> '
                  'prépare aux situations de l’accueil, de la réception et du restaurant.'),
            ('p', 'Les métiers de l’accueil s’exercent aussi hors de l’hôtel :'),
            ('lieux', 'anglais-tourisme-hotellerie'),
            ('h2', 'Pourquoi choisir l’hôtellerie-restauration ?'),
            ('points', [
                'Des métiers accessibles sans diplôme pour débuter',
                'Une évolution possible vers l’encadrement et la direction',
                'Des employeurs variés : hôtels, restaurants, bars, traiteurs, cliniques',
                'Le contact avec une clientèle du monde entier',
                'Des métiers concrets, qui s’apprennent en pratiquant',
                'La possibilité d’ouvrir un jour son propre établissement',
            ]),
            ('h2', 'Quel métier selon votre profil ?'),
            ('profils', None),
            ('h2', 'Se former à l’hôtellerie et à la restauration à Abidjan'),
            ('p', 'EchoResta, <a class="link" href="ecole-hoteliere-abidjan.html">école hôtelière à Abidjan</a>, forme à dix métiers du '
                  'secteur à Angré Star 14, Cocody. Chaque parcours associe cours, ateliers pratiques et immersion en entreprise, et se '
                  'termine par une double certification internationale (Côte d’Ivoire et Australie) et un stage de 6 mois garanti dans '
                  'les plus grands hôtels. Vous hésitez ? <a class="link" href="index.html#quiz">Faites le test d’orientation</a> en trois questions.'),
        ],
        'faq_titre': 'Questions fréquentes sur l’hôtellerie et la restauration',
        'faq': [
            ('Quelle est la différence entre hôtellerie et restauration ?',
             'L’hôtellerie concerne l’hébergement des clients : réception, étages, direction d’hôtel. La restauration concerne le repas : '
             'cuisine, service en salle, bar, direction de restaurant. Les deux se rejoignent dans les hôtels, qui ont souvent leur propre '
             'restaurant et leur bar.'),
            ('Quels métiers de l’hôtellerie-restauration recrutent le plus ?',
             'Les métiers de terrain sont les plus recherchés par les établissements : serveur et serveuse, cuisinier, femme et valet de '
             'chambre, réceptionniste et barman. Ils sont accessibles après une formation de niveau débutant, ou de niveau BAC conseillé '
             'pour la réception.'),
            ('Peut-on travailler dans l’hôtellerie sans diplôme ?',
             'Oui. Plusieurs métiers se commencent sans diplôme, après une formation pratique : valet ou femme de chambre, serveur ou '
             'hôtesse, cuisinier, barman. L’expérience permet ensuite d’évoluer vers des postes d’encadrement comme gouvernante ou maître d’hôtel.'),
            ('Quel métier choisir dans l’hôtellerie-restauration ?',
             'Tout dépend de ce que vous aimez : créer en cuisine, accueillir en salle ou à la réception, organiser aux étages, animer un '
             'bar ou diriger une équipe. Faites le test d’orientation de la page d’accueil ou prenez rendez-vous pour un entretien '
             'd’orientation à l’école.'),
            ('Faut-il parler anglais pour travailler dans l’hôtellerie ?',
             'Ce n’est pas obligatoire pour débuter, mais c’est un vrai atout dans les hôtels et restaurants qui reçoivent une clientèle '
             'internationale, surtout à la réception. La formation Anglais tourisme & hôtellerie est ouverte à tous les niveaux.'),
            ('Que signifient front office et housekeeping ?',
             'Ce sont les noms anglais de deux services de l’hôtel. Le front office est la réception : accueil, réservations, '
             'facturation. Le housekeeping est le service des étages : préparation des chambres et gestion du linge, sous la '
             'direction de la gouvernante.'),
        ],
        'encadre': ('Se former à EchoResta', [
            ('i-cap', 'Formations', '10 métiers, 2 pôles'),
            ('i-award', 'Certification', 'Double : Côte d’Ivoire &amp; Australie'),
            ('i-building', 'Stage', '6 mois garanti, grands hôtels'),
            ('i-pin', 'Adresse', 'Angré Star 14, Cocody'),
        ]),
        'boutons': [('formations.html', 'Voir les formations'), ('rendez-vous.html', 'Entretien d’orientation')],
        'wa': 'Bonjour EchoResta, j’aimerais être conseillé(e) sur les métiers de l’hôtellerie et de la restauration.',
        'cta': ('Trouvez votre métier', 'Trois questions suffisent pour découvrir la formation qui vous correspond.',
                [('index.html#quiz', 'Faire le test d’orientation'), ('formations.html', 'Voir les formations')]),
    },

    # ================================================================ Emploi
    {
        'fichier': 'emploi-hotellerie-restauration-abidjan.html',
        'h1': 'Emploi en hôtellerie et restauration à Abidjan',
        'fil': 'Emploi hôtellerie-restauration',
        'parent': ('recrutement.html', 'Recrutement'),
        'fond': 'images/serveur-hotesse.jpg',
        'sous_titre': 'Hôtels et restaurants qui recrutent, postes recherchés, CV : comment décrocher un emploi dans l’hôtellerie-restauration.',
        'image': ('directeur-restaurant.jpg', 'Responsable de salle au travail dans un restaurant, avec l’équipe en service'),
        'blocs': [
            ('p', 'Vous cherchez un <b>travail dans un hôtel ou un restaurant à Abidjan</b> ? Les établissements recrutent régulièrement du '
                  'personnel en salle, en cuisine, au bar, à la réception et aux étages. EchoResta, école de l’hôtellerie et de la '
                  'restauration, met en relation les candidats et les établissements qui recrutent grâce à son '
                  '<a class="link" href="recrutement.html">espace recrutement</a>.'),
            ('h2', 'Quels hôtels et restaurants recrutent à Abidjan ?'),
            ('p', 'Les employeurs de l’hôtellerie-restauration sont nombreux et variés : hôtels d’affaires et d’aéroport, résidences '
                  'hôtelières, resorts, restaurants indépendants et gastronomiques, chaînes de restauration, traiteurs et événementiel, '
                  'bars, lounges et rooftops, mais aussi cliniques privées et résidences de standing.'),
            ('p', 'Les besoins changent d’une semaine à l’autre. Le plus simple est de <a class="link" href="espace_candidat.html">déposer '
                  'votre fiche candidat</a> : les hôtels, restaurants et particuliers décrivent leurs besoins à notre équipe, qui vous met en '
                  'relation avec ceux qui recherchent votre profil.'),
            ('h2', 'Les postes les plus recherchés'),
            ('liste', [
                ('<a href="formation-serveur-hotesse.html">Serveur, serveuse, hôtesse</a>', 'Accueil des clients, service à table, prise de commande et encaissement, en restaurant comme en hôtel.'),
                ('<a href="formation-cuisinier.html">Cuisinier, commis de cuisine</a>', 'Préparation des produits, cuissons et dressage, en brigade, dans le respect des règles d’hygiène.'),
                ('<a href="formation-valet-femme-chambre.html">Femme de chambre, valet</a>', 'Préparation et remise en état des chambres selon les standards de l’hôtel.'),
                ('<a href="formation-audit-nuit.html">Réceptionniste, auditeur de nuit</a>', 'Accueil, réservations, facturation et clôture de la journée à la réception de l’hôtel.'),
                ('<a href="formation-bar-mixology.html">Barman, barmaid</a>', 'Préparation des cocktails et des boissons, conseil et service au comptoir.'),
                ('<a href="formation-gouvernante.html">Gouvernante</a>', 'Encadrement de l’équipe des étages, contrôle des chambres et gestion du linge.'),
                ('<a href="formation-maitre-hotel.html">Maître d’hôtel</a>', 'Direction du service en salle et accueil d’une clientèle exigeante.'),
                ('<a href="formation-directeur-restaurant.html">Directeur de restaurant</a>', 'Gestion des équipes, de la carte, des achats et de la rentabilité.'),
            ]),
            ('h2', 'Je cherche un travail dans un restaurant : par où commencer ?'),
            ('liste', [
                ('Choisissez votre poste', 'Salle, cuisine ou bar : ciblez un ou deux métiers qui correspondent à votre expérience et à vos envies.'),
                ('Préparez un CV clair', 'Coordonnées, emplois précédents avec les dates, formations, langues parlées et disponibilité, sur une page.'),
                ('Déposez votre fiche', 'Remplissez la <a class="link" href="espace_candidat.html">fiche candidat</a> et joignez votre CV, une photo récente et vos diplômes ou attestations.'),
                ('Préparez l’entretien', 'Ponctualité, présentation soignée et sens du service : les recruteurs y sont très attentifs.'),
            ]),
            ('h2', 'Un CV qui donne envie de vous recevoir'),
            ('points', [
                'Coordonnées à jour : téléphone et WhatsApp',
                'Une photo récente, de face, en tenue correcte',
                'Vos emplois précédents : employeur, poste et dates',
                'Vos formations et certifications',
                'Les langues parlées et votre niveau d’anglais',
                'Votre disponibilité',
            ]),
            ('h2', 'Les qualités recherchées par les recruteurs'),
            ('liste', [
                ('Ponctualité', 'Un service commence à l’heure : un retard désorganise toute l’équipe.'),
                ('Présentation soignée', 'Tenue propre, coiffure nette, sourire : vous êtes la première image de l’établissement.'),
                ('Sens du service', 'Écouter le client, anticiper ses besoins et rester aimable, même dans le rush.'),
                ('Esprit d’équipe', 'Salle, cuisine, étages, réception : dans un hôtel ou un restaurant, tout se fait en équipe.'),
                ('Rigueur et hygiène', 'Respect des standards, des règles d’hygiène et des procédures de l’établissement.'),
                ('Discrétion', 'Indispensable aux étages, à la réception et auprès d’une clientèle de marque.'),
            ]),
            ('h2', 'Travailler de nuit dans un hôtel ou un bar'),
            ('p', 'Un hôtel fonctionne jour et nuit : la réception de nuit et l’audit de nuit (night auditor) recherchent des profils '
                  'rigoureux, calmes et à l’aise avec les chiffres. Les bars, lounges et restaurants qui ouvrent le soir recrutent des '
                  'barmen, des barmaids et des serveurs. Les horaires et la rémunération sont fixés par chaque employeur ; dans la fiche '
                  'candidat, vous indiquez votre disponibilité et votre salaire idéal.'),
            ('h2', 'Emploi logé, temps plein ou temps partiel'),
            ('p', 'Certains postes sont logés sur le lieu de travail, d’autres non : ces conditions dépendent de chaque établissement. Dans '
                  'la fiche candidat, vous précisez si vous cherchez un emploi logé, à plein temps ou à temps partiel, le type de contrat '
                  'souhaité (CDI, CDD ou extra) et votre disponibilité. Notre équipe peut ainsi vous mettre en relation avec des '
                  'établissements qui correspondent à vos attentes.'),
            ('h2', 'CDI, CDD, extra : les types de contrat'),
            ('liste', [
                ('CDI', 'Contrat à durée indéterminée : un poste stable, sans date de fin.'),
                ('CDD', 'Contrat à durée déterminée : pour une période fixée à l’avance, par exemple un remplacement ou un renfort.'),
                ('Extra', 'Une mission ponctuelle, souvent pour un événement, un banquet ou un renfort de week-end.'),
                ('Stage', 'Une période en entreprise pendant ou après une formation, comme le stage de 6 mois garanti des formations EchoResta.'),
            ]),
            ('p', 'Dans la fiche candidat, cochez le ou les contrats qui vous intéressent : CDI, CDD ou extra.'),
            ('h2', 'Se former pour décrocher un emploi plus facilement'),
            ('p', 'Les établissements recherchent du personnel formé aux standards du métier. Les formations d’EchoResta associent cours, '
                  'ateliers pratiques et immersion en entreprise, et se terminent par une double certification internationale (Côte '
                  'd’Ivoire et Australie) et un stage de 6 mois garanti dans les plus grands hôtels : une première expérience qui compte '
                  'sur un CV. <a class="link" href="formations.html">Voir les formations</a>.'),
            ('h2', 'Vous recrutez du personnel ?'),
            ('p', 'Hôtel, restaurant, lounge, traiteur ou particulier : décrivez votre besoin dans la <a class="link" '
                  'href="espace_client.html">fiche de recherche du personnel</a>. Notre équipe vous propose des profils formés aux métiers '
                  'de l’hôtellerie et de la restauration.'),
        ],
        'faq_titre': 'Questions fréquentes sur l’emploi en hôtellerie-restauration',
        'faq': [
            ('Comment trouver un emploi dans un hôtel à Abidjan ?',
             'Préparez un CV à jour, ciblez les postes qui correspondent à votre expérience et déposez votre fiche dans l’espace candidat '
             'd’EchoResta, avec votre CV, votre photo et vos diplômes : notre équipe vous met en relation avec des hôtels et des '
             'restaurants qui recrutent.'),
            ('Je n’ai pas d’expérience : puis-je travailler dans un restaurant ?',
             'Oui. Plusieurs postes sont accessibles aux débutants, comme commis de cuisine, serveur ou plongeur. Une formation de niveau '
             'débutant (serveur / hôtesse, cuisinier) vous apprend les gestes du métier et se termine par un stage de 6 mois garanti, une '
             'première expérience à mettre sur votre CV.'),
            ('Comment postuler avec l’espace candidat ?',
             'Remplissez la fiche candidat en ligne : identité, expériences, emplois recherchés et conditions de travail. Joignez votre CV '
             '(PDF, Word ou photo), une photo récente et, si vous en avez, vos diplômes et attestations, 4 Mo maximum par fichier. Ils '
             'arrivent à notre équipe avec votre fiche.'),
            ('Existe-t-il des emplois logés dans l’hôtellerie-restauration ?',
             'Certains établissements proposent un logement sur le lieu de travail, d’autres non. Dans la fiche candidat, répondez à la '
             'question « Logé ? » (oui, non ou peu importe) pour être mis en relation avec des établissements qui correspondent à vos attentes.'),
            ('Les hôtels recrutent-ils pour travailler de nuit ?',
             'Oui. Les hôtels ont besoin de personnel à la réception et à l’audit de nuit, et les bars et lounges recrutent pour le service '
             'du soir. La formation réceptionniste et audit de nuit prépare à la tenue de la réception de nuit et à la clôture de la journée.'),
            ('Faut-il une photo pour postuler ?',
             'Oui. La fiche candidat demande une photo récente, de face, en tenue correcte : dans l’hôtellerie-restauration, la '
             'présentation fait partie du métier. Joignez aussi votre CV et, si vous en avez, vos diplômes et attestations de travail.'),
        ],
        'encadre': ('Trouver un emploi', [
            ('i-case', 'Postes', 'Salle, cuisine, bar, réception, étages'),
            ('i-clipboard', 'Documents', 'CV, photo, diplômes'),
            ('i-phone', 'Une question ?', TEL),
        ]),
        'boutons': [('espace_candidat.html', 'Déposer ma fiche candidat'), ('espace_client.html', 'Je recrute du personnel')],
        'wa': 'Bonjour EchoResta, je cherche un emploi en hôtellerie-restauration.',
        'cta': ('Déposez votre candidature', 'Remplissez la fiche candidat en quelques minutes et soyez mis en relation avec des hôtels et restaurants qui recrutent.',
                [('espace_candidat.html', 'Je dépose ma fiche'), ('formations.html', 'Voir les formations')]),
    },
]

# Liens « À lire aussi » (encadré latéral, pied de page, plan du site)
LIENS_GUIDES = [
    ('ecole-hoteliere-abidjan.html', 'École hôtelière à Abidjan'),
    ('ecole-de-cuisine-abidjan.html', 'École de cuisine à Abidjan'),
    ('metiers-hotellerie-restauration.html', 'Métiers de l’hôtellerie et de la restauration'),
    ('emploi-hotellerie-restauration-abidjan.html', 'Emploi en hôtellerie-restauration'),
]

# Recherche du site : mots-clés de chaque guide
MOTS_CLES = {
    'ecole-hoteliere-abidjan.html': 'école hôtelière hôtellerie abidjan cocody formation qualifiante adulte admission inscription lycée',
    'ecole-de-cuisine-abidjan.html': 'école de cuisine cours de cuisine pâtisserie cuisinier chef abidjan cocody côte d’ivoire',
    'metiers-hotellerie-restauration.html': 'métiers hôtellerie restauration tourisme réception étages salle bar direction',
    'emploi-hotellerie-restauration-abidjan.html': 'emploi travail recrutement hôtel restaurant recrute serveuse cuisinier logé nuit cv',
}
