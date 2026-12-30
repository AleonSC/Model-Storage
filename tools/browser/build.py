"""Build the "Model Storage browser" page: every Unity and GLB model, with pictures, into export/browser/.

    cd tools && npm i                      (once)
    git lfs pull --include "Assets/Models/**/*.fbx,Assets/Models/**/*.png,Assets/Models/**/*.jpg" --exclude ""
    python3 tools/browser/build.py         (about 10 to 15 min; run again to carry on where it stopped)
    python3 tools/browser/build.py --list  (only models.json, for models already rendered)

Unity materials are read from the .mat files, because the FBX files do not hold them.
Pictures are kept in export/browser/img, 36 to a sheet, and only sheets whose models changed are rendered again.
Nothing here needs Unity or Blender.
"""
import collections, datetime, hashlib, json, os, re, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
UNITY = ROOT + '/Assets/Models'
OUT = ROOT + '/export/browser'
WORK = ROOT + '/export/browser-work'      # sheet details, not part of the page
PER = 36

# Unity category -> category on the page. One that is missing here is shown under its own name.
UNITY_CATS = {
    'Weapons & armour': 'Weapons|Weapons & defences|Armour|Combat|First person', 'Food & drink': 'Food',
    'Items & loot': 'Items|Fantasy', 'Shapes, letters & icons': 'Shapes|Symbols',
    'Home & furniture': 'Furniture|Kitchen & bath|Lighting|Home & garden|Electronics',
    'Buildings': 'Buildings|Structures|Castle|Landmarks|Places', 'Animals': 'Animals|Insects|Sea life|Dinosaurs',
    'Blocks & platformer': 'Blocks|Platformer|Minigames', 'Vehicles': 'Vehicles|Travel', 'Space & sci-fi': 'Space',
    'Tools & machines': 'Tools|Craft|Machines', 'Science & medical': 'Science',
    'Toys & board games': 'Board games|Toys|Baby', 'Theme park & playground': 'Playground',
    'Clothes & hair': 'Outfits|Clothes', 'School, work & shops': 'School & office|Shop',
    'Streets & city': 'Public places|Street|Construction', 'Farm': 'Farming', 'Props': 'Props|Everyday|Crime & traps',
    'Effects & weather': 'Weather|Effects'}
UNITY_CATS = {u: page for page, us in UNITY_CATS.items() for u in us.split('|')}
# GLB pack -> category on the page
PACK_CATS = {
    'ancient': 'Ancient world', 'animals': 'Animals', 'ocean': 'Animals', 'arcade': 'Blocks & platformer',
    'building': 'Building kits', 'characters': 'Characters', 'city': 'Streets & city', 'creatures': 'Monsters',
    'dungeon': 'Dungeon & horror', 'horror': 'Dungeon & horror', 'effects': 'Effects & weather',
    'fantasy_weapons': 'Weapons & armour', 'modern_weapons': 'Weapons & armour', 'farm': 'Farm', 'food': 'Food & drink',
    'holiday': 'Holidays & parties', 'interior': 'Home & furniture', 'jobs': 'Tools & machines', 'music': 'Music',
    'nature': 'Nature', 'pirate': 'Pirate', 'racing': 'Racing tracks', 'rpg_items': 'Items & loot',
    'scifi': 'Space & sci-fi', 'sports': 'Sports', 'strategy': 'Towers & map tiles', 'tabletop': 'Toys & board games',
    'themepark': 'Theme park & playground', 'ui': 'Shapes, letters & icons', 'vehicles': 'Vehicles',
    'village': 'Medieval village', 'wasteland': 'Post-apocalyptic', 'wearables': 'Clothes & hair',
    'western': 'Western', 'workplaces': 'School, work & shops'}


def text(path):
    with open(path, encoding='utf-8', errors='replace') as f:
        return f.read()


def git(*args):
    return subprocess.run(['git', '-C', ROOT, *args], capture_output=True, text=True, check=True).stdout


LFS = os.path.join(ROOT, git('rev-parse', '--git-common-dir').strip(), 'lfs/objects')
missing = []


def real(path):
    """Path of a file's true content (from the repo root) and its hash. An LFS pointer is followed to the LFS store."""
    with open(path, 'rb') as f:
        head = f.read(300)
    m = re.match(rb'version https://git-lfs.*?oid sha256:(\w+)', head, re.S)
    if m:
        oid = m[1].decode()
        path = f'{LFS}/{oid[:2]}/{oid[2:4]}/{oid}'
        if not os.path.exists(path):
            missing.append(path)
    else:
        with open(path, 'rb') as f:
            oid = hashlib.sha256(f.read()).hexdigest()
    return os.path.relpath(path, ROOT), oid


# ---- Unity materials

def colour(t, key):
    m = re.search(r'- ' + key + r': \{r: ([^,]+), g: ([^,]+), b: ([^,]+), a: ([^}]+)\}', t)
    return [float(x) for x in m.groups()] if m else [1, 1, 1, 1]


def number(t, key, default=0):
    m = re.search(r'- ' + key + r': (\S+)', t)
    return float(m[1]) if m else default


def texture(t, key, guids):
    m = re.search(r'- ' + key + r':\s+m_Texture: \{[^}]*guid: (\w+)[^}]*\}\s+m_Scale: \{x: ([^,]+), y: ([^}]+)\}'
                  r'\s+m_Offset: \{x: ([^,]+), y: ([^}]+)\}', t)
    return [real(guids[m[1]])[0]] + [float(x) for x in m.groups()[1:]] if m and m[1] in guids else None


def material(path, guids):
    t = text(path)
    shader = re.search(r'm_Shader:.*guid: (\w+)', t)[1]
    return dict(
        c=colour(t, '_BaseColor'), e=colour(t, '_EmissionColor')[:3] if '_EMISSION' in t else [0, 0, 0],
        map=texture(t, '_BaseMap', guids), emap=texture(t, '_EmissionMap', guids),
        r=1 - number(t, '_Smoothness', .5), m=number(t, '_Metallic'), tr=number(t, '_Surface') > 0,
        add=number(t, '_Blend') == 2, clip=number(t, '_Cutoff') if number(t, '_AlphaClip') else 0,
        two=number(t, '_Cull', 2) == 0,
        vc=shader != '933532a4fcc9baf4fa0491de14d08ed7',       # every shader but URP Lit shows vertex colours
        unlit=shader == '0406db5a14f94604a8c57ccfbc9f3b46')    # URP Particles Unlit


# ---- the two libraries

def unity():
    guids = {}
    for d, _, files in os.walk(UNITY):
        for f in files:
            if f.endswith(('.mat.meta', '.png.meta', '.jpg.meta')):
                guids[re.search(r'guid: (\w+)', text(f'{d}/{f}'))[1]] = f'{d}/{f[:-5]}'
    blends = {'/'.join(p.split('/')[2:4]) for p in git('ls-files', '-z', 'Assets/Models').split('\0') if p.endswith('.blend')}
    mats, out = {}, []
    for game in sorted(os.listdir(UNITY)):
        for name in sorted(os.listdir(f'{UNITY}/{game}')) if os.path.isdir(f'{UNITY}/{game}') else []:
            d = f'{UNITY}/{game}/{name}'
            files = os.listdir(d) if os.path.isdir(d) else []
            fbx = [f for f in files if f.lower().endswith('.fbx')]
            card = [f for f in files if f.endswith('.asset')]
            if not fbx or not card:
                continue
            t, used = text(f'{d}/{card[0]}'), {}
            field = lambda k: re.search(rf'^  {k}: (.*)$', t, re.M)[1].strip().strip('"\'')
            tags = [x.strip().strip('"\'') for x in re.findall(r'^  - (.*)$', re.search(r'^  tags:(.*?)^  \w', t, re.M | re.S)[1], re.M)]
            cat = field('category')
            for mat, g in re.findall(r'type: UnityEngine:Material\s+assembly: \S+\s+name: (.*)\s+second: \{[^}]*guid: (\w+)', text(f'{d}/{fbx[0]}.meta')):
                mat = mat.strip()
                mat = json.loads(mat) if mat[:1] == '"' else mat[1:-1].replace("''", "'") if mat[:1] == "'" else mat
                if g in guids:
                    mats[g] = mats.get(g) or material(guids[g], guids)
                    used[mat] = mats[g]
            path, oid = real(f'{d}/{fbx[0]}')
            out.append(dict(n=field('displayName'), c=UNITY_CATS.get(cat, cat), k='u', g=game, p=f'{game}/{name}',
                            t=tags + ([cat.lower()] if cat.lower() not in tags else []), b=f'{game}/{name}' in blends,
                            oid=oid, job=dict(fbx=path, mats=used)))
    return out


def glb():
    out = []
    for name, m in json.loads(text(ROOT + '/catalog.json'))['models'].items():
        pack, tags, nice = m['pack'], set(m['tags']), name.replace('_', ' ')
        cat = PACK_CATS.get(pack) or pack.replace('_', ' ').capitalize()
        if pack == 'jobs' and tags & {'medical', 'lab', 'science', 'laboratory'}: cat = 'Science & medical'
        if pack == 'city' and 'building' in tags: cat = 'Buildings'
        path, oid = real(f'{ROOT}/packs/{pack}/{name}.glb')
        out.append(dict(n=nice[0].upper() + nice[1:], c=cat, k='g', g=pack, p=f'{pack}/{name}', t=m['tags'],
                        s=m['size'], tri=m['tris'], a=m.get('anims') or [], oid=oid, job=dict(glb=path)))
    return out


def main():
    natural = lambda s: [(0, int(x), '') if x.isdigit() else (1, 0, x) for x in re.split(r'(\d+)', s.lower()) if x]
    models = sorted(unity() + glb(), key=lambda x: (x['c'], natural(x['n']), x['k'], x['g']))
    if missing:
        sys.exit(f'{len(missing)} FBX or texture files are not downloaded. Run the git lfs pull line at the top of {__file__}')
    os.makedirs(OUT + '/img', exist_ok=True)
    os.makedirs(WORK, exist_ok=True)

    # A sheet is up to date when its .json holds the same key: its models, their materials and the renderer
    look, jobs, sheets = text(HERE + '/render.html'), [], range(0, len(models), PER)
    for i in sheets:
        items = models[i:i + PER]
        key = hashlib.sha256(json.dumps([look, [[x['oid'], x['job'].get('mats')] for x in items]]).encode()).hexdigest()
        done = f'{WORK}/{i // PER}.json'
        if not (os.path.exists(done) and os.path.exists(f'{OUT}/img/{i // PER}.webp') and json.loads(text(done))['key'] == key):
            jobs.append([i // PER, key, [x['job'] for x in items]])
    print(f'{len(models)} models, {len(jobs)} of {len(sheets)} sheets to render', flush=True)
    if '--list' not in sys.argv:
        with open(WORK + '/jobs.json', 'w') as f:
            json.dump(jobs, f)
        subprocess.run(['node', HERE + '/render.mjs', ROOT, OUT + '/img', WORK], check=True)
        for f in os.listdir(OUT + '/img'):                       # sheets left over from a longer list
            if f.split('.')[0].isdigit() and int(f.split('.')[0]) >= len(sheets): os.remove(f'{OUT}/img/{f}')

    short, rows, bad = lambda v: float(f'{v:.3g}'), [], []
    for i, x in enumerate(models):
        f = f'{WORK}/{i // PER}.json'
        r = json.loads(text(f))['models'][i % PER] if os.path.exists(f) else {'err': 'not rendered'}
        if r.get('err') or r.get('bad'): bad.append((x['p'], r.get('err') or f"no Unity material for {r['bad']}"))
        if x['k'] == 'u':
            size = [v * (r.get('unit') or 100) / 100 for v in r.get('size', [0, 0, 0])]
            tris, anims = round(r.get('tris', 0)), [n.split('|')[-1] for n, sec in r.get('anims', []) if sec > .05]
        else:
            size, tris, anims = x['s'], x['tri'], x['a']
        rows.append([x['n'], x['c'], x['k'], x['g'], x['p'], x['t'], [short(v) for v in size], tris, anims, int(x.get('b', 0))])
    with open(OUT + '/models.json', 'w', encoding='utf-8') as f:
        f.write('[\n' + ',\n'.join(json.dumps(r, ensure_ascii=False, separators=(',', ':')) for r in rows) + '\n]\n')
    day = datetime.date.fromisoformat(git('log', '-1', '--format=%cs', '--', 'Assets/Models', 'packs').strip())
    with open(OUT + '/index.html', 'w', encoding='utf-8') as f:
        f.write(text(HERE + '/index.html').replace('{{DATE}}', f'{day.day} {day:%B %Y}'))
    for p, why in bad[:30]: print('PROBLEM', p, why)
    print(f'{len(rows)} models in {OUT}, {len(bad)} problems')


main()
