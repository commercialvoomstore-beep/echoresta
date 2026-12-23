// Pages en anglais : une par fichier contenu/en/<page>.html, à l'adresse /en/<page> (contenu/en/index.html → /en/).
import type { GetStaticPaths, GetStaticProps, PageConfig } from 'next';
import PageHtml from '@/components/PageHtml';
import { cheminsDe, lirePage, type Page } from '@/lib/pages';

export const config: PageConfig = { unstable_runtimeJS: false };

export const getStaticPaths: GetStaticPaths = async () => ({
  paths: cheminsDe('en').map(chemin => ({ params: { chemin } })),
  fallback: false,
});

export const getStaticProps: GetStaticProps<{ page: Page }> = async ({ params }) => {
  const page = lirePage('en', (params?.chemin as string[] | undefined) ?? []);
  return page ? { props: { page } } : { notFound: true };
};

export default PageHtml;
