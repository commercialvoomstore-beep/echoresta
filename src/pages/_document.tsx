// Document HTML commun à toutes les pages : <html lang="fr"> ou <html lang="en"> selon la langue de la page.
import { Head, Html, Main, NextScript, type DocumentProps } from 'next/document';

export default function Document({ __NEXT_DATA__ }: DocumentProps) {
  const langue = __NEXT_DATA__.props?.pageProps?.page?.langue === 'en' ? 'en' : 'fr';
  return (
    <Html lang={langue}>
      <Head />
      <body>
        <Main />
        <NextScript />
      </body>
    </Html>
  );
}
