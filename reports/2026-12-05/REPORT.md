# ZEUS — 2026-12-05 / 05-12-2026
## PT
Nova hipótese: partida a frio e orçamento parasita por canal. BQ25570: 600 mV para partida, 100 mV após partida, 488 nA típicos, 100 mA máximo de carga; não serve sozinho para painel solar de 1,76 W. AEM10941: referência publicada de partida a 380 mV e 3 µW. Separar caminho solar de alta potência e caminho indoor; bloquear retorno e medir fuga total. A 3,7 V, 488 nA equivalem a 1,806 µW; somando fuga assumida de 1 µA, total 5,506 µW antes de outros circuitos. Área para carga de 20 µW, 8 h, 9,4 µW/cm², eficiência .72 e regulador .9: 13,71 cm² com 8,7 µW parasitas; 12,29 cm² com 5,506 µW; 11,18 cm² com 3 µW (meta hipotética). TEG medido em estudo independente: 22,9 µW no braço, 1,43 µW/cm²; não extrapolar para mão. Testar partida sem bateria pré-carregada, curva I-V, 72 h sob carga, controles escuros, massa travada e instrumentação isolada. Rotação terrestre: controvérsia não resolvida; contribuição zero no orçamento. Nenhuma validação física ZEUS.
## EN
New hypothesis: cold start and per-channel parasitic budget. BQ25570 requires 600 mV cold start, operates down to 100 mV thereafter, typical 488 nA quiescent current and 100 mA maximum charging current. Use separate high-power solar path. AEM10941 reported cold start at 380 mV and 3 µW. At 3.7 V, 488 nA equals 1.806 µW; assumed 1 µA leakage raises subtotal to 5.506 µW before other circuits. For a 20 µW sensor, 8 h light, conditional 9.4 µW/cm², .72 charging and .9 regulation, required area is 13.71 cm² at 8.7 µW parasitics, 12.29 cm² at 5.506 µW, 11.18 cm² at hypothetical 3 µW. Independent arm TEG study measured 22.9 µW, 1.43 µW/cm²; not a hand measurement. Test cold start, I-V curves, 72 h loaded operation, dark and locked-mass controls, isolated instruments. Earth rotation remains disputed and excluded. No ZEUS hardware validation.
## Sources
- https://www.ti.com/product/BQ25570
- https://doi.org/10.1049/pel2.12542
- https://pubmed.ncbi.nlm.nih.gov/34892751/
- https://doi.org/10.1103/PhysRevResearch.7.013285
- https://doi.org/10.1103/6qlw-cjr2
- https://doi.org/10.1103/fwtw-h9xd
Historical assumptions: reports/2026-12-03; prior 9.4 µW/cm² is conditional, not verified anew.
