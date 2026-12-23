// Pages du site : fichiers HTML de contenu/, générés par « python3 _build/build.py » (textes dans _build/*.py).
//   contenu/<page>.html     → https://www.echoresta.ci/<page>      (contenu/index.html → /)
//   contenu/en/<page>.html  → https://www.echoresta.ci/en/<page>   (contenu/en/index.html → /en/)
//   contenu/404.html        → page « introuvable », pour toute adresse inconnue
// Chaque fichier est découpé en deux : les balises de l'en-tête (titre, description, liens hreflang, données structurées…)
// et le corps de la page, affichés tels quels par src/components/PageHtml.tsx. Ce code ne tourne que sur le serveur.
import fs from 'node:fs';
import path from 'node:path';

export type Langue = 'fr' | 'en';

/** Balise de l'en-tête : nom (title, meta, link) et attributs, ou texte pour <title>. */
export type Balise = { nom: 'title' | 'meta' | 'link'; attributs: Record<string, string>; texte?: string };

export type Page = {
  langue: Langue;
  /** Adresse de la page sur le site, ex. « /formations » ou « /en/ ». */
  adresse: string;
  tete: Balise[];
  /** Données structurées (JSON-LD) de l'en-tête. */
  donnees: string[];
  /** Corps de la page (contenu de <body>), liens rendus absolus. */
  corps: string;
};

const DOSSIER = path.join(process.cwd(), 'contenu');

/** Fichier HTML d'une page, ou null si elle n'existe pas. */
function fichierDe(langue: Langue, chemin: string[]): string | null {
  if (chemin.length > 1 || chemin.some(s => !/^[a-z0-9_-]+$/.test(s))) return null;
  const nom = chemin[0] ?? 'index';
  if (langue === 'fr' && nom === '404') return null; // la page « introuvable » n'a pas d'adresse
  const fichier = path.join(DOSSIER, ...(langue === 'en' ? ['en'] : []), `${nom}.html`);
  return fs.existsSync(fichier) ? fichier : null;
}

/** Toutes les pages d'une langue, pour la construction (generateStaticParams). */
export function cheminsDe(langue: Langue): string[][] {
  const dossier = langue === 'en' ? path.join(DOSSIER, 'en') : DOSSIER;
  return fs.readdirSync(dossier)
    .filter(f => f.endsWith('.html') && f !== '404.html')
    .map(f => f.slice(0, -'.html'.length))
    .sort()
    .map(nom => (nom === 'index' ? [] : [nom]));
}

const ENTITES: Record<string, string> = { amp: '&', lt: '<', gt: '>', quot: '"', apos: "'", nbsp: '\u00a0' };

/** Texte HTML → texte brut (React échappe lui-même à l'affichage). */
function decoder(t: string): string {
  return t.replace(/&(#x[0-9a-f]+|#\d+|[a-z]+);/gi, (tout, e: string) => {
    if (e[0] === '#') return String.fromCodePoint(e[1].toLowerCase() === 'x' ? parseInt(e.slice(2), 16) : parseInt(e.slice(1), 10));
    return ENTITES[e.toLowerCase()] ?? tout;
  });
}

function attributsDe(source: string): Record<string, string> {
  const attributs: Record<string, string> = {};
  for (const [, nom, , guillemets, simple, nu] of source.matchAll(/([a-zA-Z:-]+)(\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'>]+)))?/g)) {
    attributs[nom.toLowerCase()] = decoder(guillemets ?? simple ?? nu ?? '');
  }
  return attributs;
}

/** Adresse relative (ex. « assets/style.css », « ../formations ») → adresse absolue sur le site (« /assets/style.css »). */
function absolue(valeur: string, base: string): string {
  if (!valeur || /^([a-z][a-z0-9+.-]*:|\/|#)/i.test(valeur)) return valeur;
  const u = new URL(valeur, 'https://site.invalid' + base);
  return u.pathname + u.search + u.hash;
}

function liensAbsolus(html: string, base: string): string {
  return html
    .replace(/(\s(?:href|src|action|poster)=")([^"]*)"/g, (_, debut: string, v: string) => `${debut}${absolue(v, base)}"`)
    .replace(/url\((['"]?)([^'")]+)\1\)/g, (_, g: string, v: string) => `url(${g}${absolue(v, base)}${g})`);
}

const cache = new Map<string, Page>();

function lire(fichier: string, langue: Langue, adresse: string): Page {
  const deja = cache.get(fichier);
  if (deja) return deja;
  const html = fs.readFileSync(fichier, 'utf8');
  const tete = /<head>([\s\S]*?)<\/head>/.exec(html)?.[1];
  const corps = /<body>([\s\S]*)<\/body>/.exec(html)?.[1];
  if (tete === undefined || corps === undefined) throw new Error(`${fichier} : <head> ou <body> introuvable`);

  const balises: Balise[] = [];
  const donnees: string[] = [];
  // Seules ces balises sont attendues dans l'en-tête : une autre arrêterait la construction (rien n'est perdu en silence)
  const reste = tete.replace(/<title>([\s\S]*?)<\/title>|<script type="application\/ld\+json">([\s\S]*?)<\/script>|<(meta|link)\b([^>]*?)\/?>/g,
    (_, titre?: string, json?: string, nom?: 'meta' | 'link', attrs?: string) => {
      if (titre !== undefined) balises.push({ nom: 'title', attributs: {}, texte: decoder(titre.trim()) });
      else if (json !== undefined) donnees.push(json);
      else if (nom && attrs !== undefined) balises.push({ nom, attributs: attributsDe(attrs) });
      return '';
    });
  if (reste.trim()) throw new Error(`${fichier} : balise d'en-tête non prise en charge : ${reste.trim().slice(0, 120)}`);

  for (const b of balises) {
    if (b.nom === 'link' && b.attributs.href) b.attributs.href = absolue(b.attributs.href, adresse);
  }
  const page: Page = { langue, adresse, tete: balises, donnees, corps: liensAbsolus(corps, adresse) };
  cache.set(fichier, page);
  return page;
}

/** Page d'une adresse (langue + chemin), ou null si elle n'existe pas. */
export function lirePage(langue: Langue, chemin: string[]): Page | null {
  const fichier = fichierDe(langue, chemin);
  if (!fichier) return null;
  const adresse = (langue === 'en' ? '/en/' : '/') + (chemin[0] ?? '');
  return lire(fichier, langue, adresse);
}

/** Page « introuvable » (contenu/404.html), affichée pour toute adresse inconnue. */
export function pageIntrouvable(): Page {
  return lire(path.join(DOSSIER, '404.html'), 'fr', '/');
}
