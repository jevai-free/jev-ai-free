# jev-ai-free

Desktop launcher and typed decision client for **Jev AI** (TypeSafe System-1 calibrated decision engine) and **JEV-27B / JEV-27B-VL** (Apache-2.0 open-weights student model on a 27.8B backbone with **256K** context and **84.07%** average across six public decision benchmarks).

<p align="center">
<img width="400" height="400" alt="images1" src="https://github.com/user-attachments/assets/786dacc7-fff7-497c-a28b-ae6865b1b3d2" />
<img width="1609" height="977" alt="images2" src="https://github.com/user-attachments/assets/ad43b695-b797-469d-b706-d094beb0c2ba" />


## System-1 Typed Decision Primitives

| Primitive | Output Shape | Typical Use Case |
| --- | --- | --- |
| **Choice** | Calibrated enum probability distribution | Multi-way ticket & tool routing |
| **Score** | Bounded scalar confidence (`0.0 – 1.0`) | Reranking & quality gating |
| **Noul** | Binary calibrated yes/no probability | Policy guardrails & fast triage |

- **Low-Latency Routing:** `~140–400 ms` structured responses with zero prose overhead.
- **Open-Weights Self-Hosting:** Run `JEV-27B` locally via Ollama GGUF or INT4/INT8 vLLM containers.

<p align="center">
<img width="638" height="480" alt="images3" src="https://github.com/user-attachments/assets/a4bb9f6d-f7cc-4439-8de0-8016d12e9657" />
<img width="1028" height="579" alt="images4" src="https://github.com/user-attachments/assets/8bcab983-bab5-4963-a33c-1a62f6fae836" />


## Running the Decision Client (Python)

```bash
python -m jev_client.decide --mode noul --question "Requires schema migration?"
```

<p align="center">
<img width="734" height="418" alt="images5" src="https://github.com/user-attachments/assets/26c02a61-f123-41e8-bf3f-2dac969f7725" />
<img width="738" height="414" alt="images6" src="https://github.com/user-attachments/assets/d9c2142f-7655-483f-8380-805c48ecc6a6" />
<img width="596" height="335" alt="images7" src="https://github.com/user-attachments/assets/0449e611-deed-4796-9372-f9eb82b0a804" />
