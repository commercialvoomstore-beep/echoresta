// Page « introuvable » (erreur 404) pour toute adresse inconnue : contenu/404.html, comme sur l'ancien site.
import type { GetStaticProps, PageConfig } from 'next';
import PageHtml from '@/components/PageHtml';
import { pageIntrouvable, type Page } from '@/lib/pages';

export const config: PageConfig = { unstable_runtimeJS: false };

export const getStaticProps: GetStaticProps<{ page: Page }> = async () => ({ props: { page: pageIntrouvable() } });

export default PageHtml;
