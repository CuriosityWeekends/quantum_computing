#!/usr/bin/env python
# -*- coding: utf-8 -*-

import numpy as np
import matplotlib.pyplot as plt
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import circuit_drawer, plot_bloch_multivector
from qiskit.quantum_info import Statevector, partial_trace, DensityMatrix

plt.ion()

def create_bell_state_statevector():
    """Create a quantum circuit for statevector simulation (no measurement)."""
    qc = QuantumCircuit(2)
    
    qc.h(0)
    qc.cx(0, 1)
    
    return qc

if __name__ == "__main__":

    """Simulate the quantum circuit and plot the resulting states on Bloch spheres."""
    qc_statevector = create_bell_state_statevector()
    
    simulator = AerSimulator(method='statevector')
    
    statevector = Statevector.from_instruction(qc_statevector)
    
    print("Bell State |Ψ⟩ = (1/√2)(|00⟩ + |11⟩)")
    print(f"Statevector: {statevector}")
    print(f"Probabilities: {statevector.probabilities()}")
    
    fig1 = plot_bloch_multivector(statevector, title='Bell State |Ψ⟩ = (1/√2)(|00⟩ + |11⟩)')
    # fig1.savefig('bell_state_bloch_spheres.png', dpi=300, bbox_inches='tight')
    # plt.show()
    
    print("\nNote: Individual qubits in the Bell state are maximally mixed.")
    print("Their reduced density matrices are I/2 (identity/2), meaning they")
    print("appear at the center of the Bloch sphere with no preferred direction.")
    print("This demonstrates the entanglement - measuring one qubit affects the other!")

