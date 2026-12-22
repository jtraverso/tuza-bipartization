"""Check the order-76 cut that balances a selected set of color classes."""
import gzip
import json
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
sys.path[:0]=[str(HERE.parent/'order77'),str(HERE.parent)]

from check_gallai_palette import at_palette
from colored_balance import at
from integer_movement import witness_factory
from piece_witness_prices import requirements
from subsystem_palette import classes

N,R,M,T,V,U=76,441,1426,1,52,189
K=52
with gzip.open(HERE/'colored-balance-example.json.gz','rt',encoding='utf-8') as stream:
    record=json.load(stream)
if classes(N,M+R-T,R)>K:
    raise ArithmeticError('color bound')
budget=witness_factory(N)(R,M)(U)+5*(U-V)+11*(V-T)
outer=[record[0],record[1],[flag for flag in record[2] if flag[0]!=11],record[3]]
def slack(row):
    rhs,c,*_=next(requirements([row],N,R,M,0,T))
    return rhs-c*budget
with_flags=slack(at(K)(record,N,12))
without_flags=slack(at_palette(K)(outer,N,12))
if (with_flags,without_flags)!=(537113968935522,-44427966646216180):
    raise ArithmeticError((with_flags,without_flags))
print('PASS',with_flags,without_flags)
