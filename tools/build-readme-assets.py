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
<style>
text{{font-family:'DejaVu Sans Mono',Consolas,monospace}}
.cursor{{animation:blink 1.1s steps(1) infinite}}
.rain{{animation:rain 12s linear infinite}}
.reveal{{animation:reveal 12s steps(56,end) infinite}}
.boot{{animation:boot 12s steps(1,end) infinite}}
.flow{{animation:flow 2s linear infinite}}
.pulse{{animation:pulse 3s ease-in-out infinite}}
@keyframes blink{{50%{{opacity:0}}}}
@keyframes rain{{to{{transform:translateY(740px)}}}}
@keyframes reveal{{0%,8%{{width:0}}38%,92%{{width:796px}}100%{{width:0}}}}
@keyframes boot{{0%,8%{{opacity:0}}10%,94%{{opacity:1}}100%{{opacity:0}}}}
@keyframes flow{{to{{stroke-dashoffset:-24}}}}
@keyframes pulse{{50%{{opacity:.35}}}}
@media(prefers-reduced-motion:reduce){{.cursor,.rain,.reveal,.boot,.flow,.pulse{{animation:none}}.reveal{{width:796px}}}}
</style>
<rect x=".5" y=".5" width="{width-1}" height="{height-1}" rx="10" fill="#0b100d" stroke="#27352b"/>
{content}
</svg>'''
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')

# Nome em ASCII real, com caracteres monoespaçados preservados no SVG.
FONT = {
 'A': [' ### ', '#   #', '#####', '#   #', '#   #'],
 'R': ['#### ', '#   #', '#### ', '#  # ', '#   #'],
 'I': ['#####', '  #  ', '  #  ', '  #  ', '#####'],
 'E': ['#####', '#    ', '#### ', '#    ', '#####'],
 'L': ['#    ', '#    ', '#    ', '#    ', '#####'],
 'S': [' ####', '#    ', ' ### ', '    #', '#### '],
 'O': [' ### ', '#   #', '#   #', '#   #', ' ### '],
 'U': ['#   #', '#   #', '#   #', '#   #', ' ### '],
 ' ': ['   '] * 5,
}
hero = '<defs><clipPath id="terminal"><rect x="1" y="53" width="878" height="606" rx="8"/></clipPath><clipPath id="typing"><rect class="reveal" x="42" y="477" width="796" height="24"/></clipPath><pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#fff" opacity=".025"/></pattern></defs>'
hero += text(28, 33, '~/ArielRSousa', 14, GREEN)
for x, color in [(794, '#50614f'), (814, '#6c9360'), (834, GREEN)]:
    hero += f'<circle cx="{x}" cy="27" r="4" fill="{color}"/>'
hero += '<path d="M1 52H879" stroke="#27352b"/>'
hero += '<g clip-path="url(#terminal)" opacity=".14" aria-hidden="true">'
for col in range(30):
    x = 14 + col * 29
    hero += f'<g class="rain" style="animation-duration:{8+col%7}s;animation-delay:-{col*.71:.2f}s">'
    for row in range(12):
        value = '01<>/{}[]:;abcdef'[(col*7+row*3)%16]
        hero += text(x, -300+row*20, value, 12, GREEN)
    hero += '</g>'
hero += '</g>'
hero += text(42, 99, '$ figlet "ariel sousa"', 16, '#81927f')
hero += '<g xml:space="preserve" fill="#79e359" font-size="17" font-weight="700">'
for row in range(5):
    line = '  '.join(FONT[c][row] for c in 'ARIEL SOUSA')
    hero += f'<text x="42" y="{151+row*23}">{escape(line)}</text>'
hero += '</g>'
hero += text(42, 298, 'DESENVOLVIMENTO / SEGURANÇA / AUTOMAÇÃO', 16)
hero += text(42, 347, 'Escrevo código. Exploro sistemas.', 23, '#edf5ea')
hero += text(42, 381, 'Aprendo construindo.', 23, '#edf5ea')
hero += '<path class="flow" d="M42 416H838" stroke="#466c42" stroke-dasharray="3 9"/>'
hero += text(42, 455, '$ cat sobre.txt', 16, '#81927f')
hero += '<g clip-path="url(#typing)">' + text(42, 495, 'Desenvolvimento de software e revisão de segurança.', 17) + '</g>'
hero += '<g class="boot">' + text(42, 527, 'Interesse em design seguro e hacking ético.', 17) + text(42, 559, 'Sempre aprendendo algo novo e aberto a trocar ideias.', 17) + '</g>'
hero += text(42, 611, '$', 17, GREEN) + '<rect class="cursor" x="64" y="595" width="10" height="20" fill="#79e359"/>'
hero += '<circle class="pulse" cx="838" cy="605" r="4" fill="#79e359"/>'
hero += '<rect x="1" y="53" width="878" height="606" fill="url(#scan)" pointer-events="none"/>'
card('hero', 'Ariel Sousa em ASCII — desenvolvimento, segurança e automação', 660, hero)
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
