# Logo → Animation — Version Lite

Prototype prêt à tester: upload d’un **SVG**, choix d’un **preset** (reveal/bounce/shine), réglage **durée** et **largeur de trait**, prévisualisation et **téléchargement en SVG animé**.

## Lancement rapide (sans Docker)

### 1) Backend
```bash
cd backend
python -m venv .venv && source .venv/bin/activate    # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

### 2) Frontend
```bash
cd frontend
npm install
# Optionnel: copier .env.example en .env et ajuster VITE_API_URL si nécessaire
npm run dev
```
Ouvre http://localhost:5173, puis charge un fichier SVG (tu peux tester avec les fichiers dans `/assets`).

## Lancement avec Docker (facultatif)
```bash
docker compose up --build
```
- API FastAPI sur http://localhost:8000
- Frontend servi par Nginx sur http://localhost:5173

## Notes
- Cette version Lite ne traite **que le SVG**. Pour des PNG/JPG, ajoute une étape de vectorisation (ex: potrace).
- Pour l’export vidéo (MP4/WebM), ajoute une étape de rasterisation (Playwright/Puppeteer) puis encodage `ffmpeg`.
- Les animations injectent du CSS directement dans le SVG. C’est léger, portable, idéal pour un MVP.

## Sécurité et marque
- Les couleurs et proportions du logo sont respectées.
- Le preset *reveal* remplace le remplissage par un trait pour un effet “dessin”. Ajuste `stroke_width` si besoin.

Bon test !