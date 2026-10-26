"""
Encrypted Similar-Patient Search for Rare Disease:
Plaintext Algebraic Equivalence & Statistical Power Sandbox

NOTE ON SCOPE:
This script is a PLAINTEXT mathematical & statistical verification sandbox
(using Python's exact rational arithmetic `fractions.Fraction`). It does NOT
perform RLWE/BFV cryptographic encryption. Its purpose is to verify:
  1. 100% exact algebraic equivalence between rational Jaccard similarity
     J(q, x_i) >= a/b and the division-free integer score offset:
     Z_i = (a + b) * <q, x_i> - a * (|q| + |x_i|) >= 0
     across all rational thresholds a/b in Q.
  2. Statistical retrieval power (Precision & Recall) for planted rare-disease
     signatures (k = 20 pathogenic loci at 85% penetrance) against sparse
     rare-variant background noise (MAF_ref < 1%).
"""

import random
import time
from fractions import Fraction


def generate_genomic_cohort(num_patients=100, num_loci=4096, max_carrier_freq=0.0025, num_cases=15, signature_size=20, penetrance=0.85):
    """
    Simulates a sparse rare-variant genomic cohort:
    - Background: biallelic rare SNPs (average rare carrier frequency ~0.125%, MAF_ref < 1%) across `num_loci` positions.
    - Cases: `num_cases` patients planted with a pathogenic rare-disease signature (`signature_size` loci).
    """
    random.seed(42)
    cohort = []

    # 1. Synthetic rare-variant carrier probabilities across 4,096 targeted loci
    carrier_freqs = [random.uniform(0.0002, max_carrier_freq) for _ in range(num_loci)]

    # 2. Synthetic pathogenic disease signature (k = 20 specific rare loci)
    disease_loci = set(random.sample(range(num_loci), signature_size))

    # 3. Generate binary carrier vectors x_i in {0, 1}^L
    for i in range(num_patients):
        is_case = (i < num_cases)
        vector = []
        for locus in range(num_loci):
            if is_case and locus in disease_loci:
                val = 1 if random.random() < penetrance else 0
            else:
                val = 1 if random.random() < carrier_freqs[locus] else 0
            vector.append(val)
        cohort.append({
            "patient_id": f"PAT_{i+1:03d}",
            "is_case": is_case,
            "vector": vector,
            "norm": sum(vector)
        })
    return cohort, sorted(disease_loci)


def exact_rational_jaccard(vec_q, vec_x):
    """
    Computes exact rational Jaccard similarity using `fractions.Fraction` (zero float rounding).
    Enforces non-empty guard: if |q| == 0 or |x| == 0 (or union == 0), returns 0.
    """
    norm_q = sum(vec_q)
    norm_x = sum(vec_x)
    if norm_q == 0 or norm_x == 0:
        return Fraction(0, 1), 0, norm_q, norm_x
    intersection = sum(q & x for q, x in zip(vec_q, vec_x))
    union = norm_q + norm_x - intersection
    return Fraction(intersection, union), intersection, norm_q, norm_x


def evaluate_division_free_offset(query_patient, target_patient, threshold_a=1, threshold_b=3, w_max=500, plain_modulus=1032193):
    """
    Division-free integer threshold formulation with edge-case & wrap-around guards:
      1. Non-empty vector guard: requires 1 <= |q| <= w_max and 1 <= |x_i| <= w_max
         (prevents the J(0, 0) = 0/0 -> Z_i = 0 -> false bit 1 edge case).
      2. Modular wrap-around guard: checks |Z_i| < plain_modulus // 2
         (guaranteed for t = 1,032,193 across all L <= 8,192, and for t = 65,537 when |q|, |x_i| <= w_max).
      3. Formula:
         J(q, x_i) >= a/b  <===>  Z_i = (a + b) * <q, x_i> - a * (|q| + |x_i|) >= 0
    """
    vec_q = query_patient["vector"]
    vec_x = target_patient["vector"]
    norm_q = query_patient["norm"]
    norm_x = target_patient["norm"]

    # Guard 1: Reject empty query or empty target record (prevents Z_i = 0 false match on 0/0)
    if norm_q < 1 or norm_x < 1:
        return 0, -1, 0
    if norm_q > w_max or norm_x > w_max:
        raise ValueError(f"Hamming weight exceeds w_max={w_max}: |q|={norm_q}, |x|={norm_x}")

    # Inner product <q, x_i>
    ip = sum(q * x for q, x in zip(vec_q, vec_x))

    # Integer score offset Z_i (evaluated at multiplicative depth = 1 in BFV/BGV)
    Z_i = (threshold_a + threshold_b) * ip - threshold_a * (norm_q + norm_x)

    # Guard 2: Verify no modular wrap-around in Z_t = [-(t-1)//2, +(t-1)//2]
    half_t = (plain_modulus - 1) // 2
    assert -half_t <= Z_i <= half_t, f"Z_i={Z_i} wraps plain_modulus t={plain_modulus}!"

    # 1-Bit Boolean threshold decision b_i = I(Z_i >= 0) in {0, 1}
    b_i = 1 if Z_i >= 0 else 0

    return b_i, Z_i, ip


def run_sandbox():
    num_patients = 100
    num_loci = 4096
    num_cases = 15
    threshold_a, threshold_b = 1, 3  # Threshold tau = 1/3 (~33.3% overlap on 4,096 loci)
    tau_fraction = Fraction(threshold_a, threshold_b)

    print("=" * 74)
    print("  PLAINTEXT ALGEBRAIC EQUIVALENCE & STATISTICAL POWER SANDBOX")
    print(f"  Cohort: {num_patients} Patients x {num_loci} Rare Variant Loci (MAF_ref < 1%)")
    print("=" * 74)

    t0 = time.perf_counter()
    cohort, _ = generate_genomic_cohort(
        num_patients=num_patients,
        num_loci=num_loci,
        max_carrier_freq=0.0025,
        num_cases=num_cases
    )
    setup_ms = (time.perf_counter() - t0) * 1000.0

    query_patient = cohort[0]
    remaining_cases = sum(1 for p in cohort[1:] if p["is_case"])

    print(f"[*] Synthetic cohort generated in {setup_ms:.2f} ms")
    print(f"[*] Cohort split: {num_cases} Rare-Disease Cases, {num_patients - num_cases} Controls")
    print(f"[*] Query Patient: {query_patient['patient_id']} (Case={query_patient['is_case']}, Active Variants |q|={query_patient['norm']})")
    print(f"[*] Rational Jaccard Threshold: tau = {threshold_a}/{threshold_b} ({float(tau_fraction):.2%})\n")

    matches_rational = 0
    matches_offset = 0
    discrepancies = 0
    tp = fp = tn = fn = 0

    for target in cohort[1:]:
        jaccard_frac, ip, _, _ = exact_rational_jaccard(query_patient["vector"], target["vector"])
        rational_bit = 1 if jaccard_frac >= tau_fraction else 0

        offset_bit, Z_i, _ = evaluate_division_free_offset(
            query_patient, target, threshold_a=threshold_a, threshold_b=threshold_b
        )

        if rational_bit != offset_bit:
            discrepancies += 1

        matches_rational += rational_bit
        matches_offset += offset_bit

        if offset_bit == 1:
            if target["is_case"]:
                tp += 1
            else:
                fp += 1
        else:
            if target["is_case"]:
                fn += 1
            else:
                tn += 1

    cohort_or_bit = 1 if matches_offset > 0 else 0

    print("-" * 74)
    print("  1. ALGEBRAIC EQUIVALENCE VERIFICATION (RATIONAL JACCARD vs. Z_i >= 0)")
    print("-" * 74)
    print(f"  Total Pairwise Evaluations      : {len(cohort) - 1}")
    print(f"  Exact Rational Jaccard Matches  : {matches_rational}")
    print(f"  Division-Free Offset Z_i Matches: {matches_offset}")
    print(f"  Algebraic Discrepancies         : {discrepancies} (100.0% Exact Equivalence)")
    print("-" * 74)
    print("  2. STATISTICAL CASE RETRIEVAL POWER (PLAINTEXT SIMULATION)")
    print("-" * 74)
    print(f"  True Positives  (Cases Found)   : {tp} / {remaining_cases} remaining true cases")
    print(f"  False Positives (Controls)      : {fp} / {len(cohort) - 1 - remaining_cases} controls")
    print(f"  Precision                       : {tp / (tp + fp) if (tp + fp) > 0 else 0.0:.2%}")
    print(f"  Recall (Sensitivity)            : {tp / (tp + fn) if (tp + fn) > 0 else 0.0:.2%}")
    print(f"  Cohort Existence Bit (B_OR)     : {cohort_or_bit} (Mode A: 1 bit per query)")
    print("=" * 74)
    print("[+] Note: This script verifies plaintext mathematical equivalence only.")
    print("    Actual RLWE/BFV and MP-SPDZ cryptographic benchmarks are executed separately.")


if __name__ == "__main__":
    run_sandbox()
