"""Gera os paineis SVG do README do perfil (tema escuro e claro).

Paleta C: esmeralda + azul-aco + ambar sobre preto carbono (com versao clara automatica).
Uso: python scripts/gerar_svgs.py   (gera todos os SVGs em assets/)
"""
from pathlib import Path
from xml.sax.saxutils import escape

ASSETS = Path(__file__).resolve().parent.parent / "assets"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Roboto, Helvetica, Arial, sans-serif"
MONO = "'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace"

# Paleta C: esmeralda + azul-aco + ambar sobre preto carbono
TEMAS = {
    "dark": dict(
        bg0="#0A0F0E",
        bg1="#111917",
        borda="#1F2E2B",
        card="#131D1B",
        card_borda="#233632",
        chip="#162320",
        chip_borda="#263B36",
        texto="#F0FDF9",
        suave="#96AEA8",
        seta="#5A766F",
        p1="#34D399",  # esmeralda
        p2="#60A5FA",  # azul-aco
        p3="#FBBF24",  # ambar
        glow_op="0.17",
    ),
    "light": dict(
        bg0="#FFFFFF",
        bg1="#F2FAF7",
        borda="#D3E7E0",
        card="#FFFFFF",
        card_borda="#D2E4DD",
        chip="#EBF7F2",
        chip_borda="#C7E2D8",
        texto="#0E1F1C",
        suave="#4A635D",
        seta="#89A69F",
        p1="#059669",  # esmeralda
        p2="#2563EB",  # azul-aco
        p3="#D97706",  # ambar
        glow_op="0.09",
    ),
}


def t(texto: str) -> str:
    return escape(texto)


def largura(texto: str, tam: float, mono: bool = False) -> float:
    """Estima a largura em px de uma string para dimensionar pilulas sem corte."""
    if mono:
        return len(texto) * tam * 0.61
    total = 0.0
    for ch in texto:
        if ch in "iIljft1.,:;!'|· ":
            total += 0.34
        elif ch in "r()-/":
            total += 0.42
        elif ch in "mwMW@&%":
            total += 0.80
        elif ch.isupper():
            total += 0.66
        else:
            total += 0.55
    return total * tam


def quebrar(texto: str, max_chars: int) -> list[str]:
    linhas, atual = [], ""
    for palavra in texto.split():
        if len(atual) + len(palavra) + 1 > max_chars and atual:
            linhas.append(atual)
            atual = palavra
        else:
            atual = f"{atual} {palavra}".strip()
    if atual:
        linhas.append(atual)
    return linhas


def fundo(w: int, h: int, c: dict, gid: str, bar_w: int | None = None, accent_a: str = "p1", accent_b: str = "p2") -> str:
    bw = bar_w if bar_w is not None else min(440, w - 48)
    ca, cb = c[accent_a], c[accent_b]
    return f'''  <defs>
    <linearGradient id="{gid}bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{c['bg0']}"/>
      <stop offset="100%" stop-color="{c['bg1']}"/>
    </linearGradient>
    <linearGradient id="{gid}linha" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{ca}" stop-opacity="0.95"/>
      <stop offset="55%" stop-color="{cb}" stop-opacity="0.60"/>
      <stop offset="100%" stop-color="{cb}" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="{gid}glow" cx="92%" cy="8%" r="58%">
      <stop offset="0%" stop-color="{cb}" stop-opacity="{c['glow_op']}"/>
      <stop offset="100%" stop-color="{cb}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="{gid}glow2" cx="4%" cy="100%" r="55%">
      <stop offset="0%" stop-color="{ca}" stop-opacity="{c['glow_op']}"/>
      <stop offset="100%" stop-color="{ca}" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="16" fill="url(#{gid}bg)" stroke="{c['borda']}" stroke-width="1"/>
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="16" fill="url(#{gid}glow)"/>
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="16" fill="url(#{gid}glow2)"/>
  <rect x="24" y="1" width="{bw}" height="2" rx="1" fill="url(#{gid}linha)"/>
'''


# ---------------------------------------------------------------- HERO
def hero(c: dict) -> str:
    w, h = 880, 212
    chips = [
        ("ADS · Universidade Católica de Brasília (Último sem.)", c["p1"]),
        ("Aberto a oportunidades", c["p3"]),
        ("Brasília, DF", c["p2"]),
    ]
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Matheus Ali">'
    ]
    out.append(fundo(w, h, c, "h", accent_a="p1", accent_b="p2"))
    out.append(
        f'  <text x="36" y="46" fill="{c["p1"]}" font-family="{MONO}" font-size="11" font-weight="600" letter-spacing="1.4">'
        f'BACK-END &amp; FULL-STACK  ·  DADOS &amp; ETL  ·  AUTOMAÇÃO &amp; CLOUD</text>'
    )
    out.append(
        f'  <text x="36" y="88" fill="{c["texto"]}" font-family="{SANS}" font-size="31" font-weight="700" letter-spacing="-0.5">Matheus Ali</text>'
    )
    out.append(
        f'  <text x="36" y="120" fill="{c["suave"]}" font-family="{SANS}" font-size="14.5">'
        f'{t("Estudante do último semestre de Análise e Desenvolvimento de Sistemas na UCB.")}</text>'
    )
    x = 36
    for txt, cor in chips:
        cw = int(largura(txt, 12.2) + 46)
        out.append(
            f'''  <g transform="translate({x}, 148)">
    <rect width="{cw}" height="34" rx="9" fill="{c['chip']}" stroke="{c['chip_borda']}" stroke-width="1"/>
    <circle cx="16" cy="17" r="3.5" fill="{cor}"/>
    <text x="28" y="21.5" fill="{c['texto']}" font-family="{SANS}" font-size="12" font-weight="500">{t(txt)}</text>
  </g>'''
        )
        x += cw + 12
    out.append("</svg>")
    return "\n".join(out)


# ---------------------------------------------------------- PIPELINES
LINHAS = [
    (
        "ENGENHARIA BACK-END & APLICAÇÕES WEB",
        "p1",
        [
            ("01 · MODELAGEM", "Domínio & Banco SQL"),
            ("02 · API & REGRAS", "Java · TypeScript"),
            ("03 · SEGURANÇA", "Auth & Validação"),
            ("04 · QUALIDADE", "Testes Unit. & E2E"),
            ("05 · DEPLOY", "Docker, Git & Cloud"),
        ],
    ),
    (
        "PIPELINE DE DADOS, ETL & AUTOMAÇÃO",
        "p2",
        [
            ("01 · EXTRAÇÃO", "APIs & Origens"),
            ("02 · RELEVÂNCIA", "Regras & Limpeza"),
            ("03 · TRANSFORMAÇÃO", "Python · BODS · PDI"),
            ("04 · VALIDAÇÃO", "Integridade & SQL"),
            ("05 · ENTREGA", "Carga & Checagem"),
        ],
    ),
]


def pipelines(c: dict) -> str:
    w, h = 880, 260
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Arquitetura de trabalho">'
    ]
    out.append(fundo(w, h, c, "p", accent_a="p1", accent_b="p2"))
    for i, (titulo, cor_k, etapas) in enumerate(LINHAS):
        cor = c[cor_k]
        y0 = 32 + i * 124
        if i:
            out.append(f'  <line x1="32" y1="{y0 - 22}" x2="848" y2="{y0 - 22}" stroke="{c["borda"]}" stroke-width="1"/>')
        out.append(f'  <circle cx="38" cy="{y0}" r="3.5" fill="{cor}"/>')
        out.append(
            f'  <text x="50" y="{y0 + 4}" fill="{c["texto"]}" font-family="{MONO}" font-size="11" font-weight="600" letter-spacing="1.1">{t(titulo)}</text>'
        )
        for j, (rot, desc) in enumerate(etapas):
            x = 32 + j * 166
            y = y0 + 16
            out.append(
                f'''  <g transform="translate({x}, {y})">
    <rect width="152" height="64" rx="10" fill="{c['card']}" stroke="{c['card_borda']}" stroke-width="1"/>
    <rect width="3" height="64" rx="1.5" fill="{cor}" opacity="0.92"/>
    <text x="13" y="25" fill="{cor}" font-family="{MONO}" font-size="10" font-weight="600">{t(rot)}</text>
    <text x="13" y="45" fill="{c['texto']}" font-family="{SANS}" font-size="11.8" font-weight="500">{t(desc)}</text>
  </g>'''
            )
            if j < 4:
                ay = y + 32
                ax = x + 154
                out.append(
                    f'  <line x1="{ax}" y1="{ay}" x2="{ax + 9}" y2="{ay}" stroke="{c["seta"]}" stroke-width="1.4"/>'
                    f'<polyline points="{ax + 6},{ay - 3} {ax + 9},{ay} {ax + 6},{ay + 3}" fill="none" stroke="{c["seta"]}" '
                    f'stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/>'
                )
    out.append("</svg>")
    return "\n".join(out)


# ----------------------------------------------------------- FRENTES DE ATUACAO
FRENTES = [
    (
        "backend",
        "01 · BACK-END",
        "p1",
        "APIs REST & Arquitetura",
        "Construção de serviços back-end estruturados, modelagem de domínio, autenticação segura, regras de negócio e integração com bancos relacionais.",
        ["Java", "Spring Boot", "TypeScript", "Node.js", ".NET"],
    ),
    (
        "dados",
        "02 · DADOS & ETL",
        "p3",
        "Engenharia de Dados & SQL",
        "Extração, tratamento e carga entre sistemas, modelagem relacional, consultas SQL analíticas e validação de integridade entre origem e destino.",
        ["SQL", "PostgreSQL", "MySQL", "SAP BODS", "Pentaho"],
    ),
    (
        "fullstack",
        "03 · FULL-STACK",
        "p2",
        "Aplicações Web Modernas",
        "Interfaces responsivas e organizadas integradas a APIs e bancos em nuvem, com tipagem estrita, validação de dados e foco em clareza de uso.",
        ["Next.js", "React", "Tailwind", "Supabase", "Vercel"],
    ),
    (
        "qualidade",
        "04 · AUTOMAÇÃO & CLOUD",
        "p1",
        "Testes, RPA & Infraestrutura",
        "Automação de fluxos e coleta web, suítes de testes unitários e ponta a ponta, conteinerização com Docker e entrega contínua em nuvem.",
        ["Python", "Playwright", "Vitest", "Docker", "AWS"],
    ),
]


def card_generico(
    c: dict,
    gid: str,
    eyebrow: str,
    cor_k: str,
    titulo: str,
    desc: str,
    stack: list[str],
    mostrar_seta: bool = False,
) -> str:
    linhas = quebrar(desc, 62)[:4]
    w, h = 436, 192 if len(linhas) <= 3 else 208
    cor = c[cor_k]
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{t(titulo)}">'
    ]
    out.append(fundo(w, h, c, gid, bar_w=220, accent_a=cor_k, accent_b="p2" if cor_k != "p2" else "p1"))
    out.append(
        f'  <text x="24" y="38" fill="{cor}" font-family="{MONO}" font-size="10.5" font-weight="600" letter-spacing="1.2">{t(eyebrow)}</text>'
    )
    if mostrar_seta:
        out.append(
            f'  <text x="{w - 24}" y="38" text-anchor="end" fill="{c["seta"]}" font-family="{SANS}" font-size="14">↗</text>'
        )
    out.append(
        f'  <text x="24" y="64" fill="{c["texto"]}" font-family="{SANS}" font-size="17" font-weight="700" letter-spacing="-0.2">{t(titulo)}</text>'
    )
    for k, linha in enumerate(linhas):
        out.append(
            f'  <text x="24" y="{88 + k * 18}" fill="{c["suave"]}" font-family="{SANS}" font-size="12.2">{t(linha)}</text>'
        )
    x = 24
    for s in stack:
        cw = int(largura(s, 10.5, mono=True) + 20)
        if x + cw > w - 20:
            break
        out.append(
            f'''  <g transform="translate({x}, {h - 40})">
    <rect width="{cw}" height="23" rx="11.5" fill="{c['chip']}" stroke="{c['chip_borda']}" stroke-width="1"/>
    <text x="{cw / 2}" y="15.5" text-anchor="middle" fill="{cor}" font-family="{MONO}" font-size="10.5" font-weight="600">{t(s)}</text>
  </g>'''
        )
        x += cw + 7
    out.append("</svg>")
    return "\n".join(out)


# ----------------------------------------------------------- PROJETOS (PRONTO PARA ATIVAR)
# Quando quiser destacar projetos publicos no README, adicione tuplas aqui no formato:
# ("slug", "Nome do Projeto", "Descricao curta do que faz.", ["Tech 1", "Tech 2"])
# e rode: python scripts/gerar_svgs.py
PROJETOS: list[tuple[str, str, str, list[str]]] = []


def main() -> None:
    ASSETS.mkdir(exist_ok=True)
    for tema, c in TEMAS.items():
        (ASSETS / f"topo-{tema}.svg").write_text(hero(c), encoding="utf-8")
        (ASSETS / f"pipelines-{tema}.svg").write_text(pipelines(c), encoding="utf-8")
        for i, (slug, eyebrow, cor_k, titulo, desc, stack) in enumerate(FRENTES):
            svg = card_generico(c, f"f{i}", eyebrow, cor_k, titulo, desc, stack, mostrar_seta=False)
            (ASSETS / f"card-{slug}-{tema}.svg").write_text(svg, encoding="utf-8")
        for i, (slug, nome, desc, stack) in enumerate(PROJETOS):
            cor_k = ("p1", "p2", "p3")[i % 3]
            svg = card_generico(c, f"pr{i}", f"PROJETO {i + 1:02d}", cor_k, nome, desc, stack, mostrar_seta=True)
            (ASSETS / f"projeto-{slug}-{tema}.svg").write_text(svg, encoding="utf-8")
    print("ok:", len(list(ASSETS.glob("*.svg"))), "svgs")


if __name__ == "__main__":
    main()
