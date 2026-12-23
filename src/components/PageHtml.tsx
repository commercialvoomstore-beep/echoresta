// Affiche une page de contenu/ : balises de l'en-tête (dans <head>, avec next/head), puis le corps de la page tel quel.
// Aucun JavaScript de Next.js n'est envoyé au navigateur (voir « unstable_runtimeJS » dans src/pages) : seuls les scripts
// du site, au bas du corps (public/assets/data.js, main.js…), s'exécutent, comme avant.
import Head from 'next/head';
import type { Balise, Page } from '@/lib/pages';

// Attributs HTML → noms attendus par React
const NOMS_REACT: Record<string, string> = { hreflang: 'hrefLang', crossorigin: 'crossOrigin', 'http-equiv': 'httpEquiv', charset: 'charSet' };

function proprietes(b: Balise): Record<string, string> {
  return Object.fromEntries(Object.entries(b.attributs).map(([k, v]) => [NOMS_REACT[k] ?? k, v]));
}

function baliseTete(b: Balise, i: number) {
  if (b.nom === 'title') return <title key={i}>{b.texte}</title>;
  const p = proprietes(b);
  return b.nom === 'meta' ? <meta key={i} {...p} /> : <link key={i} {...p} />;
}

export default function PageHtml({ page }: { page: Page }) {
  return (
    <>
      <Head>
        {page.tete.map(baliseTete)}
        {page.donnees.map((json, i) => (
          <script key={`ld${i}`} type="application/ld+json" dangerouslySetInnerHTML={{ __html: json }} />
        ))}
      </Head>
      {/* « display: contents » : l'enveloppe n'a aucun effet sur la mise en page, le corps s'affiche comme avant */}
      <div style={{ display: 'contents' }} dangerouslySetInnerHTML={{ __html: page.corps }} />
    </>
  );
}
