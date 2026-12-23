"""Monta os dois pacotes em dist/ a partir de pack/ e curseforge.json.

O .mrpack so aponta para o Modrinth. O zip do CurseForge aponta para o CurseForge
nos mods de licenca restrita e embute apenas os que permitem redistribuicao.
"""
import hashlib, html, json, os, sys, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor

idx = json.load(open('pack/modrinth.index.json', encoding='utf8'))
cfg = json.load(open('curseforge.json', encoding='utf8'))
versao, mods = idx['versionId'], cfg['mods']
if len(sys.argv) > 1 and sys.argv[1].lstrip('v') != versao:
    sys.exit(f'A tag {sys.argv[1]} nao bate com a versao do pacote ({versao}).')

nota = f'notas/{versao}.md'
if not os.path.exists(nota) or 'Baixe à parte' not in open(nota, encoding='utf8').read():
    sys.exit(f'{nota} precisa existir e trazer a lista de mods a parte ("Baixe à parte ...").')

faltam = {f['path'] for f in idx['files']} ^ set(mods)
if faltam:
    sys.exit(f'curseforge.json e o indice nao batem: {sorted(faltam)}')
soltos = [os.path.join(d, n) for d, _, fs in os.walk('pack/overrides') for n in fs if n.endswith('.jar')]
if soltos:
    sys.exit(f'Nao ponha .jar em overrides (licenca): {soltos}')


def baixar(f):
    req = urllib.request.Request(f['downloads'][0], headers={'User-Agent': 'modpack-build'})
    dados = urllib.request.urlopen(req, timeout=120).read()
    if hashlib.sha512(dados).hexdigest() != f['hashes']['sha512']:
        sys.exit(f"Arquivo diferente do esperado: {f['path']}")
    return f['path'], dados


def overrides(z):
    for d, _, fs in sorted(os.walk('pack/overrides')):
        for n in sorted(fs):
            p = os.path.join(d, n)
            z.write(p, os.path.relpath(p, 'pack').replace(os.sep, '/'))


os.makedirs('dist', exist_ok=True)
base = f'dist/computaria-cobblemon-{versao}'

with zipfile.ZipFile(base + '.mrpack', 'w', zipfile.ZIP_DEFLATED, strict_timestamps=False) as z:
    z.write('pack/modrinth.index.json', 'modrinth.index.json')
    overrides(z)

ref = [m for m in mods.values() if m['modo'] == 'curseforge'] + cfg['so_no_curseforge']
manifesto = {
    'minecraft': {'version': idx['dependencies']['minecraft'], 'recommendedRam': 8192,
                  'modLoaders': [{'id': 'neoforge-' + idx['dependencies']['neoforge'], 'primary': True}]},
    'manifestType': 'minecraftModpack', 'manifestVersion': 1, 'name': idx['name'], 'version': versao,
    'author': 'Computaria', 'overrides': 'overrides',
    'files': [{'projectID': m['projeto'], 'fileID': m['arquivo'], 'required': True} for m in ref]}
linhas = []
for p, m in mods.items():
    lic = html.escape(m['licenca'])
    if 'texto_licenca' in m:
        lic = f'<a href="{m["texto_licenca"]}">{lic}</a>'
    linhas.append(f'<li><a href="{m["pagina"]}">{html.escape(m["nome"])}</a> ({lic})</li>')
embutir = [f for f in idx['files'] if mods[f['path']]['modo'] == 'embutir']
with zipfile.ZipFile(base + '-curseforge.zip', 'w', zipfile.ZIP_DEFLATED, strict_timestamps=False) as z:
    z.writestr('manifest.json', json.dumps(manifesto, indent=2))
    z.writestr('modlist.html', '<ul>\n' + '\n'.join(linhas) + '\n</ul>\n')
    overrides(z)
    with ThreadPoolExecutor(6) as ex:
        for p, dados in ex.map(baixar, embutir):
            z.writestr('overrides/' + p, dados, zipfile.ZIP_STORED)

for a in (base + '.mrpack', base + '-curseforge.zip'):
    with zipfile.ZipFile(a) as z:
        assert z.testzip() is None and len(z.namelist()) == len(set(z.namelist()))
    print(a, round(os.path.getsize(a) / 1e6, 1), 'MB')
print(len(ref), 'mods por referencia,', len(embutir), 'embutidos, a parte:',
      [m['nome'] for m in mods.values() if m['modo'] == 'manual'])
