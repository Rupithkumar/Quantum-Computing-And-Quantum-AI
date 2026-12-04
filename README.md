# Deutsch and Deutsch–Jozsa circuits

These Qiskit examples build circuits for distinguishing constant and balanced Boolean functions. Both run locally on a CPU. Circuit construction and statevector verification require no quantum hardware account.

## Reproduce the circuits

From the repository root, in a Python 3.12 virtual environment:

```sh
python -m pip install -r requirements.txt
python -m unittest -v
python "Deutsch Algorithm/Deutsch Algorithm.py"
python "Deutsh_Jozsa_Algorithm/Deutsh-Jozsa Algorithm.py" --case balanced --qubits 4 --output balanced.png
```

The first script writes `Deutsch_Algorithm.png` to the working directory. The second accepts constant, balanced and randomly selected oracle classes. For a display-free environment, set `MPLBACKEND=Agg`.

## Expected measurements

The single-input identity oracle returns 1 on the measured input qubit. The constant Deutsch–Jozsa oracle returns only zeros on the input register. The balanced oracle implemented here computes parity and returns only ones. The tests check those probabilities directly on the ideal statevector for one, two and four inputs.
