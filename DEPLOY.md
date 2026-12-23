# Déploiement sur Coolify (VPS Hostinger)

Le site est une application Next.js (sortie `standalone`) livrée avec son `Dockerfile` : Coolify la construit et la
lance comme n'importe quel service Docker. Les pages, les adresses, les formulaires et la base de données restent
les mêmes qu'avec Vercel.

## 1. Créer l'application dans Coolify

1. Dans Coolify : **+ New** → **Application**, à partir du dépôt GitHub `echoresta`, sur la branche à déployer
   (`claude/nextjs-migration`, ou `main` une fois la migration fusionnée).
2. **Build Pack** : choisissez **Dockerfile** (le `Dockerfile` à la racine est prêt : image `node:22-alpine`
   en plusieurs étapes, image finale d'environ 95 Mo).
3. **Ports Exposes** : `3000`.

## 2. Variables d'environnement (formulaires)

Dans l'application Coolify → **Environment Variables**, ajoutez (en « runtime », pas besoin au moment du build) :

| Variable           | Valeur |
|--------------------|--------|
| `DATABASE_URL`     | Chaîne de connexion de la base Neon : console Neon → le projet → **Connect** → `postgresql://…` |
| `MS_CLIENT_SECRET` | **Valeur** du secret client de l'application « Echoresta » (Microsoft Entra ID → Certificats et secrets) |

Facultatif (valeurs par défaut dans `src/pages/api/envoyer.js`) : `MS_TENANT_ID`, `MS_CLIENT_ID`,
`MAIL_FROM` (boîte qui envoie), `MAIL_TO` (boîte qui reçoit), toutes deux `contact@echoresta.ci` par défaut.

- Ces valeurs se saisissent **uniquement dans Coolify** : jamais dans le dépôt, ni dans un message.
- Sur Vercel, `DATABASE_URL` était ajoutée automatiquement par l'intégration Neon : sur Coolify, copiez-la depuis la
  console Neon. Les tables existantes (`demandes`, `fichiers`) sont reprises telles quelles, rien n'est perdu.
- Si vous n'avez plus la valeur du secret Microsoft (elle n'est affichée qu'une fois), créez un nouveau secret dans
  Entra ID et mettez-le dans Coolify (et dans Vercel tant que Vercel sert encore le site).
- Sans ces variables, le site s'affiche normalement, mais les formulaires proposent d'envoyer la demande sur WhatsApp.

Après un changement de variable : **Redeploy**.

## 3. Tester avant de changer le domaine

Coolify donne une adresse provisoire (par exemple `http://….sslip.io`). Vérifiez dessus :

- l'accueil, une formation, la version anglaise (`/en/`), une ancienne adresse en `.html` (redirigée) ;
- un formulaire (contact) : la demande doit arriver dans `contact@echoresta.ci` et dans la table `demandes`.
  Les formulaires acceptent les envois des pages servies par le même serveur : ils fonctionnent aussi sur cette adresse.

## 4. Domaine

1. Dans Coolify → l'application → **Domains** : `https://www.echoresta.ci,https://echoresta.ci`, puis choisissez la
   redirection **vers www** (l'adresse officielle du site, déclarée à Google, est `https://www.echoresta.ci/`).
2. Chez le gestionnaire du nom de domaine `echoresta.ci` : remplacez les enregistrements de Vercel par l'adresse IP
   du VPS (enregistrement **A** pour `echoresta.ci` et pour `www`).
3. Dès que le domaine pointe vers le VPS, Coolify obtient le certificat HTTPS (Let's Encrypt) tout seul.
4. Une fois le site vérifié sur le VPS, le projet Vercel peut être arrêté.

## 5. Contrôle de santé

L'image contient `curl` et un `HEALTHCHECK` (`GET http://127.0.0.1:3000/`). Vous pouvez activer le contrôle de santé
de Coolify sans autre réglage : un conteneur bloqué est détecté et un déploiement défaillant est annulé.

## 6. Mises à jour

- Chaque envoi (push) sur la branche suivie reconstruit et redéploie le site (déploiement automatique de Coolify).
- Pour modifier un texte : modifier `_build/*.py`, lancer `python3 _build/build.py` (met à jour `contenu/` et
  `public/`), puis enregistrer et envoyer sur GitHub. Voir le README.
- Après une mise en ligne sur `main`, le workflow GitHub « Vérification des pages en ligne » contrôle les 48 pages du
  sitemap sur `https://www.echoresta.ci`.

## 7. Journaux

Coolify → l'application → **Logs** : les erreurs de Neon et de Microsoft (envoi des e-mails) y apparaissent, comme
auparavant dans les journaux Vercel.

## Notes techniques

- Pages : les 49 pages (24 en anglais) et la page 404 sont préparées pendant la construction (`next build`) à partir
  des fichiers HTML de `contenu/`. Next.js les sert telles quelles, sans JavaScript ajouté (`unstable_runtimeJS: false`) :
  le code HTML, les adresses, le référencement et la vitesse sont ceux de l'ancien site.
- Adresses : `src/middleware.ts` redirige les anciennes adresses en `.html` (308), `/en` vers `/en/`, et retire le `/`
  final des autres adresses, comme le faisait Vercel.
- Formulaires : `src/pages/api/envoyer.js` et `src/pages/api/fichier.js` (même code qu'avant, voir le README).
- Essai en local de l'image : `docker build -t echoresta . && docker run -p 3000:3000 echoresta`, puis
  http://localhost:3000.
