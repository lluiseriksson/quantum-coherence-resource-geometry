"""Pytest entry points for zero-float exact verification of Theorems 2.1--6.1."""

from __future__ import annotations

import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))

from verify_quantum_coherence_geometry import (
    audit_zero_float_ast,
    verify_theorem_2_1_mio_dio_l1_amplification_and_real_complex,
    verify_theorem_3_1_coherence_measures_and_extremal_families,
    verify_theorem_4_1_dio_vs_sio_distillation_gap,
    verify_theorem_5_1_probabilistic_smio_and_catalytic_boost,
    verify_theorem_6_1_correlated_coherence_catalysis,
)


def test_theorem_2_1_mio_dio_l1_amplification_and_real_complex() -> None:
    res = verify_theorem_2_1_mio_dio_l1_amplification_and_real_complex()
    assert "conference_parity_law" in res and "real_complex_hierarchy" in res


def test_theorem_3_1_coherence_measures_and_extremal_families() -> None:
    res = verify_theorem_3_1_coherence_measures_and_extremal_families()
    assert "rho_perp_saturation" in res and "isotropic_kink" in res and "conference_chain" in res


def test_theorem_4_1_dio_vs_sio_distillation_gap() -> None:
    res = verify_theorem_4_1_dio_vs_sio_distillation_gap()
    assert "exact_1_vs_0_separation" in res and "maximal_fidelity_gap" in res


def test_theorem_5_1_probabilistic_smio_and_catalytic_boost() -> None:
    res = verify_theorem_5_1_probabilistic_smio_and_catalytic_boost()
    assert "smio_catalytic_ceiling" in res and "rho_perp_exact_attainment" in res


def test_theorem_6_1_correlated_coherence_catalysis() -> None:
    res = verify_theorem_6_1_correlated_coherence_catalysis()
    assert "hadamard_4x2m_and_8x2_saturation" in res and "dio_channel_and_incoherent_floor" in res


def test_zero_float_ast_clean() -> None:
    assert audit_zero_float_ast() == "ZERO_FLOAT_AST_CLEAN"
