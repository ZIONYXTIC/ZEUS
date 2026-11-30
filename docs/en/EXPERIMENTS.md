# ZEUS — Falsifiable experimental protocol

## Safety and setup
Use isolated instrumentation; no ground/earth wire, hidden power connection or mains-field harvesting. Use protected energy storage, reverse-current blocking, fuses and thermal limits. Never connect untested circuitry directly to a smartphone internal battery. Test equipment must not inject energy into the device.

Measure synchronized load voltage and current: `E_Wh = sum(V_i * I_i * dt_seconds)/3600`. An open-circuit voltage is not an output-power measurement.

| ID | Position/condition | Essential control | Pass/fail observation |
|---|---|---|---|
| PV-01 | 80 cm² PV at 1000 W/m² | opaque cover, calibrated reference cell | I-V curve, Pmax, net Wh, temperature |
| PV-02 | LED at 50/200/1000 lux, known spectrum | darkness | actual load power and usable Wh |
| PV-03 | partial hand occlusion, pocket, shade | unobstructed cell | real optical loss |
| MO-01 | hand, walking, shaking | locked moving mass | load energy beyond control |
| MO-02 | vibrating / quiet desk | vibration source off | correlation with relative motion |
| MO-03 | suspended and stationary in darkness | locked mass, shielding | no sustained mechanical energy |
| TH-01 | skin contact; room at 25/28/30 °C | zero temperature gradient | output correlated with actual junction ΔT |
| AIR-01 | airflow from 0.2 to 5 m/s | still air | startup threshold and net electrical power |
| RF-01 | antenna/rectifier | RF matched termination and shield | net RF power beyond noise |
| GEO-01 | hollow and solid ferrites, varied orientation | thermal, blind, polarity controls | independent replication |
| ST-01 | battery/supercapacitor and cold start | disconnected reference | leakage and stored-energy accounting |
| SYS-01 | stand-alone sensor for 72h | no laboratory power | positive net Wh and useful work |
| USB-01 | 5 V USB-C electronic load | output disabled | real current, energy, compliance and temperature |

Report uncertainty, active area, light spectrum, acceleration, motion frequency, temperature gradient, energy accounting and independent controls. Reject any apparent energy surplus explained by galvanic corrosion, hidden capacitive coupling, RF induction, instrumentation injection or inadequate calibration.
