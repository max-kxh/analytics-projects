# Maximum Flow in a Distribution Network

How many pallets can a two-warehouse network deliver per hour, and does expanding one destination increase throughput?

Edmonds–Karp finds shortest augmenting paths by breadth-first search in the residual network. Reverse arcs let the algorithm undo earlier routing choices. Once the sink is unreachable, the vertices still reachable from the source define one minimum cut. A test includes a case where a reverse arc is essential.

```mermaid
flowchart LR
    S[Source] -->|8| A[Warehouse A]
    S -->|6| B[Warehouse B]
    A -->|6| N[North]
    A -->|4| H[South]
    B -->|3| N
    B -->|3| H
    N -->|7| T[Sink]
    H -->|5| T
```

In the baseline, the two destination-to-sink arcs form a cut of capacity 12. Increasing the South limit from 5 to 8 raises throughput from **12 to 14 pallets/hour**, not 15: the warehouse supply is now capped at 14. This is a fixed-capacity model, not an operating forecast or a cost optimization.

Run inside this directory (Python 3, standard library only):

```sh
python3 max_flow.py
python3 -m unittest -v
```

**Origin and contribution:** This standalone portfolio demo builds on Maximilian Koch's maximum-flow seminar topic in Management Science. The fictional scenario, implementation, tests and documentation were created with Codex assistance. It is not the seminar submission and does not include shared slides, teaching material or a collaborator's work. Background: Korte and Vygen, *Kombinatorische Optimierung*, 2nd German ed., 2012, §§ 8.1 and 8.3, DOI 10.1007/978-3-642-25401-7.
