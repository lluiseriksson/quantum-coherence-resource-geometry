import Lake
open Lake DSL

package «quantum_coherence_geometry» where
  moreLeanArgs := #["-DwarningAsError=true"]

@[default_target]
lean_lib «QuantumCoherenceGeometry» where
  roots := #[`QuantumCoherenceGeometry]
