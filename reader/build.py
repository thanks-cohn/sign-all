from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import shutil,hashlib,json,re,subprocess
base=Path('../build')
dest=base/'sign-all'
dist=Path('node_modules/pdfjs-dist')
version=json.loads(Path('package.json').read_text())['version']
manifest=json.loads(Path('app/manifest.json').read_text())
assert manifest['version']==version and manifest['manifest_version']==3
assets='SignPDF-LICENSE app.css document.js forms.js index.html launch.js manifest.json marks.js pages.js reader.js sign.js worker.js'.split()
files={name:Path('app')/name for name in assets}
assert set(Path('app').iterdir())==set(files.values())
assert not Path('app').is_symlink()

files['writer.mjs']=Path('node_modules/pdf-lib/dist/pdf-lib.esm.min.js')
for key in ['pdf-lib/LICENSE.md','pako/LICENSE','@pdf-lib/standard-fonts/LICENSE.md','@pdf-lib/upng/LICENSE','tslib/LICENSE.txt']:
    files['licenses/'+key.replace('/','-')]=Path('node_modules')/key
files['LICENSE']=Path('../LICENSE')
files['PDFJS-LICENSE']=dist/'LICENSE'
for name in ['pdf.min.mjs','pdf.worker.min.mjs']:
    files[name]=dist/'build'/name
for d in ['cmaps','standard_fonts']:
    for p in (dist/d).iterdir(): files[d+'/'+p.name]=p
for name in ['jbig2','openjpeg']:
    for f in [name+'_nowasm_fallback.js','LICENSE_'+name.upper(),'LICENSE_PDFJS_'+name.upper()]:
        files['decoders/'+f]=dist/'wasm'/f
base.mkdir(exist_ok=True)
archive=base/f'Certified-{version}.zip'
assert len(files)==len(set(name.casefold() for name in files))
for name in assets:
    for target in re.findall(r'''(?:from |import |src=|href=)["']([^"']+)["']''',files[name].read_text()):
        assert target.removeprefix('./') in files, target

with ZipFile(archive,'w') as z:
    for name,p in sorted(files.items()):
        assert not any(parent.is_symlink() for parent in p.parents) and p.is_file() and not p.is_symlink() and '..' not in name and not name.startswith('/')
        data=p.read_bytes()
        assert not name.endswith('.wasm') and b'\0asm' not in data and b'AGFzbQE' not in data
        z.writestr(ZipInfo(name),data,compress_type=ZIP_DEFLATED)
with ZipFile(archive) as z:
    assert len(z.namelist())==len(set(z.namelist())) and z.testzip() is None
    assert json.loads(z.read('manifest.json'))['background']['service_worker'] in files
    if dest.exists(): shutil.rmtree(dest)
    z.extractall(dest)
    print(sum(i.file_size for i in z.infolist()),archive.stat().st_size,hashlib.sha256(archive.read_bytes()).hexdigest())
