# ZEUS — Energy Harvesting R&D / Pesquisa de Captação de Energia

[Português](#português) | [English](#english)

> **Research status / Estado da pesquisa:** Scientific modeling and source review only; ZEUS prototype power generation, 72-hour autonomy and phone charging are **not independently validated**. / Modelagem e revisão científica; potência, autonomia de 72 horas e recarga de telefone pelo protótipo ZEUS **ainda não foram validadas experimentalmente**.

## Português

Projeto de pesquisa da **ZIONYX Tecnologia** para investigar captação de energia ambiente em módulos portáteis **sem aterramento**, incluindo painel solar destacável, microgerador inercial, termoeletricidade e circuitos de gerenciamento de ultrabaixa potência.

- **ZEUS-HYBRID** — canais fotovoltaico e inercial separados, MPPT/retificação, armazenamento protegido, conversor e USB-C sob demanda.
- **ZEUS-SENSOR** — autonomia de sensores de baixíssimo consumo.
- **ZEUS-POWER** — recarga auxiliar de celular sob luz solar; não há recarga perpétua comprovada.
- **ZEUS-MOTION** — massa móvel, ressonância, vibrações, orientação e controles.
- **ZEUS-THERMAL** — gradiente real de temperatura e convecção.
- **ZEUS-GEO** — avaliação crítica de alegações sobre rotação terrestre, órbita, campos estáticos e patentes de Tesla.

**Galeria de imagens / Visual gallery:** [Arte original (prévia) e diagramas](assets/README.md) · [Simulador e testes](src/zeus/hybrid_model.py) · [Cenários](scenarios/energy_budget_2026_11_30.csv)

**Leia primeiro:** [Guia PT](docs/pt/GUIA.md) · [Protocolo experimental](docs/pt/EXPERIMENTOS.md) · [Evidências e referências](docs/pt/REFERENCIAS.md)

## English

ZIONYX Tecnologia research on portable **ungrounded** ambient-energy harvesting: detachable solar PV, relative-motion inertial harvesters, thermal gradients and ultra-low-power electronics.

- **ZEUS-HYBRID** — independent PV and motion conditioning, protected storage, on-demand USB-C.
- **ZEUS-SENSOR** — low-duty-cycle autonomous sensing when environmental energy is sufficient.
- **ZEUS-POWER** — solar-assisted phone charging; perpetual battery autonomy has not been demonstrated.
- **ZEUS-MOTION** — relative-mass movement, resonance and control experiments.
- **ZEUS-THERMAL** — heat-flow gradients and airflow.
- **ZEUS-GEO** — critical review of Earth rotation/orbit claims and Tesla patents.

**Visuals:** [Concept artwork preview and technical diagrams](assets/README.md). Full-resolution historical PNGs are preserved in the downloadable transfer archive, not all uploaded individually to GitHub.

**Start here:** [English guide](docs/en/GUIDE.md) · [Experimental protocol](docs/en/EXPERIMENTS.md) · [Evidence and references](docs/en/REFERENCES.md)

## Scientific boundaries / Limites científicos

**Available voltage does not establish available power.** Electrical energy must be measured as time-integrated voltage × current under actual load. No device can continuously recharge itself without sufficient energy from outside. Static fields or Earth's orbital speed are not, on their own, proof of extractable power.

**Tensão disponível não demonstra potência útil.** Energia deve ser medida pela integral de tensão × corrente sob carga. Não existe recarga contínua demonstrada sem fonte externa de energia. Campos estáticos ou velocidade orbital não demonstram, por si, geração elétrica extraível.

## Repository structure / Estrutura

- `docs/pt`, `docs/en`: bilingual project handbooks, experiments and science.
- `assets/diagrams`: bilingual, editable SVG diagrams.
- `src/zeus`, `scenarios`, `tests`: reproducible model starting point.
- `reports`: historical simulations (if/when mirrored), clearly marked *simulated*.
- `archive`: manifests of available historical files and preservation notes.

**Prior art:** [Tesla US685957A](https://patents.google.com/patent/US685957A/en), [US685958A](https://patents.google.com/patent/US685958A/en), [Chyba et al. (2025)](https://doi.org/10.1103/PhysRevResearch.7.013285), [Wijngaarden (2026)](https://doi.org/10.1103/6qlw-cjr2), [Chyba response (2026)](https://doi.org/10.1103/fwtw-h9xd).

**Public repository caution / Atenção sobre repositório público:** patent application drafts, personal details, unpublished confidential disclosures and licensing claims should not be posted without a deliberate intellectual-property review. / Minutas de patentes, dados pessoais e divulgações confidenciais exigem revisão antes da exposição pública.

© ZIONYX Tecnologia — documentation for research; no claim of granted patent or proven perpetual motion.
