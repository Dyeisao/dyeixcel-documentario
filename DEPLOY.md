# Deploy DyeiXcel Documentário (GitHub Pages / Cloudflare Pages / Vercel)

## Estrutura de saída
```
render/
├── dyeixcel_documentario_final.mp4   # vídeo final (1080p, ~17:30)
├── capitulos.txt                      # marcadores YouTube
└── legendas.ass                       # legendas (opcional)
```

## Opção 1: GitHub Pages (recomendado - grátis, ilimitado)
1. Crie repo `dyeixcel-documentario` (público)
2. Push da pasta `render/` para branch `gh-pages`
3. Ative Pages: Settings > Pages > Deploy from branch `gh-pages` / `/ (root)`
4. URL: `https://dyeison.github.io/dyeixcel-documentario/dyeixcel_documentario_final.mp4`

### GitHub Actions (`.github/workflows/deploy.yml`)
```yaml
name: Deploy to GitHub Pages
on:
  push:
    branches: [main]
    paths:
      - 'render/**'
jobs:
  deploy:
    runs-on: ubuntu-latest
    permissions:
      contents: read
      pages: write
      id-token: write
    steps:
      - uses: actions/checkout@v4
      - uses: actions/configure-pages@v4
      - uses: actions/upload-pages-artifact@v3
        with:
          path: render
      - uses: actions/deploy-pages@v4
```

## Opção 2: Cloudflare Pages (grátis, CDN global, custom domain)
1. Conecte repo GitHub no Cloudflare Pages
2. Build command: `echo "static"` (nenhum build)
3. Output directory: `render`
4. Deploy automático a cada push
5. URL: `https://dyeixcel-documentario.pages.dev/dyeixcel_documentario_final.mp4`

## Opção 3: Vercel (grátis, edge network)
```bash
cd render
vercel --prod
```
ou `vercel.json` na raiz:
```json
{
  "version": 2,
  "builds": [{ "src": "render/**", "use": "@vercel/static" }],
  "routes": [{ "src": "/(.*)", "dest": "/render/$1" }]
}
```

## Recomendação: GitHub Pages + Cloudflare Pages (duplo)
- GitHub Pages = source of truth
- Cloudflare Pages = CDN + cache + custom domain grátis
- Ambos deployam da mesma branch `gh-pages`

## Checklist pré-deploy
- [ ] Vídeo final em `render/dyeixcel_documentario_final.mp4`
- [ ] `capitulos.txt` com timestamps YouTube
- [ ] Thumbnail 1280x720 em `render/thumbnail.jpg`
- [ ] Descrição com marcadores copiada de `capitulos.txt`
- [ ] CTA na descrição: `https://aidtr.rf.gd/whatsapp`

## Comando rápido (após vídeo pronto)
```bash
cd /home/ubuntu/projetos/dyeixcel-historia
git add render/
git commit -m "docs: documentário final 17:30"
git push origin main
# GitHub Action sobe para gh-pages automaticamente
```