"""Gera banners (escuro e claro) para o topo do README de repositorios futuros.

Uso: python scripts/gerar_banners.py <pasta_saida>
Cria <pasta_saida>/<repo>/assets/banner-dark.svg e banner-light.svg.
"""
import sys
from pathlib import Path

from gerar_svgs import MONO, SANS, TEMAS, fundo, largura, quebrar, t

# Adicione seus repositorios aqui quando quiser gerar banners combinando com o perfil:
BANNERS: dict[str, tuple[str, str, str, list[str]]] = {}


def banner(c: dict, eyebrow: str, titulo: str, desc: str, stack: list[str]) -> str:
    w, h = 880, 224
    linhas = quebrar(desc, 96)[:2]
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{t(titulo)}">'
    ]
    out.append(fundo(w, h, c, "b", accent_a="p1", accent_b="p2"))
    out.append(
        f'  <text x="36" y="46" fill="{c["p1"]}" font-family="{MONO}" font-size="11" font-weight="600" letter-spacing="1.4">{t(eyebrow)}</text>'
    )
    out.append(
        f'  <text x="36" y="88" fill="{c["texto"]}" font-family="{SANS}" font-size="30" font-weight="700" letter-spacing="-0.5">{t(titulo)}</text>'
    )
    for k, linha in enumerate(linhas):
        out.append(f'  <text x="36" y="{118 + k * 20}" fill="{c["suave"]}" font-family="{SANS}" font-size="14">{t(linha)}</text>')
    x, y = 36, 118 + len(linhas) * 20 + 14
    cores = (c["p1"], c["p2"], c["p3"])
    for i, s in enumerate(stack):
        cor = cores[i % len(cores)]
        cw = int(largura(s, 12) + 42)
        out.append(
            f'''  <g transform="translate({x}, {y})">
    <rect width="{cw}" height="30" rx="8" fill="{c['chip']}" stroke="{c['chip_borda']}" stroke-width="1"/>
    <circle cx="14" cy="15" r="3.5" fill="{cor}"/>
    <text x="26" y="19.5" fill="{c['texto']}" font-family="{SANS}" font-size="12" font-weight="500">{t(s)}</text>
  </g>'''
        )
        x += cw + 10
    out.append("</svg>")
    return "\n".join(out)


def main(saida: str) -> None:
    for repo, (eb, tit, desc, stack) in BANNERS.items():
        pasta = Path(saida) / repo / "assets"
        pasta.mkdir(parents=True, exist_ok=True)
        for tema, c in TEMAS.items():
            (pasta / f"banner-{tema}.svg").write_text(banner(c, eb, tit, desc, stack), encoding="utf-8")
    print("ok:", len(BANNERS), "banners")


if __name__ == "__main__":
    main(sys.argv[1])
