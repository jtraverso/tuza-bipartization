"""Exact verifier for a stratified three-root cut mixed with paired cuts."""
from functools import lru_cache
from pathlib import Path

from check_gallai_palette import at_palette
import three


def numerator(x,y,width):
    a,b=sorted((1000+x,1000+y))
    slots,tail=divmod(width*a,2000)
    shared=4000000*slots+tail*min(2000,width*b-2000*slots)
    return width*(width-1)*x*y-shared+width*a*b


@lru_cache(None)
def price_at(width):
    paired=at_palette(width).__globals__
    namespace=dict(three.__dict__,prod=paired['prod'],check=paired['check'],
                   slots=lambda x,y:numerator(x,y,width),width=width)
    body=Path(three.__file__).read_text(encoding='utf-8').split('def three(',1)[1]
    body=body.replace('k in (6,7)','k in (6,7,10)').replace('if k==6:','if k in (6,10):')
    body=body.replace('if k==6 else squares','if k in (6,10) else squares')
    body=body.replace('100*prod(x,y) if k==6 else 146*x*y',
        '100*(width*prod(x,y) if k==6 else slots(x,y)) if k in (6,10) else 146*x*y')
    body=body.replace('146',str(2*width*(width-1)))
    exec('def three('+body,namespace)
    verify=namespace['three']

    def checked(record,n,q):
        # Active-pair and balanced-count flags still use their original verifier.
        if any(a[0] in (8,9) for a in record[2]):
            raise ArithmeticError('incompatible cut kernels')
        return verify(record,n,q)
    return checked
