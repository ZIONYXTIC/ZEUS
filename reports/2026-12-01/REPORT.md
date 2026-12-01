# ZEUS — 2026-12-01 / Daily research

## PT
Nova análise: limiar de autonomia de sensor de 20 µW, com 8 h de luz e 80 cm²: (20e-6*24 + 0.0002088)/(80*8*.72)*1e6 = 1.495 µW/cm² no ponto de máxima potência, antes de perdas adicionais do regulador do sensor. A 2 µW/cm², saldo armazenado de 0.7128 mWh/dia; a carga de 20 µW consome 0.48 mWh/dia. A 75% de sombra, saldo 0.0216 mWh/dia, insuficiente. Painel destacável de 240 cm² triplica a potência solar nominal. Não é validação física.

## EN
New analysis: a 20 µW average sensor requires 1.495 µW/cm² electrical MPP density with 8 h light, 80 cm² and baseline losses, before additional sensor regulation losses. At 2 µW/cm², net stored energy is 0.7128 mWh/day; sensor demand is 0.48 mWh/day. With 75% occlusion, only 0.0216 mWh/day remains. A detachable 240 cm² panel triples nominal solar power. No hardware validation.

## Reproducible results / Resultados
```json
{
  "rows": [
    {
      "name": "sun",
      "p": 1.76,
      "net": 1.2669911999999999,
      "usb": 0.969248268,
      "peak_equivalent_a": 0.1938816
    },
    {
      "name": "shade",
      "p": 0.176,
      "net": 0.3799512,
      "usb": 0.290662668,
      "peak_equivalent_a": 0.01938816
    },
    {
      "name": "indoor",
      "p": 0.00015999999999999999,
      "net": 0.0007127999999999999,
      "usb": 0.000545292,
      "peak_equivalent_a": 0.0000176256
    },
    {
      "name": "indoor_optimized",
      "p": 0.0013599999999999999,
      "net": 0.007624799999999999,
      "usb": 0.005832972,
      "peak_equivalent_a": 0.0001498176
    },
    {
      "name": "hand_covered",
      "p": 0.000039999999999999996,
      "net": 0.000021599999999999983,
      "usb": 0.000016523999999999986,
      "peak_equivalent_a": 0.0000044064
    },
    {
      "name": "foldable_sun",
      "p": 5.279999999999999,
      "net": 3.8013911999999994,
      "usb": 2.9080642679999995,
      "peak_equivalent_a": 0.5816447999999999
    },
    {
      "name": "dark",
      "p": 0,
      "net": -0.00020879999999999998,
      "usb": 0,
      "peak_equivalent_a": 0
    }
  ],
  "motion": [
    {
      "name": "walk",
      "f": 2,
      "x": 0.005,
      "h": 2,
      "p": 0.00001776528792196085,
      "kinetic_j": 0.00001973920880217872,
      "force_n": 0.007895683520871487,
      "net": -0.00017682248174047044
    },
    {
      "name": "shake",
      "f": 4,
      "x": 0.005,
      "h": 0.25,
      "p": 0.0000710611516878434,
      "kinetic_j": 0.00007895683520871489,
      "force_n": 0.03158273408348595,
      "net": -0.00019281124087023522
    },
    {
      "name": "desk",
      "f": 10,
      "x": 0.0001,
      "h": 8,
      "p": 1.7765287921960848e-7,
      "kinetic_j": 1.973920880217872e-7,
      "force_n": 0.0039478417604357436,
      "net": -0.0002075208992696188
    },
    {
      "name": "still",
      "f": 0,
      "x": 0,
      "h": 24,
      "p": 0,
      "kinetic_j": 0,
      "force_n": 0,
      "net": -0.00020879999999999998
    }
  ]
}
```

Assumptions: PV MPPT 80%, charge 90%, discharge 90%, USB 85%, standby 5 µW, leakage 1 µA at 3.7 V. Motion mass 10 g, electrical damping 0.02 Ns/m, conversion 45%; amplitude is assumed relative displacement, not base displacement. No geophysical contribution. USB current is energy-path equivalent, not guaranteed negotiated output.

## Evidence / Evidências
- Chyba et al. 2025 https://doi.org/10.1103/PhysRevResearch.7.013285
- Wijngaarden critique and authors' reply, both 2026-06-02: https://doi.org/10.1103/6qlw-cjr2 and https://doi.org/10.1103/fwtw-h9xd — disputed sub-pW result; even 1 pW gives only 24 pWh/day.
- Indoor commercial PV study https://doi.org/10.1002/ese3.110 — spectrum and actual irradiance matter; assumed densities not validated for ZEUS.

## Next experiment / Próximo ensaio
Isolated 80 cm² PV, separate motion rectifier, protected storage, 20 µW average electronic load, 72 h with 8 h/day at 200 lux. Measure I-V, storage energy and dark control. Repeat with 75% occlusion, locked mass and no instrument power injection. No direct phone battery connection. / Ensaio isolado, carga média de 20 µW, 72 h, controles de sombra, massa travada e escuro; medir energia sob carga.
