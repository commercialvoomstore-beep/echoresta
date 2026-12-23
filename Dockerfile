# syntax=docker/dockerfile:1

# Image de production du site EchoResta (Next.js), pour Coolify sur le VPS Hostinger (ou tout hôte Docker).
# Construction en plusieurs étapes : l'image finale ne contient que le serveur Next.js « standalone », les pages déjà
# préparées et les fichiers publics, sans le code source ni la totalité des node_modules.
# Les pages (contenu/) sont générées à l'avance par python3 _build/build.py et enregistrées dans le dépôt :
# Python n'est pas nécessaire ici.

FROM node:22-alpine AS base
WORKDIR /app
ENV NEXT_TELEMETRY_DISABLED=1

# --- Dépendances ------------------------------------------------------------
FROM base AS deps
COPY package.json package-lock.json ./
RUN npm ci --no-audit --no-fund

# --- Construction -------------------------------------------------------------
FROM base AS builder
COPY --from=deps /app/node_modules ./node_modules
COPY . .
RUN npm run build

# --- Exécution ------------------------------------------------------------------
FROM base AS runner
ENV NODE_ENV=production

# curl : utilisé par le contrôle de santé de Coolify (et par HEALTHCHECK ci-dessous) depuis le conteneur
RUN apk add --no-cache curl \
  && addgroup --system --gid 1001 nodejs \
  && adduser --system --uid 1001 nextjs

COPY --from=builder /app/public ./public
COPY --from=builder /app/contenu ./contenu
COPY --from=builder --chown=nextjs:nodejs /app/.next/standalone ./
COPY --from=builder --chown=nextjs:nodejs /app/.next/static ./.next/static

USER nextjs
EXPOSE 3000
ENV PORT=3000
ENV HOSTNAME=0.0.0.0

HEALTHCHECK --interval=30s --timeout=5s --start-period=15s --retries=3 \
  CMD curl -fsS -o /dev/null http://127.0.0.1:3000/ || exit 1

CMD ["node", "server.js"]
