"""Generate the profile artwork with Python 3.10+."""
from html import escape
from pathlib import Path
from textwrap import wrap
from xml.etree.ElementTree import fromstring

from coast import Pixels, box, coast, group, lighthouse, workstation, stars

OUT = Path(__file__).resolve().parents[1] / 'src' / 'ascii'
OUT.mkdir(parents=True, exist_ok=True)
MINT, WHITE, MUTED, INK = '#76f5bc', '#f6f7e9', '#b1c4d1', '#0a1625'
TYPE = """
text {font-family:'DejaVu Sans Mono',Consolas,monospace}
.heading {font-family:Arial,'Liberation Sans',sans-serif;font-weight:700;letter-spacing:-1px}
"""
MOTION = """
.spark {animation:spark 4.8s ease-in-out infinite}
.tide {animation:tide 7s ease-in-out infinite}
.float {animation:float 5s ease-in-out infinite}
.meteor {animation:meteor 11s linear infinite;opacity:0}
.cursor {animation:blink 1.2s steps(1) infinite}
@keyframes spark {50%{opacity:.32}}
@keyframes tide {50%{transform:translateX(3px);opacity:.58}}
@keyframes float {50%{transform:translate(-1px,-1px)}}
@keyframes blink {55%{opacity:0}}
@keyframes meteor {0%,80%,91%,100%{opacity:0}82%{opacity:1}80%{transform:translate(38px,-20px)}91%{transform:translate(-16px,10px)}}
"""


def text(x, y, value, size=18, color=WHITE, *, heading=False, align='start'):
    kind = 'heading' if heading else 'mono'
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" '
            f'class="{kind}" text-anchor="{align}">{escape(value)}</text>')


def card(name, title, height, content, width=880, bg=INK, defs='', style='', edge='#23374a'):
    radius = min(16, height//5)
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title">
<title id="title">{escape(title)}</title>
<style>{TYPE}{MOTION if name.startswith(('hero','proj-tech','proj-codace','contato')) else ''}
{style}
@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<defs><clipPath id="frame"><rect width="{width}" height="{height}" rx="{radius}"/></clipPath>{defs}</defs>
<g clip-path="url(#frame)">
{box(0,0,width,height,bg)}
{content}
</g>
<rect x=".5" y=".5" width="{width-1}" height="{height-1}" rx="{radius}" fill="none" stroke="{edge}"/>
</svg>
"""
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def pixel_layer(content):
    return f'<g transform="scale(4)" shape-rendering="crispEdges">{content}</g>'


# Seven-row bitmap type. The second pass adds a two-tone bevel.
FONT = {
    'A': ['  ###  ',' ## ## ','##   ##','##   ##','#######','##   ##','##   ##'],
    'R': ['###### ','##   ##','##   ##','###### ','## ##  ','##  ## ','##   ##'],
    'I': ['######','  ##  ','  ##  ','  ##  ','  ##  ','  ##  ','######'],
    'E': ['######','##    ','##    ','##### ','##    ','##    ','######'],
    'L': ['##    ','##    ','##    ','##    ','##    ','##    ','######'],
    'S': [' ######','##     ','##     ',' ##### ','     ##','     ##','###### '],
    'O': [' ##### ','##   ##','##   ##','##   ##','##   ##','##   ##',' ##### '],
    'U': ['##   ##','##   ##','##   ##','##   ##','##   ##','##   ##',' ##### '],
}


def nameplate(word, y, color, bevel, shade):
    p = Pixels()
    for dy, ink in ((2, shade),(1,bevel),(0,color)):
        x = 0
        for char in word:
            for j, row in enumerate(FONT[char]):
                for i, cell in enumerate(row):
                    if cell == '#':
                        p.rect(x+i*2, j*2+dy, 2, 2, ink)
            x += len(row)*2+2
    return f'<g transform="translate(46 {y}) scale(5.1 5.7)">{p.svg()}</g>'


scene, defs = coast()
hero = pixel_layer(scene)
hero += text(47, 51, '@ArielRSousa', 19, MINT)
hero += nameplate('ARIEL', 84, WHITE, '#a6c4be', '#264256')
hero += nameplate('SOUSA', 194, MINT, '#30b99b', '#144853')
hero += group(box(461, 263, 34, 11, MINT), 'cursor')
roles = ('Desenvolvedor Full Stack', 'Analista de Segurança')
hero += text(46, 330, roles[0] + ' &', 26, WHITE)
hero += text(46, 368, roles[1], 26, MINT)
card('hero', 'Ariel Sousa — ' + ' & '.join(roles), 400, hero, defs=defs)


def arrow(x, y, color):
    return (f'<path transform="translate({x} {y})" d="M0 13L13 0M1 0H13V12" '
            f'stroke="{color}" stroke-width="2" fill="none"/>')


for name, label in [('github','GitHub'),('linkedin','LinkedIn'),('email','E-mail'),('instagram','Instagram')]:
    icon = 'envelope' if name == 'email' else name
    svg = (OUT.parent/'icons/social'/f'{icon}.svg').read_text()
    paths = svg.split('>', 1)[1].split('</svg>')[0]
    button = f'<g transform="translate(17 17) scale(1.65)" fill="{MINT}">{paths}</g>'
    button += text(56, 38, label, 20) + arrow(183,23,MUTED)
    card('btn-'+name, label, 60, button, 214)


def feature(slug, title, tag, lines, link, art, defs, accent, base, mobile):
    width, height = (560,360) if mobile else (880,248)
    defs += f'''<linearGradient id="veil"><stop stop-color="{base}"/>
    <stop offset=".50" stop-color="{base}"/><stop offset=".69" stop-color="{base}" stop-opacity="0"/></linearGradient>'''
    content = pixel_layer(art + box(0,0,220,62,'url(#veil)'))
    if mobile:
        content = '<g transform="translate(-320 -6)">'+content+'</g>'
        defs += f'''<linearGradient id="fade" x2="0" y2="1"><stop stop-color="{base}" stop-opacity="0"/>
        <stop offset=".88" stop-color="{base}"/></linearGradient>'''
        content += box(0,119,560,123,'url(#fade)') + box(0,242,560,12,base)
    x = 25 if mobile else 34
    y = 221 if mobile else 92
    content += text(x,40,tag,17,accent)
    content += text(x,y,title,43,WHITE,heading=True)
    for i,line in enumerate(lines):
        content += text(x,y+40+i*29,line,20 if mobile else 19)
    content += text(x,y+116,link,18,accent) + arrow(x+len(link)*11+12,y+102,accent)
    style = """
    .beam{animation:beam 7s ease-in-out infinite;transform-origin:185px 18px}
    @keyframes beam{50%{transform:rotate(12deg);opacity:.2}}
    .eyes{animation:eyes 5s steps(1) infinite;opacity:0}
    @keyframes eyes{0%,76%,81%,100%{opacity:0}77%{opacity:1}}
    @media(prefers-reduced-motion:reduce){.eyes{opacity:0}}"""
    card('proj-'+slug+('-sm' if mobile else ''), title+' — '+' '.join(lines),
         height, content, width, base, defs, style, edge='none')



for small in (False, True):
    feature('techfortaleza', 'Tech Fortaleza', '01 / EVENTOS',
            ['Plataforma para publicar e descobrir', 'eventos de tecnologia no Ceará.'],
            'techfortaleza.com.br', *lighthouse(), '#ffc784', '#241729', small)
    feature('codace', 'CODA.CE', '02 / COMUNIDADE',
            ['Portal da comunidade cearense com', 'eventos e projetos de código aberto.'],
            'coda-ce.com.br', workstation(), '', '#c6b3ff', '#1c1836', small)


def symbol(index, ink):
    if index == 0:
        return ''.join(group(box(i*3,10-h,2,h*2,ink),'meter',-i*.23)
                       for i,h in enumerate((2,5,8,4,10,6,3,1)))
    p = Pixels()
    if index == 1:
        for x,y in [(0,3),(4,7)]:
            p.rect(x,y,16,10,ink)
            p.rect(x+2,y+2,12,6,INK)
            p.rect(x+2,y+9,3,3,ink)
        p.rect(8,11,8,2,ink)
        p.rect(19,1,1,5,ink)
        p.rect(17,3,5,1,ink)
    if index == 2:
        for x,y in ((4,4),(17,6),(10,16)):
            p.line(10,10,x,y,ink)
            p.disc(x,y,4,ink)
            p.disc(x,y,2,INK)
        p.disc(10,10,2,ink)
    if index == 3:
        p.rect(1,4,21,14,ink)
        p.rect(2,5,19,12,INK)
        for i in range(5):
            p.rect(4+3*i,7,2,2,ink)
            p.rect(5+3*i,10,2,2,ink)
        p.rect(7,14,9,1,ink)
    return p.svg()


projects = [
    ('watranscribe', 'WATranscribe', '#74efb4',
     'Extensão que transcreve áudios no WhatsApp Web com Whisper. '
     'A API protege a chave no servidor e controla cotas com Redis.'),
    ('cleaner', 'ChatGPT Cleaner', '#92c6ff',
     'Script para filtrar conversas por projeto e arquivá-las ou restaurá-las em lote.'),
    ('linkedin', 'LinkedIn Bot', '#beabff',
     'Automação em Python que reutiliza sessões para buscar perfis e enviar convites personalizados.'),
    ('keylogger', 'webhook-keylogger', '#ffbb82',
     'Estudo sobre como o registro de teclas pode expor dados pessoais e credenciais.'),
]
for i, (slug, title, ink, desc) in enumerate(projects):
    for small in (False,True):
        lines = wrap(desc, width=46 if small else 63)
        w = 560 if small else 880
        h = (116 if small else 95) + 26*len(lines)
        x = 108 if small else 138
        content = f'<g transform="translate({22 if small else 34} {24 if small else h//2-30}) scale(3)">{symbol(i,ink)}</g>'
        content += text(x,60 if small else 54,title,30,heading=True)
        if i==1:
            content += text(x+251,57 if small else 51,'FORK',16,ink)
        content += arrow(w-53, 42, ink)
        for j, line in enumerate(lines):
            content += text(24 if small else x, (112 if small else 89)+26*j, line, 18)
        card('proj-'+slug+('-sm' if small else ''),title+' — '+desc,h,content,w,
             style='.meter{animation:level 1.8s ease-in-out infinite;transform-origin:0 10px}@keyframes level{50%{transform:scaleY(.38)}}')


# Both layouts and their accessible descriptions share the same categories.
stack = [
    ('Desenvolvimento', WHITE, [
        ('Linguagens', [
            ('rust', 'Rust'), ('go', 'Go'), ('csharp', 'C#'),
            ('java', 'Java'), ('python', 'Python'), ('javascript', 'JavaScript'),
        ]),
        ('Marcação e estilos', [
            ('html5', 'HTML5'), ('css3', 'CSS3'), ('tailwindcss', 'Tailwind CSS'),
        ]),
        ('Front-end', [
            ('typescript', 'TypeScript'), ('react', 'React'), ('nextjs', 'Next.js'),
        ]),
        ('Back-end', [
            ('nodejs', 'Node.js'), ('django', 'Django'), ('dotnetcore', '.NET'),
        ]),
    ]),
    ('Dados e automação', '#92c6ff', [
        ('Bancos de dados', [
            ('mysql', 'MySQL'), ('mongodb', 'MongoDB'), ('supabase', 'Supabase'),
        ]),
        ('Acesso e análise', [
            ('prisma', 'Prisma'), ('pandas', 'pandas'), ('streamlit', 'Streamlit'),
        ]),
        ('Scripts e bots', [
            ('bash', 'Bash'), ('bun', 'Bun'), ('discordjs', 'discord.js'),
        ]),
        ('Ambiente e CI', [
            ('linux', 'Linux'), ('git', 'Git'), ('githubactions', 'GitHub Actions'),
        ]),
    ]),
    ('Segurança e pentest', MINT, [
        ('Análise de tráfego', [
            ('burpsuite', 'Burp Suite'), ('zap', 'ZAP'), ('wireshark', 'Wireshark'),
        ]),
        ('Pentest', [
            ('nmap', 'Nmap'), ('metasploit', 'Metasploit'), ('kalilinux', 'Kali Linux'),
        ]),
    ]),
    ('DevSecOps', '#c6b3ff', [
        ('Análise de segurança', [
            ('sonarqubeserver', 'SonarQube'), ('snyk', 'Snyk'), ('trivy', 'Trivy'),
        ]),
        ('Entrega segura', [
            ('dependabot', 'Dependabot'), ('vault', 'Vault'), ('docker', 'Docker'),
        ]),
    ]),
    ('SOC e monitoramento', '#ffc784', [
        ('SIEM e painéis', [
            ('wazuh', 'Wazuh'), ('datadog', 'Datadog Cloud SIEM'), ('grafana', 'Grafana'),
        ]),
        ('Logs e eventos', [
            ('splunk', 'Splunk'), ('elasticstack', 'Elastic Stack'), ('graylog', 'Graylog'),
        ]),
        ('Detecção e análise', [
            ('snort', 'Snort'), ('falco', 'Falco'), ('virustotal', 'VirusTotal'),
        ]),
        ('Métricas e alertas', [
            ('prometheus', 'Prometheus'), ('netdata', 'Netdata'), ('pagerduty', 'PagerDuty'),
        ]),
    ]),
]


def stack_item(slug, label, x, center, mobile):
    directory = OUT.parent / 'icons'
    path = directory / f'{slug}.svg'
    if not path.exists():
        path = directory / 'security' / path.name
    icon = path.read_text()
    view_box = fromstring(icon).attrib["viewBox"]
    paths = icon.split('>', 1)[1].split('</svg>')[0]
    # Allow for the wide Splunk wordmark while keeping the other labels aligned.
    size = 50 if slug == 'splunk' else 28
    mark = (f'<svg x="{x}" y="{center-size//2}" width="{size}" height="{size}" '
            f'viewBox="{view_box}" fill="#e2eeee" color="#e2eeee">{paths}</svg>')
    return mark + text(x+size+9, center+6, label, 18 if mobile else 17, MUTED)


def stack_section(heading, color, categories, top, width, mobile):
    section = f'<path d="M24 {top}H{width-24}" stroke="#23374a"/>' if top else ''
    section += text(24, top+34, heading, 25, color, heading=True)
    if not top:
        section += text(width-24, 33, '$ ls ~/stack', 16, MINT, align='end')
    # The middle column needs extra room for Datadog Cloud SIEM.
    columns = (20, 175, 393) if mobile else (258, 454, 685)
    row_height = 42
    y = top+44
    for category, tools in categories:
        rows = (len(tools)+len(columns)-1)//len(columns)
        baseline = y + (23 if mobile else rows*row_height//2+6)
        section += text(24, baseline, category, 19 if mobile else 17, WHITE)
        if mobile:
            y += 31
        for i, (slug, label) in enumerate(tools):
            row, col = divmod(i, len(columns))
            center = y + row*row_height + row_height//2
            section += stack_item(slug, label, columns[col], center, mobile)
        y += rows*row_height
    return section, y+11


def stack_description():
    parts = []
    for heading, _, categories in stack:
        parts.append(heading)
        for category, tools in categories:
            parts.append(category + ': ' + ', '.join(label for _, label in tools))
    return '. '.join(parts) + '.'


for small in (False, True):
    width = 560 if small else 880
    height = 0
    body = ''
    for heading, color, categories in stack:
        section, height = stack_section(heading, color, categories, height, width, small)
        body += section
    card('stack-compact-sm' if small else 'stack-compact', stack_description(), height, body, width,
         style='text.mono[text-anchor="start"]{font-family:Arial,"Liberation Sans",sans-serif}')


# A paper plane flies back out over the water.
p = Pixels()
for i in range(28):
    p.rect(166+i, 19-i//3, 1, 1+i//4,'#ecfff5')
    p.rect(166+i, 20-i//3+i//4, 1, 1,'#89b3b9')
p.line(176,24,193,10,'#34b997',2)
for i in range(13):
    p.rect(181+i,21-i,1,6+i//3,MINT)
p.line(176,25,177,30,'#43ae98',2)
p.line(177,30,182,24,'#43ae98',2)
trail = '<path d="M112 36 Q122 17 144 28 T174 24" fill="none" stroke="#6fd3b1" stroke-dasharray="2 2" stroke-width=".6"/>'
plane = pixel_layer(stars(32,115,2,100,35,26) + trail + group(p.svg(),'float'))
body = plane + text(34,65,'Contato profissional',37,heading=True)
body += text(35,112,'contatoarielsousa@gmail.com',22,MINT)+arrow(417,97,MINT)
card('contato','Contato de Ariel Sousa',162,body)
