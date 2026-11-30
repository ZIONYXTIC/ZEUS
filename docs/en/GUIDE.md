# ZEUS — Technical guide (English)

**Consolidated:** 2026-11-30 · **Organization:** ZIONYX Tecnologia
**Status:** research and simulation; no independently validated ZEUS physical prototype.

## 1. Objective and constraints
Study a portable module of approximately 150 × 75 × 15 mm, operating in the hand, on a desk or suspended, without electrical grounding or a hidden power supply. First target: low-duty-cycle sensing; stretch target: auxiliary charging of a phone with a reference 15 Wh battery.

## 2. ZEUS-HYBRID architecture
- **Solar PV:** 80 cm² useful area or detachable/foldable 160–240 cm² alternative; dedicated characterized MPPT.
- **Inertial channel:** spring-mounted moving mass; magnet/coil, piezoelectric or triboelectric transducer; independent rectifier/PMIC. Movement must be relative to the enclosure.
- **Thermal:** a thermoelectric generator requires heat flow and a temperature gradient **across its junctions**. Airflow may enhance cooling but is not a power source without energy input.
- **Air and RF:** exploratory, separate, never clandestine mains harvesting.
- **ZEUS-ADAPTIVE:** selective enabling of channels and ultra-low standby consumption.
- **ZEUS-STORAGE:** protected low-leakage battery or appropriately characterized capacitor, temperature monitor, reverse-current blocking, overcurrent protection; USB-C enabled only when sufficient energy is stored.

Never wire unlike harvesters directly in parallel. **A measured voltage does not establish usable power**; even regulated 5 V does not guarantee that a phone will accept charging current. Validate the USB-C interface safely.

## 3. Reproducible energy accounting
```
PV_gross_W = irradiance_W_m2 * panel_area_m2 * PV_efficiency
Inertial_DC_W = 0.5 * electrical_damping * (2*pi*frequency*relative_amplitude)^2 * transducer_efficiency
Stored_Wh = sum(harvested_W * hours * conversion_efficiency * charge_efficiency)
            - standby_W*24h - storage_V*leakage_A*24h
USB_Wh = max(0, Stored_Wh) * discharge_efficiency * USB_efficiency
I_USB_avg = P_USB/5V
```
Illustrative assumptions: 80 cm² = 0.008 m²; 1,000 W/m² sun; 22% PV efficiency, 80% MPPT, 90% charging, 90% discharge, 85% USB; 5 µW standby and 1 µA leakage at 3.7 V. One hour of standard sunlight yields about **0.969 Wh** of potential USB output, or **6.46% energy equivalent** of 15 Wh before internal phone losses; not a physical measurement.

**200 lux:** lux cannot be converted to W/m² without the spectrum. A hypothetical 2 µW/cm² indoor PV output over 80 cm² for eight hours gives about **0.545 mWh** potential USB energy after continuous 24-hour overhead and leakage. Validate real cell I-V curves at the actual spectrum.

## 4. ZEUS-MOTION
The base-excited model is `m x'' + c x' + k x = -m y''`. With mass 10 g, relative amplitude ±5 mm, excitation 4 Hz, electrical damping 0.020 N·s/m and assumed 45% conversion, conditional DC power is approximately **71.1 µW**, peak kinetic energy 79 µJ, peak reaction force 31.6 mN. The displacement must be experimentally observed. Resonance can increase response but stroke, collisions and mechanical damping limit it.

A precision **gyroscope detects** Earth rotation; it does not generate the reported electrical output. Its own consumption belongs in the energy budget.

## 5. Earth motion and Tesla
Earth rotation (~7.292×10⁻⁵ rad/s) and average orbital speed (~29.8 km/s) do not by themselves imply extractable electrical power for a co-moving device. Chyba et al.'s 2025 ferrite observation is disputed by Wijngaarden's June 2026 critique and the authors' reply; sub-picowatt levels do not support phone charging. Assign zero geophysical contribution in product projections pending independent replication.

Tesla's US685957A/US685958A describe harvesting *external radiation*; US645576A describes energy *transmission* from a source. None establishes limitless free energy.

## 6. Tests and priorities
Use a detachable solar module to keep the phone out of heat; quantify shadows from hands and pockets. Test solar, indoor light, motion, thermal gradients, leakage and actual USB power. Measure simultaneously V and I **under load**, integrate over time and compare against motion-locked, dark, RF-shielded and thermally equilibrated controls. Do not assume continuous recharge.

See [experiments](EXPERIMENTS.md), [references](REFERENCES.md), [research chronology](HISTORY.md), and [Python model](../../src/zeus/hybrid_model.py).
