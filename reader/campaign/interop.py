"""Cross-tool comparison on immutable, synthetic, public samples."""
import subprocess
from pathlib import Path
from proof import check
samples=Path('../../docs/trust-center/samples')
subprocess.run(['sha256sum','-c','SHA256SUMS'],cwd=samples,check=True)
for name,count,ok in [('external',1,True),('signed-1',1,True),('signed-2',2,True),('modified',2,False)]:
    path=samples/(name+'.pdf')
    check(path,count,ok)
    subprocess.run(['node','interop.mjs',path,str(count),'intact' if ok else 'invalid'],check=True)
