"""Deutsch circuit for the balanced oracle f(x) = x."""

from qiskit import QuantumCircuit


def deutsch_circuit():
    circuit = QuantumCircuit(2, 1)
    circuit.x(1)
    circuit.h([0, 1])
    circuit.cx(0, 1)
    circuit.h(0)
    circuit.measure(0, 0)
    return circuit


if __name__ == "__main__":
    deutsch_circuit().draw("mpl", filename="Deutsch_Algorithm.png")
