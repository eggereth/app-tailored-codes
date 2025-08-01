import numpy as np
import cirq

class OnSiteRepulsion(cirq.Gate):
    def __init__(self, t=0.0):
        super(OnSiteRepulsion, self)
        self.t = t

    def _num_qubits_(self):
        return 2
    
    def _decompose_(self, qubits):
        a, b = qubits
        yield cirq.SWAP(a, b)**(2*(self.t*2/np.pi))
        yield cirq.Rz(rads=np.pi/2).on(b)
        yield cirq.SWAP(a, b)**(3/2)
        yield cirq.Rz(rads=-2*self.t).on(a)
        yield cirq.SWAP(a, b)**(1/2)
        yield cirq.Rz(rads=-np.pi/2).on(b)

    def _circuit_diagram_info_(self, args):
        return f"On-Site Repulsion ({self.t})", ""

class HoppingInteraction(cirq.Gate):
    def __init__(self, t=0.0):
        super(HoppingInteraction, self)
        self.t = t

    def _num_qubits_(self):
        return 2
    
    def _decompose_(self, qubits):
        a, b = qubits
        yield cirq.Rz(rads=np.pi/2).on(b)
        yield cirq.SWAP(a, b)**(3/2)
        yield cirq.Rz(rads=self.t).on(a)
        yield cirq.Rz(rads=-self.t).on(b)
        yield cirq.SWAP(a, b)**(1/2)
        yield cirq.Rz(rads=-np.pi/2).on(b)

    def _circuit_diagram_info_(self, args):
        return f"Hopping Interaction ({self.t})", ""

class FermionicSwap(cirq.Gate):
    def __init__(self):
        super(FermionicSwap, self)

    def _num_qubits_(self):
        return 2
    
    def _decompose_(self, qubits):
        a, b = qubits
        yield cirq.Rz(rads=np.pi/2).on(b)
        yield cirq.SWAP(a, b)**(3/2)
        yield cirq.Rz(rads=np.pi).on(a)
        yield cirq.SWAP(a, b)**(1/2)
        yield cirq.Rz(rads=-np.pi/2).on(b)

    def _circuit_diagram_info_(self, args):
        return f"Fermionic SWAP", ""

class FermSwapAndOnSiteRepu(cirq.Gate):
    def __init__(self, t=0.0):
        super(FermSwapAndOnSiteRepu, self)
        self.t = t

    def _num_qubits_(self):
        return 2
    
    def _decompose_(self, qubits):
        a, b = qubits
        yield cirq.SWAP(a, b)**(2*(self.t*2/np.pi))
        yield cirq.Rz(rads=np.pi/2).on(b)
        yield cirq.SWAP(a, b)**(3/2)
        yield cirq.Rz(rads=-2*self.t+np.pi).on(a)
        yield cirq.SWAP(a, b)**(1/2)
        yield cirq.Rz(rads=-np.pi/2).on(b)

    def _circuit_diagram_info_(self, args):
        return f"Fermionic SWAP + On-Site Repulsion ({self.t})", ""

class FermSwapAndHoppInte(cirq.Gate):
    def __init__(self, t=0.0):
        super(FermSwapAndHoppInte, self)
        self.t = t

    def _num_qubits_(self):
        return 2
    
    def _decompose_(self, qubits):
        a, b = qubits
        yield cirq.Rz(rads=np.pi/2).on(b)
        yield cirq.SWAP(a, b)**(3/2)
        yield cirq.Rz(rads=self.t+np.pi).on(a)
        yield cirq.Rz(rads=-np.pi).on(b)
        yield cirq.SWAP(a, b)**(1/2)
        yield cirq.Rz(rads=-np.pi/2).on(b)

    def _circuit_diagram_info_(self, args):
        return f"Fermionic SWAP + Hopping Interaction ({self.t})", ""
