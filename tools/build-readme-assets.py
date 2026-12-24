"""Gera os cartões do perfil. Execute: python3 tools/build-readme-assets.py."""
from pathlib import Path
from html import escape

OUT = Path(__file__).resolve().parents[1] / 'src' / 'ascii'
OUT.mkdir(parents=True, exist_ok=True)
GREEN = '#a6ef97'
def text(x, y, value, size=17, color='#dddedd'):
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
.tile{{animation:wave 6s ease-in-out infinite}}
@keyframes wave{{0%,18%,100%{{fill:#f2f3f2}}8%{{fill:#89de80;transform:translateY(-4px)}}}}
@media(prefers-reduced-motion:reduce){{.cursor,.rain,.reveal,.boot,.flow,.pulse,.tile{{animation:none}}.reveal{{width:796px}}}}
</style>
<rect x=".5" y=".5" width="{width-1}" height="{height-1}" rx="10" fill="#0b0c0c" stroke="#292d2b"/>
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
hero = '<defs><clipPath id="terminal"><rect x="1" y="53" width="878" height="606" rx="8"/></clipPath><clipPath id="typing"><rect class="reveal" x="42" y="512" width="796" height="24"/></clipPath><pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#fff" opacity=".025"/></pattern></defs>'
hero += text(28, 33, '~/ArielRSousa', 14, GREEN)
for x, color in [(794, '#50614f'), (814, '#6c9360'), (834, GREEN)]:
    hero += f'<circle cx="{x}" cy="27" r="4" fill="{color}"/>'
hero += '<path d="M1 52H879" stroke="#292d2b"/>'
hero += '<g clip-path="url(#terminal)" opacity=".14" aria-hidden="true">'
for col in range(30):
    x = 14 + col * 29
    hero += f'<g class="rain" style="animation-duration:{8+col%7}s;animation-delay:-{col*.71:.2f}s">'
    for row in range(12):
        value = '01<>/{}[]:;abcdef'[(col*7+row*3)%16]
        hero += text(x, -300+row*20, value, 12, GREEN)
    hero += '</g>'
hero += '</g>'
# Cada célula do alfabeto ASCII vira quatro pixels com uma onda de luz.
for i, char in enumerate("ARIEL SOUSA"):
    for y, row in enumerate(FONT[char]):
        for x, cell in enumerate(row):
            if cell == ' ':
                continue
            left = 51 + i*72 + x*12
            top = 100 + y*24
            hero += f'<g class="tile" fill="#f2f3f2" style="animation-delay:{left/500+y*.06:.2f}s">'
            for dy in (0,12):
                hero += f'<rect x="{left}" y="{top+dy}" width="11.4" height="11.4"/>'
            hero += '</g>'
hero += text(51, 275, '> desenvolvimento e segurança', 24, GREEN)
hero += text(51, 343, 'Desenvolvo aplicações web e automatizo tarefas do dia a dia.', 19)
hero += text(51, 381, '@ArielRSousa   /   in/ariel-sousa   /   @dev.ariels', 16, '#99a19b')
hero += '<path class="flow" d="M51 416H829" stroke="#557055" stroke-dasharray="3 9"/>'
hero += text(51, 455, '$ cat sobre.txt', 17, '#a2aaa3')
hero += '<g clip-path="url(#typing)">' + text(51, 530, 'Escrevo código e faço revisões de segurança.', 18) + '</g>'
hero += text(51, 495, 'Estudo design seguro e hacking ético.', 18)
hero += text(51, 577, '$', 18, GREEN) + '<rect class="cursor" x="74" y="561" width="10" height="20" fill="#a6ef97"/>'
hero += '<rect x="1" y="53" width="878" height="555" fill="url(#scan)"/>'
card('hero', 'Ariel Sousa — desenvolvimento e segurança', 610, hero)
for name in ['github', 'linkedin', 'email', 'instagram']:
    icon = 'envelope' if name == 'email' else name
    svg = (OUT.parent/'icons/social'/f'{icon}.svg').read_text()
    paths = svg.split('>', 1)[1].split('</svg>')[0]
    button = f'<g transform="translate(18 14) scale(1.25)" fill="#eeeeee">{paths}</g>'
    button += text(50, 30, name, 16) + text(156, 30, '↗', 16)
    card('btn-'+name, name+' ↗', 48, button, 190)

projects = [
    ('techfortaleza', 'Tech Fortaleza', 'Encontre eventos de tecnologia no Ceará.', 'Explore meetups, oficinas e comunidades locais.', 'eventos / comunidades', ['  |        |  ', '+-+--------+-+', '|  seg  qua  |', '|   12  [14] |', '+------------+', '  Fortaleza   ']),
    ('codace', 'CODA.CE', 'Site da comunidade de desenvolvedores do Ceará.', 'Reúne eventos, trilhas de estudo e projetos em grupo.', 'comunidade / front-end', ['    < / >    ', '       |      ', '  +----+----+ ', '  |    |    | ', ' (o)  (o)  (o)', '   coda.ce   ']),
    ('watranscribe', 'WATranscribe', 'Transcreve mensagens de voz do WhatsApp.', 'Dispensa login extra, token e chave de API.', 'javascript / whatsapp', ['       |       ', '    |  | |   | ', ' .|||||||||.|||. ', '    |  | |   | ', '       |       ', '  > transcrever_ ']),
    ('cleaner', 'ChatGPT Cleaner', 'Busca e filtra conversas do ChatGPT por projeto.', 'Permite arquivar e restaurar várias de uma vez.', 'fork / javascript / userscript', ['+----------------+', '| / buscar_      |', '| [x] conversa 1 |', '| [ ] conversa 2 |', '| [x] conversa 3 |', '+----------------+']),
    ('linkedin', 'Linkedin-Bot', 'Automatiza a busca de perfis no LinkedIn', 'e o envio de convites personalizados.', 'python / automação', ['  (o)     (o)  ', '     .   .     ', '      [in]     ', '     .   .     ', '  (o)     (o)  ', '   conexões    ']),
    ('keylogger', 'webhook-keylogger', 'Projeto de estudo sobre registro de teclas', 'e riscos à privacidade.', 'python / segurança', ['+-----------------+', '| [Q] [W] [E] [R] |', '| [A] [S] [D] [F] |', '|   [________]    |', '+-----------------+', '    privacidade   ']),
]

def header(path, action):
    return (text(24, 29, path, 15, '#a6aca7') +
            text(854-len(action)*9, 29, action, 15, GREEN) +
            '<path d="M1 46H879" stroke="#252927"/>')

def ascii_art(lines):
    result = '<g xml:space="preserve">'
    for i, line in enumerate(lines):
        result += f'<g class="pulse" style="animation-delay:-{i*.19}s">'
        result += text(151-len(line)*4.5, 88+i*17, line.replace(' ', chr(160)), 15, '#cce5ca') + '</g>'
    return result + '</g>'

for slug, title, line1, line2, stack, illustration in projects:
    action = 'visitar ↗' if slug in ('techfortaleza', 'codace') else 'repositório ↗'
    body = header('[02] ~/'+slug, action) + ascii_art(illustration)
    body += text(300, 94, title, 27, '#fafafa')
    body += text(300, 130, line1, 15) + text(300, 155, line2, 15)
    body += text(300, 194, stack.lower().replace(' / ', ' · '), 14, '#a3afa6')
    card('proj-'+slug, title+' — '+line1+' '+line2, 218, body)
icons = (
    'rust go csharp java python typescript javascript html5 css3 '
    'react nextjs tailwindcss django dotnetcore nodejs bun streamlit discordjs '
    'pandas mysql mongodb supabase prisma bash linux git githubactions'
).split()
labels = "Rust Go C# Java Python TypeScript JavaScript HTML5 CSS3 React Next.js Tailwind Django .NET Node.js Bun Streamlit discord.js pandas MySQL MongoDB Supabase Prisma Bash Linux Git Actions".split()
body = header('[03] $ ls ~/stack', f'{len(icons)} itens')
for i, (name, label) in enumerate(zip(icons, labels, strict=True)):
    icon = (OUT.parent/'icons'/f'{name}.svg').read_text()
    paths = icon.split('>', 1)[1].split('</svg>')[0]
    row, col = divmod(i, 9)
    x, y = 64 + col*94, 72 + row*98
    body += f'<g transform="translate({x-22} {y}) scale(.344)" fill="#eeeeee"><title>{label}</title>{paths}</g>'
    body += f'<text x="{x}" y="{y+67}" text-anchor="middle" fill="#b0bbb4" font-size="13">{label}</text>'
card('stack', 'Tecnologias: ' + ', '.join(labels), 363, body)
body = header('[05] ~/contato', '-- EOF --')
body += ascii_art(['.-----------------.','| >.           .< |','|    >.     .<    |','|   .   > <   .   |','| .             . |', "'-----------------'"])
body += text(300, 101, 'bora conversar?', 32, '#fafafa')
body += text(300, 141, 'Projetos, desenvolvimento ou segurança.', 17)
body += text(300, 182, '> contatoarielsousa@gmail.com', 18, GREEN)
card('contato', 'Contato: contatoarielsousa@gmail.com', 222, body)
