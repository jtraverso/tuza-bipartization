"""Replay all four checkpoints, then challenge both 300 verifiers on corrupt data."""
from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import exacto, segunda_lectura, verificar256, replay256, verificar200, replay200

root = Path(__file__).resolve().parent
for n, low, name, module, second in [
    (300, 2000, "trescientos.json", exacto, segunda_lectura),
    (256, 2000, "base256.json", verificar256, replay256),
    (240, 2125, "base240.json", verificar256, replay256),
    (200, 3000, "base200.json", verificar200, replay200),
]:
    with redirect_stdout(StringIO()):
        module.verify(root / name, n, low, 83334)
    second.replay(name, n, low)

def corrupt(data, case):
    first = data[0][2][0]
    if case == "gap":
        del data[1]
    elif case == "negative witness coefficient":
        first[1][6] = -1
    elif case == "negative path penalty":
        first[2][-1] = -1
    elif case == "invalid triangle price":
        first[2][0] = -10**20
    elif case == "early zero":
        first[0] = 0

with TemporaryDirectory(dir=root) as folder:
    bad = Path(folder) / "mutant.json"
    # Run the unmodified algorithms against the same temporary input.
    original = segunda_lectura.__file__
    segunda_lectura.__file__ = str(bad)
    for case in ("gap", "negative witness coefficient", "negative path penalty",
                 "invalid triangle price", "early zero"):
        data = json.loads((root / "trescientos.json").read_text())
        corrupt(data, case)
        bad.write_text(json.dumps(data))
        for test, args, error in [
            (exacto.verify, (bad, 300, 2000, 83334), ArithmeticError),
            (segunda_lectura.replay, (bad.name, 300, 2000), ValueError),
        ]:
            try:
                with redirect_stdout(StringIO()):
                    test(*args)
            except error:
                continue
            raise ArithmeticError(f"{test.__module__} accepted {case}")
        print("REJECTED by both:", case)
    segunda_lectura.__file__ = original
