"""Gera os cartões do perfil. Execute: python3 tools/build-readme-assets.py."""
from pathlib import Path
from html import escape

OUT = Path(__file__).resolve().parents[1] / 'src' / 'ascii'
OUT.mkdir(parents=True, exist_ok=True)
GREEN = '#79e359'
def text(x, y, value, size=17, color='#c6d0c3'):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}">{escape(value)}</text>'
def card(name, title, height, content, width=880):
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title">
<title id="title">{escape(title)}</title>
<style>text{{font-family:'DejaVu Sans Mono',Consolas,monospace}}.cursor{{animation:blink 1.2s steps(1) infinite}}@keyframes blink{{50%{{opacity:0}}}}@media(prefers-reduced-motion:reduce){{.cursor{{animation:none}}}}</style>
<rect x=".5" y=".5" width="{width-1}" height="{height-1}" rx="10" fill="#0b100d" stroke="#27352b"/>
{content}
</svg>'''
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')

hero = text(32, 33, '~/ArielRSousa', 14, GREEN)
hero += '<path d="M1 52H879" stroke="#27352b"/>'
hero += text(40, 100, '$ whoami', 16, '#81927f')
hero += text(40, 164, 'ariel sousa.', 58, GREEN)
hero += text(42, 203, 'DESENVOLVIMENTO / SEGURANÇA / AUTOMAÇÃO', 17)
hero += text(42, 258, 'Escrevo código. Exploro sistemas.', 24, '#edf5ea')
hero += text(42, 293, 'Aprendo construindo.', 24, '#edf5ea')
hero += '<path d="M42 326H838" stroke="#27352b" stroke-dasharray="3 6"/>'
for y, line in [(364, '$ cat sobre.txt'), (400, 'Desenvolvimento de software e revisão de segurança.'), (430, 'Interesse em design seguro e hacking ético.'), (460, 'Sempre aprendendo algo novo e aberto a trocar ideias.')]:
    hero += text(42, y, line, 17, '#81927f' if y == 364 else '#c6d0c3')
hero += text(42, 503, '$', 17, GREEN) + '<rect class="cursor" x="64" y="487" width="10" height="20" fill="#79e359"/>'
# ASCII geométrico: identidade visual própria, sem foto ou dados de terceiros.
for i, line in enumerate(['    /\\    ', '   /++\\   ', '  /++++\\  ', ' /++/\\++\\ ', '/__/  \\__\\']):
    hero += text(630, 104+i*22, line, 20, '#466c42')
card('hero', 'Ariel Sousa — desenvolvimento, segurança e automação', 532, hero)
for name, label in [('github', 'GitHub ↗'), ('linkedin', 'LinkedIn ↗'), ('email', 'Email ↗'), ('instagram', 'Instagram ↗')]:
    card('btn-'+name, label, 48, text(20, 30, label, 16, GREEN), 190)

projects = [
 ('watranscribe', 'WATranscribe', 'Seus áudios do WhatsApp, por escrito.', 'Sem login extra, token ou API key.', 'JAVASCRIPT / WHATSAPP'),
 ('citadel', 'Citadel-Index', 'Um catálogo para explorar Ricks e Mortys do multiverso.', 'Busca e navegação em uma interface temática e responsiva.', 'TYPESCRIPT / WEB'),
 ('moneycash', 'moneyCash', 'Ganhos, gastos e saldo em um só lugar.', 'Relatórios financeiros e chatbot em um app Streamlit.', 'PYTHON / STREAMLIT'),
 ('bateponto', 'BatePontoBot-Discord', 'Registro de entrada e saída direto no Discord.', 'Slash commands, relatórios, logs e armazenamento no MongoDB.', 'JAVASCRIPT / DISCORD / MONGODB'),
]
for index, (slug, title, line1, line2, stack) in enumerate(projects, 1):
    body = text(32, 32, f'0{index} / PROJETO', 13, '#81927f')
    body += text(32, 76, title, 27, '#edf5ea') + text(828, 76, '↗', 26, GREEN)
    body += text(32, 113, line1) + text(32, 141, line2)
    body += text(32, 181, stack, 13, GREEN)
    card('proj-'+slug, title+' — '+line1+' '+line2, 208, body)
body = text(32, 35, '$ ls tecnologias/', 16, GREEN)
for y, label, values in [(82, 'LINGUAGENS', 'Java · Python · JavaScript · HTML · CSS'), (122, 'WEB', 'Django · React · Node.js'), (162, 'FERRAMENTAS', 'Git · MySQL · Linux')]:
    body += text(32, y, label, 13, '#81927f') + text(210, y, values, 17)
card('stack', 'Tecnologias: Java, Python, JavaScript, HTML, CSS, Django, React, Node.js, Git, MySQL e Linux', 196, body)
body = text(32, 43, 'bora trocar uma ideia?', 28, GREEN)
body += text(32, 82, 'Projetos, desenvolvimento ou segurança.', 17)
body += text(32, 119, 'contatoarielsousa@gmail.com', 18, '#edf5ea')
card('contato', 'Contato: contatoarielsousa@gmail.com', 150, body)
print(f'Gerados {len(list(OUT.glob("*.svg")))} SVGs em {OUT}')
