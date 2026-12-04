import numpy as np
from qiskit import QuantumCircuit

# Creating a quantum circuit based on the conditions
def dj_oracle(case, n):
    if case not in {"constant", "balanced"} or n < 1:
        raise ValueError("Supply a constant or balanced oracle with at least one input qubit")
    oracle_qc = QuantumCircuit(n + 1)
    if case == 'balanced':
        for qubit in range(n):
            oracle_qc.cx(qubit, n)
    if case == 'constant':
        output = np.random.randint(2)
        if output == 1:
            oracle_qc.x(n)
    oracle_gate = oracle_qc.to_gate()
    oracle_gate.name = 'Oracle'
    return oracle_gate

def dj_algorithm(n, case='random'):
    dj_circuit = QuantumCircuit(n + 1, n)
    # Setting up the input register
    for qubit in range(n):
        dj_circuit.h(qubit)
    dj_circuit.x(n)
    dj_circuit.h(n)
    if case == 'random':
        random = np.random.randint(2)
        if random == 0:
            case = 'constant'
        else:
            case = 'balanced'
    oracle = dj_oracle(case, n)
    dj_circuit.append(oracle, range(n + 1))
    for i in range(n):
        dj_circuit.h(i)
    dj_circuit.measure(range(n), range(n))
    return dj_circuit

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Draw a Deutsch–Jozsa circuit")
    parser.add_argument("--case", choices=("constant", "balanced", "random"), default="random")
    parser.add_argument("--qubits", type=int, default=4)
    parser.add_argument("--output", default="Deutsch-Jozsa_Algorithm.png")
    args = parser.parse_args()
    if args.qubits < 1:
        parser.error("--qubits must be positive")
    dj_algorithm(args.qubits, args.case).draw("mpl", filename=args.output)
