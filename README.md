# EchoResta — site vitrine

Site de l’école de formation EchoResta, École de l’Hôtellerie & Restauration, Abidjan : application **Next.js**
déployée avec Docker sur **Coolify** (VPS Hostinger). Voir `DEPLOY.md` pour la mise en ligne.

## Organisation du dépôt

| Dossier | Contenu |
| --- | --- |
| `_build/` | Générateur Python des pages (textes, référencement, traduction anglaise) |
| `contenu/` | Pages HTML générées (`contenu/en/` : version anglaise), affichées par Next.js |
| `public/` | Fichiers servis tels quels : `assets/` (styles, scripts), `images/`, icônes, `robots.txt`, `sitemap.xml` |
| `src/pages/` | Next.js : `[[...chemin]].tsx` (pages françaises), `en/[[...chemin]].tsx` (anglaises), `404.tsx`, `api/` (formulaires) |
| `src/lib/pages.ts` | Lecture des pages de `contenu/` (en-tête, données structurées, corps) |
| `src/middleware.ts` | Adresses : redirection des anciennes adresses en `.html`, de `/en` vers `/en/`, du `/` final |
| `src/serveur/` | Code des formulaires (base Neon, e-mails Microsoft 365, PDF) |
| `Dockerfile`, `DEPLOY.md` | Image de production et guide Coolify |

Next.js prépare toutes les pages pendant la construction et les envoie telles quelles, **sans ajouter de JavaScript**
(`unstable_runtimeJS: false`) : le code HTML, l'apparence, les adresses et le référencement sont ceux de l'ancien site
statique. Seuls les scripts du site (`public/assets/data.js`, `main.js`) s'exécutent dans le navigateur.

## Voir le site sur son ordinateur

Avec Node.js 22 :

```
npm install
npm run dev
```

puis ouvrir http://localhost:3000. Version de production : `npm run build`, puis
`docker build -t echoresta . && docker run -p 3000:3000 echoresta`.

## Pages

| Fichier | Page |
| --- | --- |
| `index.html` | Accueil |
| `apropos.html` | À propos |
| `formations.html` | Catalogue des formations |
| `formation-*.html` | Fiche détaillée de chacune des 10 formations métiers |
| `inscription.html` | Fiche d'inscription (pays et nationalités d'Afrique de l'Ouest avec drapeaux) |
| `rendez-vous.html` | Prise de rendez-vous |
| `contact.html` | Contact |
| `404.html` | Page introuvable |

Les fichiers HTML sont dans `contenu/`. Les styles sont dans `public/assets/style.css`, les scripts dans
`public/assets/main.js` et les photos dans `public/images/`.

## Modifier le contenu

Les pages HTML sont générées par `_build/build.py`. Les textes des formations (durée, programme, journée type, évolution de carrière…) et le test d’orientation sont dans `_build/metiers.py`, le numéro WhatsApp en haut de `_build/build.py`.

Après une modification, régénérer les pages depuis la racine du dépôt :

```
python3 _build/build.py
```

La construction met à jour `contenu/` (pages) et `public/` (`sitemap.xml`, scripts de la version anglaise…).
Enregistrez ces fichiers avec la modification : Python n'est pas utilisé pendant la construction de l'image Docker.

## Mise en ligne (Coolify)

Voir `DEPLOY.md` : application Coolify construite à partir du `Dockerfile` (port 3000), variables d'environnement des
formulaires, domaine `www.echoresta.ci`. Chaque envoi sur la branche suivie redéploie le site.

## Référencement (Google)

- Titres, descriptions, titres H1 et textes des pages : `_build/seo.py`.
- Chaque page contient une URL canonique, des balises de partage (Open Graph) et des données structurées
  (école, formations, fil d'Ariane, questions fréquentes).
- `public/sitemap.xml` (avec les images de chaque page) et `public/robots.txt` sont générés automatiquement.
- Code de vérification Google Search Console : `GOOGLE_VERIFICATION` dans `_build/seo.py`.
- Si le site change d'adresse (nom de domaine), modifier `BASE_URL` dans `_build/seo.py` puis régénérer.
- À faire hors du site : déclarer le site dans Google Search Console (envoyer `sitemap.xml`)
  et créer la fiche Google Business Profile de l'école (adresse 92JH+FW, Angré Star 14).

## À compléter

- Remplacer les photos de `public/images/` par les originales (mêmes noms de fichiers).
- Vérifier les durées, niveaux et rythmes des formations dans `_build/metiers.py`.
- Formulaires : voir « Réception des formulaires » ci-dessous. L'adresse affichée sur le site reste contact@echoresta.ci.

## Espace recrutement

- `recrutement.html` : page d'accueil du recrutement avec deux boutons, vers `espace_client.html`
  (fiche de besoin de personnel, pour les établissements) et `espace_candidat.html` (fiche d'inscription candidat).
- Ces pages sont générées par `_build/recrutement.py` ; leurs fiches sont reçues comme les autres formulaires.
  La fiche candidat envoie les documents (CV, photo, diplômes) avec la fiche : voir « Documents des candidats » ci-dessous.
- Le style vient de Tailwind CSS, compilé dans `public/assets/recrutement.css` (classes préfixées `tw-`).
  Après avoir modifié les classes de ces pages, recompiler :
  `npx tailwindcss@3.4.17 -c _build/tailwind.config.js -i _build/tailwind.css -o public/assets/recrutement.css --minify`

## Version anglaise (dossier `contenu/en/`)

- Le bouton **FR / EN** de la barre du haut passe d'une langue à l'autre sur la même page.
- Les pages anglaises sont créées automatiquement à chaque `python3 _build/build.py`, à partir des pages françaises
  et du dictionnaire `_build/traduction_en.json` (texte français → texte anglais). Voir `_build/traduction.py`.
- Après une modification d'un texte français, la construction affiche « N texte(s) à traduire » : la liste est dans
  `_build/traduction_manquante.json`. Ajoutez chaque texte et sa traduction dans `_build/traduction_en.json`, puis relancez.
  Tant qu'un texte n'est pas traduit, il reste en français sur la page anglaise.
- Les balises `hreflang`, l'adresse canonique et le plan du site (`sitemap.xml`) indiquent à Google les deux versions.

## Adresses sans « .html »

- Les pages s'ouvrent sans extension : `https://www.echoresta.ci/formations`, `https://www.echoresta.ci/en/formation-cuisinier`…
- Next.js sert `contenu/formations.html` à l'adresse `/formations`, et `src/middleware.ts` redirige définitivement (308)
  les anciennes adresses en `.html` (les liens déjà partagés continuent de fonctionner).
- La construction retire `.html` de tous les liens internes, des adresses déclarées à Google et du `sitemap.xml`.
- Adresse du site déclarée à Google : `BASE_URL` dans `_build/seo.py` (actuellement `https://www.echoresta.ci/`).

## Contenu rédactionnel

- Les textes ajoutés aux pages (description des métiers, déroulement des formations, questions fréquentes, guide de choix,
  débouchés, étapes du recrutement) sont dans `_build/contenu.py`, à modifier pour changer le texte.
- Les pages « guides », qui répondent aux recherches Google les plus fréquentes (Search Console), sont dans `_build/guides.py` :
  `ecole-hoteliere-abidjan` (école hôtelière, formation pour adultes), `ecole-de-cuisine-abidjan` (école de cuisine, pâtisserie),
  `metiers-hotellerie-restauration` (hôtellerie, restauration, tourisme) et `emploi-hotellerie-restauration-abidjan`
  (hôtels qui recrutent, emploi logé, travail de nuit). Leurs titres et descriptions Google sont dans `PAGES` (`_build/seo.py`).
  Elles sont reliées depuis le pied de page (« Guides »), l'accueil, le plan du site et la recherche.
  Le sommaire cliquable en haut de chaque guide est créé automatiquement à partir des titres (`h2`) des sections.
- Règles : uniquement des faits vérifiables (adresse, horaires, niveaux, programme, certification, stage) ; pas de chiffre,
  de salaire, de durée, de partenaire ni de témoignage inventé.
- Après une modification, relancer `python3 _build/build.py` : la version anglaise signale les textes à traduire
  (voir « Version anglaise »).

## Réception des formulaires (Neon Postgres + Microsoft 365)

Tous les formulaires (contact, rendez-vous, inscription, recherche du personnel, recherche d'emploi) sont envoyés à la
route `/api/envoyer` (`src/pages/api/envoyer.js`), qui :
1. enregistre la demande dans la base **Neon Postgres**, table `demandes` (créée automatiquement au premier envoi) ;
2. l'envoie par e-mail dans la boîte **contact@echoresta.ci** (Microsoft 365, via Microsoft Graph, application
   « Echoresta » de Microsoft Entra ID, permission *Mail.Send* de type Application), avec « Répondre » vers le visiteur ;
3. note dans la colonne `envoi_email` si l'e-mail est parti.
Si rien n'a pu être enregistré ni envoyé, la page propose au visiteur d'envoyer sa demande sur WhatsApp.

Réglages, dans Coolify → l'application → Environment Variables (puis **Redeploy**), voir aussi `.env.example` :
- `MS_CLIENT_SECRET` : la **Valeur** du secret client (pas l'« ID du secret ») ;
- `DATABASE_URL` : chaîne de connexion de la base Neon (console Neon → **Connect**) ;
- facultatif : `MS_TENANT_ID`, `MS_CLIENT_ID`, `MAIL_FROM`, `MAIL_TO` (valeurs par défaut dans `src/pages/api/envoyer.js`).

Ce qui est enregistré pour chaque demande (table `demandes`) : les réponses complètes (`champs`), regroupées comme sur la
page (`sections`), et des colonnes lisibles pour chercher vite : `nom`, `telephone`, `email`, `societe`, `consentement`
(texte de la case cochée), `documents` (liste des documents avec leur lien), `envoi_email`, `accuse_email`.
Les tables sont créées et complétées automatiquement (`src/serveur/base.js`) : aucune manipulation dans Neon.

Consulter les demandes : console Neon → SQL Editor → `SELECT * FROM demandes ORDER BY recue_le DESC;`
Les candidatures avec leurs documents :
`SELECT d.id, d.recue_le, d.nom, d.telephone, f.champ, f.nom AS fichier, f.lien FROM demandes d JOIN fichiers f ON f.demande_id = d.id ORDER BY d.id DESC;`
En cas de problème : Coolify → l'application → Logs (les erreurs de Neon et de Microsoft y sont affichées).
Le secret client a une date d'expiration (Entra ID → Certificats et secrets) : le renouveler avant et mettre à jour Coolify.

### Documents des candidats (CV, photo, diplômes)

- La fiche candidat (`espace_candidat`) envoie chaque fichier à la route `/api/fichier` (`src/pages/api/fichier.js`) avant la
  fiche elle-même : 4 Mo au plus par fichier, formats PDF, Word, JPEG, PNG, WebP, HEIC (reconnus à leur contenu).
  Les photos sont réduites dans le navigateur (1600 px) : une photo de téléphone de 4 Mo arrive en 200 à 400 Ko.
- Les fichiers sont gardés dans la base Neon, table `fichiers` (contenu, nom, taille, type, demande liée, lien).
- L'e-mail de l'école joint les documents tant que le message reste sous la limite de Microsoft (4 Mo) ; chaque document
  a aussi un bouton « Ouvrir » (lien secret `https://www.echoresta.ci/api/fichier?n=…&k=…`), présent également dans le
  récapitulatif PDF de l'école. Le candidat reçoit la liste de ses documents, sans lien. La photo figure sur le PDF.
- Un fichier qui n'a pas pu être envoyé est signalé au candidat, qui peut alors l'envoyer sur WhatsApp.
- Place : l'offre gratuite de Neon donne 0,5 Go, soit plusieurs centaines de candidatures. Taille utilisée :
  `SELECT pg_size_pretty(pg_total_relation_size('fichiers'));`
