# Bounded Post Correspondence Problem — DNA-Inspired Evolutionary Simulator (Python)

Course project for **Elementos de Programação** (*Programming Fundamentals*), 1st Year · Semester 1 (October 2024), BSc in Applied Mathematics and Computation (LMAC), Instituto Superior Técnico (IST), University of Lisbon.  
**Project grade: 17.4 / 20** *(Final course grade: 12 / 20 · 6 ECTS).*

> **Report:** `report/Relatorio_EPROG.pdf` is written in Portuguese; architecture and experimental findings are summarized in English below.

## Course Context
Introductory programming course covering imperative, recursive, functional, and modular software design in **Python**. This project implements a stochastic discrete-event simulator inspired by **DNA computing** and **evolutionary algorithms** (referencing Post 1946, Adleman 1994, and Kari, Gloor & Yu 2000) to search for exact or approximate solutions to the NP-complete **Bounded Post Correspondence Problem (BPCP)**.

## Modular Architecture
Structured around layered abstract data types (ADTs) across separate Python modules:
- **Pieces (`Peças`):** `createpeca`, `fillpeca`, `getFirstPart`, `getLastPart` — represents each domino tile as a pair of strings.
- **Strands (`Tranças`):** `NewTranca`, `FillTranca`, `juntatrancas`, `TrancaParaString`, `avaliaSemelhancaTranca`, `tiraPeca`, `TamanhoTranca` — sequences of tiles with similarity evaluation.
- **Mixture (`Mistura`):** `createMistura`, `somaTrancaAMistura`, `avaliasemelhanca`, `GetRandomElement`, `TiraTranca`, `NumeroTrancasNaMistura` — evolving population of strands.
- **Events & Pending Event Chain (`Evento`, `CAP`):** `CriarEvento`, `time`, `kind` (*Progress* vs. *Control*); time-ordered agenda via `CAPCreate`, `AddEvent`, `delE`, `nextEvent`.
- **Stochastic Helpers (`OutrasFunções`):** `exprandom(m)` for exponential inter-arrival times.
- **Simulator (`simulador.sim`):** Runs `tprog`, `tcont`, `prob`, `adm`, `lista_de_pecas`, `k`, `tempo_limite`, `comp` — *Progress* events randomly concatenate strands (accepting lower-similarity merges with probability `prob`); *Control* events fragment strands below threshold `adm` and track the highest-similarity valid sequence.

## Experimental Analysis (`unittest` + Fixed Seeds)
Evaluated sensitivity across all **8 parameters** using Python's `unittest` framework and `random.seed(8)` (`random.seed(3)` for `k`), generating 22 convergence curves:
- **Solvable vs. unsolvable tile sets:** Base solvable instance reached similarity **1.0**; unsolvable test set `[["A","B"],["AB","A"],["B","BAB"]]` plateaued at **0.8**.
- **Event timing (`tprog`, `tcont`):** Required `tempo_limite` scaled directly with both intervals (`tprog`: 50 → 3000, 10 → 650, 5 → 320; `tcont`: 50 → 3100, 5 → 350, 0.1 → 40).
- **Acceptance probability (`prob`):** Balanced value **0.5** solved in `tempo_limite = 60`, whereas extremes (`0.1` and `1.0`) required `33,300`.
- **Admission threshold (`adm`):** Optimal near **0.7** (`tempo_limite = 60`), while `0.8` (20,000) and `0.6` (50,000) failed to reach 1.0.
- **Initial copies (`k`) & length cap (`comp`):** Optimal `k` was strongly instance-dependent (`k=1` solved the base set in 8,000 while `k=5` failed at 90,000; an alternate set required `k=2` in 850 and failed at `k=1`). Restricting `comp = 2` prevented finding the exact solution reached at `comp = 3`.

## How to Run
1. Requires **Python `[3.10+]`** (standard library only: `random`, `copy`, `unittest`).
2. Run `[python src/simulador.py]` or `[python -m unittest ...]` to reproduce experiments.

## Collaboration
Group project (3 LMAC students). My contributions: `[list your specific modules/tests]`. *(Add teammates' names with permission.)*
