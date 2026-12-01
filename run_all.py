"""Run all reproducible experiments E1-E9 and save tables/figures."""

from experiments import (
    e1_reference,
    e2_convergence,
    e3_sparse_dense,
    e4_solvers,
    e5_precision,
    e6_edge_cases,
    e7_scaling,
    e8_snap,
    e9_ranking_metrics,
)

EXPERIMENTS = (
    e1_reference,
    e2_convergence,
    e3_sparse_dense,
    e4_solvers,
    e5_precision,
    e6_edge_cases,
    e7_scaling,
    e8_snap,
    e9_ranking_metrics,
)


def main():
    for experiment in EXPERIMENTS:
        print(experiment.run())


if __name__ == "__main__":
    main()
