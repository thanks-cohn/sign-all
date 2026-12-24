"""Volume checks for distinct ephemeral credentials, run outside the extension."""
import json,subprocess
from proof import identity
for start in range(1,51,5):
    batch=[identity(i) for i in range(start,start+5)]
    subprocess.run(['node','credentials.mjs'],input=json.dumps(batch),text=True,check=True)
print('50 distinct generated identities x PFX and PEM, including incorrect passwords and malformed inputs')
