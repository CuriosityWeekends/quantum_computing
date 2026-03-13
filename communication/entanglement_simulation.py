#!/usr/bin/env python3
"""
Quantum Entanglement Simulation using Qiskit
============================================
This script creates a Bell state (maximally entangled state) using Qiskit,
visualizes the quantum circuit, and displays the quantum states on Bloch spheres.
"""

import numpy as np
import matplotlib.pyplot as plt
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import circuit_drawer, plot_bloch_multivector
from qiskit.quantum_info import Statevector, partial_trace, DensityMatrix

plt.ion()

def create_bell_state_circuit(qc):
    """Create a quantum circuit that generates a Bell state (entangled state)."""
    # qc = QuantumCircuit(2, 2)
    
    # qc.h(0)
    # qc.cx(0, 1)
    
    qc.measure_all()
    
    return qc

def create_bell_state_statevector():
    """Create a quantum circuit for statevector simulation (no measurement)."""
    qc = QuantumCircuit(2)
    
    qc.h(0)
    qc.cx(0, 1)
    
    return qc

def visualize_circuit(qc):
    """Visualize the quantum circuit."""
    fig, ax = plt.subplots(figsize=(10, 4))
    qc.draw(output='mpl', ax=ax, style='iqp')
    plt.title('Bell State Quantum Circuit')
    plt.tight_layout()
    # plt.savefig('bell_state_circuit.png', dpi=300, bbox_inches='tight')
    # plt.show()

def simulate_and_plot_states(qc_statevector):
    """Simulate the quantum circuit and plot the resulting states on Bloch spheres."""
    # qc_statevector = create_bell_state_statevector()
    
    simulator = AerSimulator(method='statevector')
    
    statevector = Statevector.from_instruction(qc_statevector)
    
    print("Bell State |Ψ⟩ = (1/√2)(|00⟩ + |11⟩)")
    print(f"Statevector: {statevector}")
    print(f"Probabilities: {statevector.probabilities()}")
    
    # density_matrix = DensityMatrix(statevector)
    
    # rho_0 = partial_trace(density_matrix, [1])
    # rho_1 = partial_trace(density_matrix, [0])
    
    # print(f"\nReduced density matrix of qubit 0:\n{rho_0}")
    # print(f"Reduced density matrix of qubit 1:\n{rho_1}")
    
    fig1 = plot_bloch_multivector(statevector, title='Bell State |Ψ⟩ = (1/√2)(|00⟩ + |11⟩)')
    fig1.savefig('bell_state_bloch_spheres.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print("\nNote: Individual qubits in the Bell state are maximally mixed.")
    print("Their reduced density matrices are I/2 (identity/2), meaning they")
    print("appear at the center of the Bloch sphere with no preferred direction.")
    print("This demonstrates the entanglement - measuring one qubit affects the other!")

def run_measurement_simulation(qc):
    """Run the measurement simulation to show correlation."""
    # qc = create_bell_state_circuit()
    
    simulator = AerSimulator()
    compiled_circuit = transpile(qc, simulator)
    
    job = simulator.run(compiled_circuit, shots=1000)
    result = job.result()
    counts = result.get_counts()
    
    print(f"\nMeasurement results (1000 shots):")
    print(f"Counts: {counts}")
    
    plt.figure(figsize=(8, 6))
    plt.bar(counts.keys(), counts.values())
    plt.xlabel('Measurement Outcomes')
    plt.ylabel('Count')
    plt.title('Bell State Measurement Results\nShowing Perfect Correlation')
    plt.grid(True, alpha=0.3)
    # plt.savefig('bell_state_measurements.png', dpi=300, bbox_inches='tight')
    plt.show()

if __name__ == "__main__":
# def main():
    """Main function to run the entanglement simulation."""
    print("Quantum Entanglement Simulation")
    print("=" * 40)

    qc_statevector = create_bell_state_statevector()

    qc_circuit = qc_statevector.copy()  # Create a copy for measurement simulation
    
    qc_circuit = create_bell_state_circuit(qc_circuit)
    
    # print("\n1. Visualizing the Bell State Circuit...")
    # visualize_circuit(qc)
    
    print("\n2. Simulating quantum states and plotting on Bloch spheres...")
    # simulate_and_plot_states(qc_statevector)
    
    print("\n3. Running measurement simulation...")
    run_measurement_simulation(qc_circuit)
    
    print("\nSimulation completed!")
    # print("Generated files:")
    # print("- bell_state_circuit.png")
    # print("- bell_state_bloch_spheres.png") 
    # print("- bell_state_measurements.png")

if __name__ == "__main__":
    # main()
    pass
