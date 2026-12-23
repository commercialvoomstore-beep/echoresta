// Pages en français : une par fichier contenu/<page>.html, à l'adresse /<page> (contenu/index.html → /).
// Toutes sont préparées pendant la construction (next build) : le serveur les envoie telles quelles.
import type { GetStaticPaths, GetStaticProps, PageConfig } from 'next';
import PageHtml from '@/components/PageHtml';
import { cheminsDe, lirePage, type Page } from '@/lib/pages';

// Page 100 % HTML : Next.js n'ajoute aucun script (les scripts du site sont dans la page elle-même)
export const config: PageConfig = { unstable_runtimeJS: false };

export const getStaticPaths: GetStaticPaths = async () => ({
  paths: cheminsDe('fr').map(chemin => ({ params: { chemin } })),
  fallback: false, // adresse sans fichier dans contenu/ → page introuvable (src/pages/404.tsx)
});

export const getStaticProps: GetStaticProps<{ page: Page }> = async ({ params }) => {
  const page = lirePage('fr', (params?.chemin as string[] | undefined) ?? []);
  return page ? { props: { page } } : { notFound: true };
};

export default PageHtml;
