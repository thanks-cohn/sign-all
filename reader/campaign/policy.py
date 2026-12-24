"""Offline synthetic PKI. No network or serialized private files."""
from datetime import datetime,timezone,timedelta
from pathlib import Path
from io import BytesIO
import subprocess,tempfile,sys
from cryptography import x509
from cryptography.hazmat.primitives import hashes,serialization as ser
from cryptography.hazmat.primitives.asymmetric import rsa
from asn1crypto import keys,x509 as ax
from pyhanko.sign import signers
from pyhanko.sign.timestamps import DummyTimeStamper
from pyhanko.sign.validation import validate_pdf_signature
from pyhanko.pdf_utils.incremental_writer import IncrementalPdfFileWriter
from pyhanko.pdf_utils.reader import PdfFileReader
from pyhanko_certvalidator import ValidationContext
from pyhanko_certvalidator.registry import SimpleCertificateStore

clock=datetime(2026,12,24,12,tzinfo=timezone.utc)
day=timedelta(days=1)
def issue(label,serial,issuer=None,tsa=False):
    key=rsa.generate_private_key(public_exponent=65537,key_size=2048)
    name=x509.Name([x509.NameAttribute(x509.NameOID.COMMON_NAME,label)])
    ca=issuer is None
    builder=(x509.CertificateBuilder().subject_name(name).issuer_name(name if ca else issuer[1].subject)
             .public_key(key.public_key()).serial_number(serial)
             .not_valid_before(clock-day*(365 if ca else 1)).not_valid_after(clock+day*(365 if ca else 1))
             .add_extension(x509.BasicConstraints(ca,None),True)
             .add_extension(x509.KeyUsage(not ca,not ca,False,False,False,ca,ca,None,None),True))
    if tsa:builder=builder.add_extension(x509.ExtendedKeyUsage([x509.ExtendedKeyUsageOID.TIME_STAMPING]),True)
    cert=builder.sign(key if ca else issuer[0],hashes.SHA256())
    return key,cert,ax.Certificate.load(cert.public_bytes(ser.Encoding.DER)),keys.PrivateKeyInfo.load(key.private_bytes(ser.Encoding.DER,ser.PrivateFormat.PKCS8,ser.NoEncryption()))
def run(folder,i):
    root=issue('Test CA',11)
    leaf=issue('Test signer',12+i,root)
    tsa=issue('Test TSA',13+i,root,True)
    (folder/'ca').write_bytes(root[2].dump())
    (folder/'other').write_bytes(issue('Different root',14+i)[2].dump())
    for mode in ['good','revoked','stale']:
        builder=x509.CertificateRevocationListBuilder().issuer_name(root[1].subject).last_update(clock-day).next_update(clock-day/2 if mode=='stale' else clock+day)
        if mode=='revoked':
            entry=x509.RevokedCertificateBuilder().serial_number(12+i).revocation_date(clock-day/2).build()
            builder=builder.add_revoked_certificate(entry)
        (folder/mode).write_bytes(builder.sign(root[0],hashes.SHA256()).public_bytes(ser.Encoding.DER))
    stamp=DummyTimeStamper(tsa[2],tsa[3],fixed_dt=clock)
    signer=signers.SimpleSigner(leaf[2],leaf[3],SimpleCertificateStore())
    source=Path('/tmp/sign-all-tests/fields.pdf').read_bytes()
    raw=signers.sign_pdf(IncrementalPdfFileWriter(BytesIO(source)),signers.PdfSignatureMetadata(field_name=f'Test{i}'),signer=signer,timestamper=stamp).getvalue()
    (folder/'signed').write_bytes(raw)
    vc=ValidationContext(trust_roots=[root[2]],moment=clock,allow_fetching=False)
    status=validate_pdf_signature(PdfFileReader(BytesIO(raw)).embedded_signatures[0],signer_validation_context=vc,ts_validation_context=vc)
    assert status.intact and status.valid and status.trusted and status.timestamp_validity.trusted
    subprocess.run(['node','policy-test.mjs',folder],check=True)
if __name__=='__main__':
    with tempfile.TemporaryDirectory() as tmp:
        for i in range(int(sys.argv[1]) if len(sys.argv)>1 else 1):run(Path(tmp),i)
