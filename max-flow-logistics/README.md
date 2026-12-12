# Maximum Flow in a Distribution Network

How many pallets can a two-warehouse network deliver per hour, and does expanding one destination increase throughput?

**[Watch the 90-second German demo (MP4)](max-flow-demo-de.mp4).** On-screen captions explain the original fictional example; no audio or seminar slides.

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

**Background:** Inspired by Maximilian Koch’s Management Science seminar topic. Standalone demo with Codex assistance, not the seminar submission. Reference: Korte and Vygen, *Kombinatorische Optimierung*, 2nd German ed., 2012, §§ 8.1 and 8.3, DOI 10.1007/978-3-642-25401-7.
