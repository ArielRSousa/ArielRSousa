"""Render the public GitHub calendar. No authentication required."""
from datetime import date
from pathlib import Path
import re
from urllib.request import urlopen

with urlopen('https://github.com/users/ArielRSousa/contributions', timeout=30) as response:
    html = response.read().decode()
days = sorted((date.fromisoformat(day), int(level)) for day, level in
              re.findall(r'data-date="([0-9-]+)"[^>]*data-level="([0-4])"', html))
total = re.search(r'id="js-contribution-activity-description"[^>]*>\s*([\d,]+)', html)
if not total or len(days) < 365 or (days[-1][0]-days[0][0]).days != len(days)-1:
    raise ValueError('Calendário incompleto')
count = total[1].replace(',', '.')
svg = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="284" viewBox="0 0 880 284">
<title>{count} contribuições no GitHub</title>
<style>
text{{font-family:Consolas,monospace;fill:#b1c4d1;font-size:14px}}
.beam{{animation:sweep 9s linear infinite}}
@keyframes sweep{{to{{transform:translateX(925px)}}}}
@media(prefers-reduced-motion:reduce){{.beam{{display:none}}}}
</style>
<defs><linearGradient id="light"><stop stop-color="#76f5bc" stop-opacity="0"/><stop offset="1" stop-color="#76f5bc" stop-opacity=".2"/></linearGradient>
<clipPath id="grid"><rect x="65" y="86" width="790" height="148"/></clipPath></defs>
<rect x=".5" y=".5" width="879" height="283" rx="16" fill="#0a1625" stroke="#23374a"/>

<text x="26" y="40" style="font:bold 30px Arial,sans-serif;letter-spacing:-1px;fill:#f6f7e9">Atividade</text>
<text x="854" y="39" text-anchor="end" style="font-size:19px;fill:#76f5bc">{count} contribuições</text>''']
for i, label in enumerate('dom seg ter qua qui sex sáb'.split()):
    svg.append(f'<text x="24" y="{101+i*21}">{label}</text>')
months = 'jan fev mar abr mai jun jul ago set out nov dez'.split()
for day, level in days:
    col = ((day-days[0][0]).days + (days[0][0].weekday()+1)%7)//7
    x = 70 + col*14.5
    y = 101 + ((day.weekday()+1)%7)*21
    if day.day == 1 and col < 52:
        svg.append(f'<text x="{x}" y="73">{months[day.month-1]}</text>')
    color = ['#55657b','#6493bf','#54cdbc','#76f5bc','#ffe6a2'][level]
    svg.append(f'<text x="{x}" y="{y}" style="fill:{color};font-size:16px">{".:+#@"[level]}</text>')
svg.append(f'''<g clip-path="url(#grid)"><g class="beam">
<rect x="-65" y="86" width="126" height="148" fill="url(#light)"/>
<path d="M61 86V234" stroke="#76f5bc" opacity=".45"/></g></g>
<text x="24" y="264">atualizado em {days[-1][0]:%d/%m/%Y}</text>
<text x="854" y="264" text-anchor="end">menos . : + # @ mais</text></svg>''')
(Path(__file__).resolve().parents[1]/'src/ascii/contributions.svg').write_text('\n'.join(svg))
