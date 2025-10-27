from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from starlette.responses import PlainTextResponse
from typing import Optional
import re

app = FastAPI(title="Logo → Animation (Lite)")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def _wrap_with_style(svg: str, css: str) -> str:
    m = re.match(r'(<svg[^>]*>)', svg, flags=re.IGNORECASE | re.DOTALL)
    if not m:
        return svg
    head = m.group(1)
    rest = svg[len(head):]
    style = f"<style>\n{css}\n</style>\n"
    return head + style + rest

def _ensure_viewbox(svg: str) -> str:
    if "viewBox" in svg:
        return svg
    w_match = re.search(r'width="(\d+)', svg)
    h_match = re.search(r'height="(\d+)', svg)
    if w_match and h_match:
        w, h = w_match.group(1), h_match.group(1)
        return re.sub(r'<svg', f'<svg viewBox="0 0 {w} {h}"', svg, count=1)
    return re.sub(r'<svg', '<svg viewBox="0 0 1000 1000"', svg, count=1)

def preset_reveal(svg: str, duration: float = 1.8, stroke_width: float = 2.0):
    css = f'''
    .anim-root * {{
        animation-timing-function: ease-in-out;
    }}
    .anim-root {{ opacity: 0; animation: fadeIn {max(0.2, duration*0.35)}s forwards; }}
    .reveal-path {{
        fill: none !important;
        stroke-width: {stroke_width};
        stroke: currentColor;
        stroke-dasharray: 1000;
        stroke-dashoffset: 1000;
        animation: draw {duration}s forwards;
    }}
    @keyframes draw {{
        to {{ stroke-dashoffset: 0; }}
    }}
    @keyframes fadeIn {{
        to {{ opacity: 1; }}
    }}
    '''
    svg2 = re.sub(r'<path', r'<path class="reveal-path"', svg)
    svg2 = svg2.replace('<svg', '<svg class="anim-root"')
    svg2 = _ensure_viewbox(svg2)
    return _wrap_with_style(svg2, css)

def preset_bounce(svg: str, duration: float = 1.2):
    css = f'''
    .anim-root {{
        transform-origin: center;
        opacity: 0;
        transform: scale(0.8);
        animation: pop {duration}s cubic-bezier(.17,.67,.3,1.35) forwards;
    }}
    @keyframes pop {{
        20% {{ opacity: 1; transform: scale(1.05); }}
        60% {{ transform: scale(0.98); }}
        100% {{ opacity: 1; transform: scale(1); }}
    }}
    '''
    svg2 = svg.replace('<svg', '<svg class="anim-root"')
    svg2 = _ensure_viewbox(svg2)
    return _wrap_with_style(svg2, css)

def preset_shine(svg: str, duration: float = 1.6):
    css = f'''
    .anim-root {{ position: relative; overflow: visible; }}
    .shine {{ animation: sweep {duration}s ease-in-out forwards; }}
    @keyframes sweep {{
        0% {{ transform: translateX(-150%); opacity: 0.0; }}
        20% {{ opacity: 0.5; }}
        100% {{ transform: translateX(150%); opacity: 0; }}
    }}
    '''
    svg2 = svg.replace('<svg', '<svg class="anim-root"')
    svg2 = _ensure_viewbox(svg2)

    svg2 = re.sub(r'(<svg[^>]*>)', r'\1<defs><linearGradient id="shineGrad" x1="0" y1="0" x2="1" y2="0">'
                 r'<stop offset="0" stop-color="white" stop-opacity="0"/>'
                 r'<stop offset="0.5" stop-color="white" stop-opacity="0.7"/>'
                 r'<stop offset="1" stop-color="white" stop-opacity="0"/></linearGradient></defs>', svg2, count=1)

    overlay = '<rect class="shine" x="-50%" y="0" width="50%" height="100%" fill="url(#shineGrad)" style="mix-blend-mode:screen;" />'
    svg2 = svg2.replace('</svg>', overlay + '</svg>')
    return _wrap_with_style(svg2, css)

PRESETS = {
    "reveal": preset_reveal,
    "bounce": preset_bounce,
    "shine": preset_shine,
}

@app.post("/animate", response_class=PlainTextResponse)
async def animate_logo(
    file: UploadFile = File(...),
    style: Optional[str] = Form("reveal"),
    duration: Optional[float] = Form(1.8),
    stroke_width: Optional[float] = Form(2.0),
):
    if not file.filename.lower().endswith(".svg"):
        raise HTTPException(status_code=415, detail="Seuls les fichiers SVG sont pris en charge pour la version lite.")
    raw = (await file.read()).decode("utf-8", errors="ignore")
    fn = PRESETS.get(style or "reveal", preset_reveal)
    try:
        if fn is preset_reveal:
            animated = fn(raw, duration=float(duration or 1.8), stroke_width=float(stroke_width or 2.0))
        elif fn is preset_bounce:
            animated = fn(raw, duration=float(duration or 1.2))
        else:
            animated = fn(raw, duration=float(duration or 1.6))
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Erreur d'animation: {e}")
    return animated

@app.get("/health")
def health():
    return {"ok": True}