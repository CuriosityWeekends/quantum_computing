import numpy as np
import matplotlib.pyplot as plt
plt.ion()
import qutip as qutip


def create_gate_from_matrix(matrix):
    """Create a quantum gate from a matrix"""
    return qutip.Qobj(np.array(matrix, dtype=complex))

def create_x_gate():
    """Create the Pauli-X gate matrix"""
    return qutip.sigmax()


def create_state_from_coefficients(alpha, beta):
    """Create a quantum state from coefficients: α|0⟩ + β|1⟩"""
    # Create the state vector [α, β]
    vector = np.array([alpha, beta], dtype=complex)
    return create_state_from_vector(vector)

def create_state_from_vector(vector):
    """Create a quantum state from a raw vector, ensuring it's normalized"""
    vector = np.array(vector, dtype=complex)
    
    # Check if the vector is normalized
    norm = np.linalg.norm(vector)
    if not np.isclose(norm, 1.0, atol=1e-10):
        print(f"Warning: State vector is not normalized! Norm = {norm}")
        print(f"Original vector: {vector}")
        
        if norm == 0:
            print("Error: Cannot normalize zero vector!")
            return None
        
        # Normalize the vector
        normalized_vector = vector / norm
        print(f"Normalized vector: {normalized_vector}")
        print(f"New norm: {np.linalg.norm(normalized_vector)}")
    else:
        normalized_vector = vector
    
    return qutip.Qobj(normalized_vector)

def create_hadamard_gate():
    """Create the Hadamard gate matrix"""
    return create_gate_from_matrix(1/np.sqrt(2) * np.array([[1, 1], [1, -1]]))

def apply_x_gate(state):
    """Apply X gate to a quantum state"""
    x_gate = create_x_gate()
    return x_gate * state

def apply_hadamard_gate(state):
    """Apply Hadamard gate to a quantum state"""
    h_gate = create_hadamard_gate()
    return h_gate * state

def visualize_bloch_sphere(initial_state, final_state, title="X Gate Operation"):
    """Visualize states on Bloch sphere"""
    b = qutip.Bloch()
    b.add_states([initial_state, final_state])
    b.vector_color = ['blue', 'red']
    b.point_color = ['blue', 'red']
    b.point_marker = ['o', 's']
    b.point_size = [25, 25]
    
    b.add_annotation(initial_state, '|ψ⟩')
    b.add_annotation(final_state, 'X|ψ⟩')
    
    plt.title(title)
    b.show()


if __name__ == "__main__ ":
    print("Pauli-X Gate Demonstration")
    print("=" * 30)
    
    # X gate matrix
    x_gate = create_x_gate()
    print("X Gate Matrix:")
    print(x_gate)
    print()
    
    # Test on |0⟩ state
    print("1. Applying X gate to |0⟩:")
    state_0 = qutip.basis(2, 0)  # |0⟩
    result_0 = apply_x_gate(state_0)
    print(f"Initial state |0⟩: {state_0.full().flatten()}")
    print(f"After X gate: {result_0.full().flatten()}")
    print("This should be |1⟩")
    print()
    
    # Test on |1⟩ state
    print("2. Applying X gate to |1⟩:")
    state_1 = qutip.basis(2, 1)  # |1⟩
    result_1 = apply_x_gate(state_1)
    print(f"Initial state |1⟩: {state_1.full().flatten()}")
    print(f"After X gate: {result_1.full().flatten()}")
    print("This should be |0⟩")
    print()
    
    # Test on superposition state
    print("3. Applying X gate to |+⟩ = (|0⟩ + |1⟩)/√2:")
    state_plus = (qutip.basis(2, 0) + qutip.basis(2, 1)).unit()  # |+⟩
    result_plus = apply_x_gate(state_plus)
    print(f"Initial state |+⟩: {state_plus.full().flatten()}")
    print(f"After X gate: {result_plus.full().flatten()}")
    print("This should be |+⟩ (unchanged)")
    print()
    
    # Test on |−⟩ state
    print("4. Applying X gate to |−⟩ = (|0⟩ - |1⟩)/√2:")
    state_minus = (qutip.basis(2, 0) - qutip.basis(2, 1)).unit()  # |−⟩
    result_minus = apply_x_gate(state_minus)
    print(f"Initial state |−⟩: {state_minus.full().flatten()}")
    print(f"After X gate: {result_minus.full().flatten()}")
    print("This should be -|−⟩")
    print()
    
    # Visualizations
    print("Generating Bloch sphere visualizations...")
    
    # |0⟩ → |1⟩
    visualize_bloch_sphere(state_0, result_0, "X Gate: |0⟩ → |1⟩")
    
    # |1⟩ → |0⟩
    visualize_bloch_sphere(state_1, result_1, "X Gate: |1⟩ → |0⟩")
    
    # |+⟩ → |+⟩
    visualize_bloch_sphere(state_plus, result_plus, "X Gate: |+⟩ → |+⟩")
    
    # |−⟩ → -|−⟩
    visualize_bloch_sphere(state_minus, result_minus, "X Gate: |−⟩ → -|−⟩")
