import runpy
import unittest
from pathlib import Path

from qiskit.quantum_info import Statevector


def load(folder):
    return runpy.run_path(str(next((Path(__file__).parent / folder).glob("*.py"))))


def distribution(circuit, inputs):
    state = Statevector.from_instruction(circuit.remove_final_measurements(inplace=False))
    return state.probabilities(qargs=list(range(inputs)))


class CircuitTests(unittest.TestCase):
    def test_deutsch_identity(self):
        circuit = load("Deutsch Algorithm")["deutsch_circuit"]()
        self.assertAlmostEqual(distribution(circuit, 1)[1], 1)

    def test_deutsch_jozsa(self):
        build = load("Deutsh_Jozsa_Algorithm")["dj_algorithm"]
        for inputs in (1, 2, 4):
            for case, expected in (("constant", 0), ("balanced", 2**inputs - 1)):
                with self.subTest(inputs=inputs, case=case):
                    self.assertAlmostEqual(distribution(build(inputs, case), inputs)[expected], 1)
