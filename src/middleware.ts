// Adresses du site, comme sur l'ancien hébergement :
//   - pages sans « .html » : /formations ; les anciennes adresses en .html sont redirigées (308, définitif) ;
//   - accueil anglais à « /en/ » (avec « / » : ses liens relatifs en dépendent) ; « /en » y est redirigé ;
//   - une adresse terminée par « / » est redirigée vers la même adresse sans « / » (sauf « / » et « /en/ »).
// Les pages elles-mêmes sont dans src/pages (français) et src/pages/en (anglais).
import { NextResponse, type NextRequest } from 'next/server';

// new URL() et non req.nextUrl.clone() : NextURL retirerait le « / » final de « /en/ »
function rediriger(req: NextRequest, chemin: string) {
  return NextResponse.redirect(new URL(chemin + req.nextUrl.search, req.url), 308);
}

export function middleware(req: NextRequest) {
  const p = req.nextUrl.pathname;

  if (p.endsWith('.html')) {
    const sans = p.slice(0, -'.html'.length);
    return rediriger(req, sans === '/index' ? '/' : sans.endsWith('/index') ? sans.slice(0, -'index'.length) : sans);
  }
  if (p === '/en') return rediriger(req, '/en/');
  if (p.length > 1 && p.endsWith('/') && p !== '/en/') return rediriger(req, p.replace(/\/+$/, '') || '/');
  return NextResponse.next();
}

export const config = {
  // Ni les fichiers de Next.js, ni les formulaires (/api), ni les images, styles et scripts de public/
  matcher: ['/((?!_next/|api/|assets/|images/).*)'],
};
