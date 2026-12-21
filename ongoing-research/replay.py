"""Run the exact checks in a temporary copy, including regeneration of the order lists."""
from pathlib import Path
import subprocess, sys, tempfile, shutil
root=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as tmp:
    work=Path(tmp)
    for suffix in ('*.py','*.json'):
        for path in root.glob(suffix):
            shutil.copyfile(path,work/path.name)
    for mod in ['auditoria', 'verificar_aperturas', 'auditar180', 'verificar160', 'poda128', 'verificar128', 'poda112', 'verificar112', 'rechazos112', 'auditoria112', 'poda80', 'verificar110', 'verificar104', 'auditoria104', 'verificar100', 'paridad', 'discreto', 'polar96', 'ajustes', 'exceso', 'colores', 'auditar_colores', 'rigidez96', 'auditar_rigidez96', 'cierre96', 'ventana20', 'auditar_ventana20']:
        jobs=[[mod+'.py']]
        if mod=='discreto':jobs=[['discreto.py',str(n),'audit'] for n in (99,98,97,96)]
        if mod=='polar96':jobs=[['polar96.py','99','98','97','96']]
        for job in jobs:
            print('>>>',' '.join(job),flush=True)
            subprocess.run([sys.executable,'-B','-O',*job],cwd=work,check=True)
            if mod=='discreto':
                file='open'+job[1]+'.json'
                if (root/file).read_bytes()!=(work/file).read_bytes():raise ValueError(file)
print('PASS: all arithmetic checks')
