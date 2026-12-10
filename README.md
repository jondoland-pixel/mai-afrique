# mai-afrique

Vitrine de **Maï Afrique** (tisanes, thés et gourmandises du terroir malien) pour le Forum Mali Kura, 11-12 décembre 2026, Bamako.

Site en ligne : https://jondoland-pixel.github.io/mai-afrique/

- Site statique : un seul `index.html` (CSS intégré), sans étape de build, publié par GitHub Pages depuis la racine de `main`.
- Images dans `assets/` (webp, plus `og-image.jpg` et favicons).
- Carte de visite imprimable : `carte/carte-de-visite-mai-afrique.pdf` (85 × 55 mm + 3 mm de fond perdu). Pour la régénérer avec une autre URL de QR code : `cd carte && python make_card.py https://nouvelle-url/` (polices Poppins requises : indiquer leur dossier avec la variable d'environnement `MAI_FONTS`).
