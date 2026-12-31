import argparse
import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from .alphafold_cli import analyze_structure, fetch_structure
from .io import read_first_fasta, read_vcf_positions
from .signals import eiip, variant_density, windowed_gc
from .spectral import coherence, multitaper_psd, spectral_entropy, welch_psd
from .wavelets import cwt_power
from .volterra_cli import run_volterra, synthetic_table
from .hybrid_cli import inverse_demo, prepare_dog10k_aging, prepare_gse9794
from .vaccine_eval import run_gse102459, run_gse190001
from .immunotherapy_cli import immunotherapy_demo
from .stochastic_cli import stochastic_immunotherapy_demo
from .superiority_cli import policy_superiority_benchmark
from .off_policy_cli import evaluate_logged_policy_file
from .melanoma_benchmark import run_melanoma_benchmark
from .osteosarcoma_benchmark import run_osteosarcoma_benchmark
from .osteosarcoma_data import prepare_gse76127


def _save_spectrum(x: np.ndarray, out: Path, title: str, sample_spacing: float = 1.0) -> dict:
    fs = 1 / sample_spacing
    fw, pw = welch_psd(x, fs)
    fm, pm = multitaper_psd(x, fs)
    pd.DataFrame({"frequency": fm, "multitaper_psd": pm}).to_csv(out / "spectrum.csv", index=False)
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.semilogy(fw[1:], pw[1:] + np.finfo(float).eps, label="Welch")
    ax.semilogy(fm[1:], pm[1:] + np.finfo(float).eps, label="Multitaper", alpha=.8)
    ax.set(xlabel="cycles / bp" if sample_spacing == 1 else "cycles / bp", ylabel="PSD", title=title)
    ax.legend(); fig.tight_layout(); fig.savefig(out / "spectrum.png", dpi=160); plt.close(fig)
    peak = int(np.argmax(pm[1:]) + 1)
    return {"spectral_entropy": spectral_entropy(pm), "peak_frequency": float(fm[peak]),
            "peak_period_bp": float(1 / fm[peak]) if fm[peak] > 0 else None}


def analyze(sequence: str, out: Path, window: int, positions: np.ndarray | None = None) -> None:
    out.mkdir(parents=True, exist_ok=True)
    summary = {"sequence_length": len(sequence), "window_bp": window}
    summary["eiip"] = _save_spectrum(eiip(sequence), out, "EIIP sequence spectrum")
    gc = windowed_gc(sequence, window)
    pd.DataFrame({"window_start_0based": np.arange(len(gc)) * window, "gc_fraction": gc}).to_csv(
        out / "gc_track.csv", index=False)
    scales, frequencies, power = cwt_power(eiip(sequence))
    np.savez_compressed(out / "wavelet_power.npz", scales=scales, frequencies=frequencies, power=power)
    fig, ax = plt.subplots(figsize=(9, 4)); ax.imshow(np.log1p(power), aspect="auto", origin="lower",
        extent=[0, len(sequence), scales.min(), scales.max()]); ax.set(xlabel="base index", ylabel="scale",
        title="EIIP Morlet wavelet power"); fig.tight_layout(); fig.savefig(out / "wavelet.png", dpi=160); plt.close(fig)
    if positions is not None:
        vd = variant_density(positions, len(sequence), window)[:len(gc)]
        pd.DataFrame({"window_start_0based": np.arange(len(vd)) * window,
                      "variant_count": vd}).to_csv(out / "variant_track.csv", index=False)
        if len(vd) >= 8:
            f, c = coherence(gc[:len(vd)], vd, fs=1 / window)
            pd.DataFrame({"frequency_cycles_per_bp": f, "coherence": c}).to_csv(
                out / "gc_variant_coherence.csv", index=False)
            summary["max_gc_variant_coherence"] = float(np.max(c[1:])) if len(c) > 1 else None
        summary["variant_count"] = int(len(positions))
    (out / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")


def main() -> None:
    parser = argparse.ArgumentParser(description="DSP analysis of canine genomic signals")
    sub = parser.add_subparsers(dest="command", required=True)
    demo = sub.add_parser("demo"); demo.add_argument("--out", type=Path, default=Path("results/demo"))
    run = sub.add_parser("analyze"); run.add_argument("--fasta", type=Path, required=True)
    run.add_argument("--vcf", type=Path); run.add_argument("--window", type=int, default=1000)
    run.add_argument("--out", type=Path, required=True)
    volterra = sub.add_parser("volterra-fit", help="fit a chromosome-validated Volterra model")
    volterra.add_argument("--table", type=Path, required=True)
    volterra.add_argument("--inputs", nargs="+", required=True)
    volterra.add_argument("--target", required=True)
    volterra.add_argument("--group", default="chromosome")
    volterra.add_argument("--exposure")
    volterra.add_argument("--memory", type=int, default=11)
    volterra.add_argument("--basis", type=int, default=4)
    volterra.add_argument("--order", type=int, choices=[1, 2], default=2)
    volterra.add_argument("--family", choices=["gaussian", "poisson"], default="poisson")
    volterra.add_argument("--alpha", type=float, default=.01)
    volterra.add_argument("--l1-ratio", type=float, default=.5)
    volterra.add_argument("--out", type=Path, required=True)
    synth = sub.add_parser("volterra-demo", help="generate and fit a known nonlinear system")
    synth.add_argument("--out", type=Path, default=Path("results/volterra-demo"))
    expression = sub.add_parser("prepare-gse9794", help="prepare a real canine RNA time course")
    expression.add_argument("--matrix", type=Path, required=True)
    expression.add_argument("--modules", type=int, default=8)
    expression.add_argument("--out", type=Path, required=True)
    aging = sub.add_parser("prepare-dog10k-aging", help="prepare real Dog10K aging expression")
    aging.add_argument("--expression", type=Path, required=True)
    aging.add_argument("--information", type=Path, required=True)
    aging.add_argument("--modules", type=int, default=8)
    aging.add_argument("--out", type=Path, required=True)
    inverse = sub.add_parser("inverse-demo", help="run robust vaccine inverse-control benchmark")
    inverse.add_argument("--scenarios", type=int, default=8)
    inverse.add_argument("--maxiter", type=int, default=60)
    inverse.add_argument("--out", type=Path, default=Path("results/inverse-demo"))
    immunotherapy = sub.add_parser("immunotherapy-demo", help="run combination-therapy inverse benchmark")
    immunotherapy.add_argument("--scenarios", type=int, default=12)
    immunotherapy.add_argument("--maxiter", type=int, default=60)
    immunotherapy.add_argument("--out", type=Path, default=Path("results/immunotherapy-demo"))
    stochastic = sub.add_parser("stochastic-immunotherapy-demo",
                                help="run stochastic state-space inverse benchmark")
    stochastic.add_argument("--draws", type=int, default=256)
    stochastic.add_argument("--particles", type=int, default=384)
    stochastic.add_argument("--maxiter", type=int, default=24)
    stochastic.add_argument("--seed", type=int, default=42)
    stochastic.add_argument("--out", type=Path,
                            default=Path("results/stochastic-immunotherapy-demo"))
    benchmark = sub.add_parser("immunotherapy-policy-benchmark",
                               help="compare locked PK/PD-QSP and Volterra policies")
    benchmark.add_argument("--draws", type=int, default=96)
    benchmark.add_argument("--scenarios", type=int, default=12)
    benchmark.add_argument("--maxiter", type=int, default=18)
    benchmark.add_argument("--seed", type=int, default=73)
    benchmark.add_argument("--reference-schedule", type=Path)
    benchmark.add_argument("--out", type=Path,
                           default=Path("results/immunotherapy-policy-benchmark"))
    logged = sub.add_parser("evaluate-logged-policy",
                            help="run fail-closed longitudinal off-policy evaluation")
    logged.add_argument("--table", type=Path, required=True)
    logged.add_argument("--gamma", type=float, default=1.0)
    logged.add_argument("--cross-fitted", action="store_true")
    logged.add_argument("--out", type=Path, required=True)
    melanoma = sub.add_parser(
        "melanoma-neoadjuvant-benchmark",
        help="benchmark a nonlinear stochastic DSP policy against OpACIN-neo and NADINA",
    )
    melanoma.add_argument("--anchors", type=Path,
                          default=Path("data/clinical/melanoma_clinical_anchors.csv"))
    melanoma.add_argument("--draws", type=int, default=192)
    melanoma.add_argument("--candidates", type=int, default=96)
    melanoma.add_argument("--seed", type=int, default=142)
    melanoma.add_argument("--out", type=Path,
                          default=Path("results/melanoma-neoadjuvant-benchmark"))
    osteo_data = sub.add_parser(
        "prepare-gse76127",
        help="prepare the real 33-dog osteosarcoma tumor/DFI cohort",
    )
    osteo_data.add_argument("--matrix", type=Path, required=True)
    osteo_data.add_argument("--supplements", type=Path, required=True)
    osteo_data.add_argument("--components", type=int, default=5)
    osteo_data.add_argument("--out", type=Path, required=True)
    osteo = sub.add_parser(
        "osteosarcoma-rna-design",
        help="run the comparative Volterra-HSMM RNA-vaccine design benchmark",
    )
    osteo.add_argument("--anchors", type=Path,
                       default=Path("data/clinical/osteosarcoma_clinical_anchors.csv"))
    osteo.add_argument(
        "--candidates", type=Path,
        help="deidentified candidate-feature CSV; requires --design-spec",
    )
    osteo.add_argument(
        "--design-spec", type=Path,
        help="schema-v1 JSON with patient-specific DLA/clone constraints and scenarios",
    )
    osteo.add_argument(
        "--gse76127-matrix", type=Path,
        default=Path("data/raw/gse76127/GSE76127_series_matrix.txt.gz"),
    )
    osteo.add_argument(
        "--gse76127-supplements", type=Path,
        default=Path("data/raw/gse76127/PMC4759767_SupplementaryFiles.zip"),
    )
    osteo.add_argument("--skip-real-data", action="store_true")
    osteo.add_argument("--draws", type=int, default=192)
    osteo.add_argument("--seed", type=int, default=2608)
    osteo.add_argument("--out", type=Path,
                       default=Path("results/osteosarcoma-rna-design"))
    vaccine_eval = sub.add_parser("evaluate-gse190001", help="validate vaccine-response kernels")
    vaccine_eval.add_argument("--prime", type=Path, required=True)
    vaccine_eval.add_argument("--boost", type=Path, required=True)
    vaccine_eval.add_argument("--soft", type=Path, required=True)
    vaccine_eval.add_argument("--out", type=Path, required=True)
    external = sub.add_parser("evaluate-gse102459", help="external two-dose vaccine replication")
    external.add_argument("--matrix", type=Path, required=True)
    external.add_argument("--modules", type=int, default=3)
    external.add_argument("--out", type=Path, required=True)
    af_fetch = sub.add_parser("alphafold-fetch", help="download an AlphaFold DB model by UniProt accession")
    af_fetch.add_argument("--uniprot", required=True)
    af_fetch.add_argument("--out", type=Path, required=True)
    af_analyze = sub.add_parser("alphafold-analyze", help="spectral analysis of an AlphaFold confidence track")
    af_analyze.add_argument("--struct", type=Path, required=True)
    af_analyze.add_argument("--variants", type=Path)
    af_analyze.add_argument("--flank", type=int, default=5)
    af_analyze.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    if args.command == "demo":
        rng = np.random.default_rng(42)
        motif = "ATGCGT"; sequence = (motif * 1000) + "".join(rng.choice(list("ACGT"), 6000))
        analyze(sequence, args.out, 100)
    elif args.command == "analyze":
        contig, sequence = read_first_fasta(args.fasta)
        positions = read_vcf_positions(args.vcf, contig) if args.vcf else None
        analyze(sequence, args.out, args.window, positions)
    elif args.command == "volterra-fit":
        run_volterra(args.table, args.out, args.inputs, args.target, args.group, args.exposure,
                     args.memory, args.basis, args.order, args.family, args.alpha, args.l1_ratio)
    elif args.command == "volterra-demo":
        table = args.out / "synthetic_tracks.csv"
        synthetic_table(table)
        run_volterra(table, args.out, ["gc", "repeat"], "variant_count", "chromosome",
                     "callable_bases", 7, 3, 2, "poisson", .001, .5)
    elif args.command == "prepare-gse9794":
        prepare_gse9794(args.matrix, args.out, args.modules)
    elif args.command == "prepare-dog10k-aging":
        prepare_dog10k_aging(args.expression, args.information, args.out, args.modules)
    elif args.command == "inverse-demo":
        inverse_demo(args.out, args.scenarios, args.maxiter)
    elif args.command == "immunotherapy-demo":
        immunotherapy_demo(args.out, args.scenarios, args.maxiter)
    elif args.command == "stochastic-immunotherapy-demo":
        stochastic_immunotherapy_demo(args.out, args.draws, args.particles,
                                      args.maxiter, args.seed)
    elif args.command == "immunotherapy-policy-benchmark":
        policy_superiority_benchmark(args.out, args.draws, args.scenarios,
                                     args.maxiter, args.seed, args.reference_schedule)
    elif args.command == "evaluate-logged-policy":
        evaluate_logged_policy_file(args.table, args.out, args.gamma, args.cross_fitted)
    elif args.command == "melanoma-neoadjuvant-benchmark":
        run_melanoma_benchmark(args.out, args.anchors, args.draws, args.candidates, args.seed)
    elif args.command == "prepare-gse76127":
        prepare_gse76127(args.matrix, args.supplements, args.out, args.components)
    elif args.command == "osteosarcoma-rna-design":
        matrix = None if args.skip_real_data else args.gse76127_matrix
        supplements = None if args.skip_real_data else args.gse76127_supplements
        run_osteosarcoma_benchmark(
            out=args.out,
            anchors=args.anchors,
            candidate_file=args.candidates,
            design_spec_file=args.design_spec,
            gse76127_matrix=matrix,
            gse76127_supplements=supplements,
            draws=args.draws,
            seed=args.seed,
        )
    elif args.command == "evaluate-gse190001":
        run_gse190001(args.prime, args.boost, args.soft, args.out)
    elif args.command == "evaluate-gse102459":
        run_gse102459(args.matrix, args.out, args.modules)
    elif args.command == "alphafold-fetch":
        fetch_structure(args.uniprot, args.out)
    else:
        analyze_structure(args.struct, args.out, args.variants, args.flank)


if __name__ == "__main__":
    main()
