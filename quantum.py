from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
import numpy as np


class QuantumState:

    def __init__(self):
        self.qc = QuantumCircuit(1)
        self.update_state()

    def update_state(self):
        self.state = Statevector.from_instruction(self.qc)

    def reset(self):
        self.qc = QuantumCircuit(1)
        self.update_state()

    def apply_gate(self, gate):

        if gate == "H":
            self.qc.h(0)

        elif gate == "X":
            self.qc.x(0)

        elif gate == "Z":
            self.qc.z(0)

        elif gate == "S":
            self.qc.s(0)

        elif gate == "T":
            self.qc.t(0)

        self.update_state()

    def probabilities(self):

        alpha, beta = self.state.data

        p0 = abs(alpha)**2
        p1 = abs(beta)**2

        return p0, p1


    def phases(self):
        """
        Returns phase angles of α and β
        """

        alpha, beta = self.state.data

        phase0 = np.angle(alpha)
        phase1 = np.angle(beta)

        return phase0, phase1


    def fidelity(self, target_state):
        """
        Compare with target quantum state
        """

        psi = self.state.data
        phi = np.array(target_state)

        overlap = np.vdot(phi, psi)

        return abs(overlap)**2


    def bloch_coordinates(self):

        alpha, beta = self.state.data

        x = 2*np.real(np.conj(alpha)*beta)
        y = 2*np.imag(np.conj(alpha)*beta)
        z = abs(alpha)**2 - abs(beta)**2

        return x,y,z