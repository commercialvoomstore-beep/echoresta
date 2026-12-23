import type { NextConfig } from 'next';

// Next.js en mode « standalone » : l'image Docker (Dockerfile) ne contient que le serveur et les fichiers utiles.
const nextConfig: NextConfig = {
  output: 'standalone',
  poweredByHeader: false,
  // Les « / » en fin d'adresse sont gérés par src/middleware.ts, qui garde « /en/ » (accueil anglais) tel quel :
  // Next.js ne doit ni rediriger ni retoucher ces adresses lui-même.
  skipTrailingSlashRedirect: true,
  skipMiddlewareUrlNormalize: true,
};

export default nextConfig;
