"""Check immutable trial package independently from the build implementation."""
from pathlib import Path,PurePosixPath
import hashlib,sys,json,zipfile,stat
expected='71ef4ecbbfbf1d940e21233578b3d1ffbdcdbd3af7b91aa46cce24d275611836'
path=Path('../build/Certified-0.14.0.zip')
assert hashlib.sha256(path.read_bytes()).hexdigest()==expected
with zipfile.ZipFile(path) as z:
    assert z.testzip() is None and len({n.casefold() for n in z.namelist()})==len(z.namelist())
    manifest=json.loads(z.read('manifest.json'))
    assert manifest['manifest_version']==3 and manifest['version']=='0.14.0'
    assert not any(manifest.get(k) for k in ['permissions','host_permissions','content_scripts','optional_permissions','web_accessible_resources'])
    csp=manifest['content_security_policy']['extension_pages']
    assert "connect-src 'self'" in csp and "script-src 'self'" in csp and 'unsafe-eval' not in csp
    for entry in z.infolist():
        name=PurePosixPath(entry.filename)
        assert not name.is_absolute() and '..' not in name.parts and not stat.S_ISLNK(entry.external_attr>>16)
        assert not set(name.parts)&{'node_modules','.git','__pycache__'}
        assert name.suffix.lower() not in ('.wasm','.pem','.p12','.key','.der','.crt','.pdf','.map','.pfx')
        payload=z.read(entry)
        assert b'-----BEGIN PRIVATE KEY-----' not in payload
        assert b'\x00asm' not in payload and b'AGFzbQE' not in payload
        assert (Path('../build/sign-all')/entry.filename).read_bytes()==payload
    print('AUDIT',manifest['version'],len(z.namelist()),sum(e.file_size for e in z.infolist()),path.stat().st_size,expected)
