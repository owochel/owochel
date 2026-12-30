"""Refresh only the directory. Run from the repository root with Python 3."""
import json
import re
import subprocess
from pathlib import Path
from html import escape

groups = {
    'electronics & physical computing': ['physical-computing','arduino','hardware','open-source-hardware','pcb-design','olfaction','scent','esp32'],
    'teaching & class stuff': ['teaching','education','coursework','course'],
    'creative coding & games': ['creative-coding','game','games','tic-80','processing'],
    'web stuff': ['web','web-design','website','design'],
    'robotics stuff': ['robotics','robot','omniwheel','motor-control','ros2','mechatronics'],
    'other stuff': []
}
# Repository, display name, description, optional live site
entries = [
[
('MistMaker','MistMaker','Arduino library for mist control, current sensing and battery monitoring'),
('MachineScent','Machine Scent','Designs that translate computer activity into scent'),
('ScentMapping','Scent Mapping','Collects the words people use to describe smells'),
('HeadsUpDispaly','Heads Up Display','A display that sits above my head and lights up when I have an idea')],
[
('opencall','Open Call','Course site for NYU Tisch Interactive Media Arts','opencall'),
('DanceOnE-Textbook','danceON','A digital textbook built with Quarto','DanceOnE-Textbook'),
('light','Light and Interactivity','Class journal for Tom Igoe’s course','light'),
('ReadingNWritingElectronicTexts','Reading and Writing Electronic Text','Notebooks from Allison Parrish’s course'),
('lightandinteractivity','GitHub Pages','Site setup exercise')],
[
('10PRINT','10 PRINT','A TIC-80 variation on the classic maze generator with interactive color'),
('Turing-Machine-Simulator','Turing Machine Simulator','A Turing machine built in TIC-80'),
('l-enfer-c-est-les-autres','L’enfer, c’est les autres','Steer a blue ball through a spinning box in Processing'),
('JOURNEY-TO-THE-WEST','Journey to the West','A reworking of The Oregon Trail in VBA'),
('pitfall','Pitfall!','A TIC-80 remake of the Atari game'),
('quarantine','Quarantine','A game written in Lua'),
('helloworld','Hello World','A room for the Hello World character')],
[
('clean','Clean','A website about what’s in my bag'),
('invitation','Senior Thesis Show','An invitation to my senior thesis exhibition'),
('weddingInivitation','Wedding Invitation','A web invitation styled with CSS'),
('vendingGiftCard','Vending Gift Card','Five professional identities for sale in vending shuang'),
('RE-FEST','RE-FEST','Festival assets')]]
catalog = {row[0]: (group, *row[1:]) for group, rows in zip(groups, entries) for row in rows}

def directory(repos):
    sections = {k: [] for k in groups}
    for r in repos:
        n = r['name']
        if (r['owner']['login'] != 'owochel' or r['visibility'] != 'public'
                or r['fork'] or n.lower() in ('owochel', 'stanchion') or n == 'vending' and not r['size']):
            continue
        if not re.fullmatch(r'[A-Za-z0-9_.-]+', n):
            raise ValueError(n)
        if n in catalog:
            group, title, desc, *site = catalog[n]
        else:
            group = next((g for g in dict.fromkeys(['robotics stuff', *groups]) if set(groups[g]).intersection(r['topics'])), 'other stuff')
            title, site = n, []
            desc = ' '.join((r['description'] or r['language'] or '').split())
            desc = re.sub(r'([\\*_`~\[\]|])', r'\\\1', escape(desc[:135])) + ('…' if len(desc)>135 else '')
        line = f'- [{title}](https://github.com/owochel/{n})'
        if desc:
            line += ' — ' + desc
        if site:
            line += f' · [site ↗](https://owochel.github.io/{site[0]}/)'
        sections[group].append(line)
    if not any(sections.values()):
        raise ValueError('Empty response')
    blocks = []
    for k, rows in sections.items():
        if not rows:
            continue
        if k == 'electronics & physical computing':
            rows.insert(1, '- [Programmable Mist Maker](https://github.com/Dav1dyang/Programmable-Mist-Maker) — The circuit behind the library, built with David Yang around a XIAO ESP32-C6 and an ultrasonic piezo disc')
            rows.insert(2, '- [Vape Synth](https://shuangcai.cargo.site/elf-synth-1) — Analog and digital synthesizers made from discarded vapes with David Rios and Kari Love')
        if k in ('electronics & physical computing', 'robotics stuff'):
            blocks.append('### ' + k + '\n\n' + '\n'.join(rows))
        else:
            blocks.append(f'<details>\n<summary><b>{k}</b>　({len(rows)})</summary>\n\n' + '\n'.join(rows) + '\n\n</details>')
    return '\n\n'.join(blocks)

if __name__ == '__main__':
    pages = json.loads(subprocess.check_output(['gh','api','--paginate','--slurp','users/owochel/repos?per_page=100&type=owner']))
    rank = {name:i for i,name in enumerate(catalog)}
    rows = sorted((r for page in pages for r in page), key=lambda r:(rank.get(r['name'],999),r['name'].lower()))
    path = Path('README.md')
    start, end = '<!-- directory:start -->', '<!-- directory:end -->'
    before, rest = path.read_text().split(start)
    _, after = rest.split(end)
    link = '[owochel/stanchion](https://github.com/owochel/stanchion)'
    if link in before:
        public = any(r['name'].lower() == 'stanchion' and r['visibility'] == 'public' for r in rows)
        before = before.replace(link + ' · access required', link)
        if not public:
            before = before.replace(link, link + ' · access required')
    path.write_text(before + start + '\n\n' + directory(rows) + '\n\n' + end + after)
