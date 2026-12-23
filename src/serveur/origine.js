// Origine de la page qui envoie un formulaire ou un document : une adresse de la liste du site, ou une page servie par
// ce même serveur (même nom de domaine que la requête, par exemple l'adresse provisoire donnée par Coolify).
// Une requête sans en-tête Origin (outil, test automatique) est acceptée, comme avant.
// Code du serveur uniquement (jamais envoyé au navigateur).
export function origineAutorisee(req, origines) {
  const origine = req.headers.origin;
  if (!origine || origines.some(o => o.test(origine))) return true;
  const hote = String(req.headers['x-forwarded-host'] || req.headers.host || '').split(',')[0].trim();
  try { return Boolean(hote) && new URL(origine).host === hote; } catch { return false; }
}
