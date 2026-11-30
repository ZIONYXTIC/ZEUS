"""ZEUS-HYBRID: reproducible illustrative energy budget.

Scientific status: conditional models, not ZEUS measurements.
Copyright (c) ZIONYX Tecnologia.
"""
from __future__ import annotations

from dataclasses import dataclass, asdict
from math import pi
from typing import Dict, Any
import json


@dataclass(frozen=True)
class Params:
    area_cm2: float = 80.0
    solar_efficiency: float = 0.22
    mppt_efficiency: float = 0.80
    storage_charge_efficiency: float = 0.90
    storage_discharge_efficiency: float = 0.90
    usb_efficiency: float = 0.85
    thermal_conditioner_efficiency: float = 0.60
    standby_w: float = 5e-6
    leakage_a: float = 1e-6
    storage_voltage_v: float = 3.7
    battery_reference_wh: float = 15.0
    duration_h: float = 24.0


def solar_gross_w(irradiance_w_m2: float, params: Params, cover_fraction: float = 0.0) -> float:
    """Solar irradiation is in W/m2. Lux must never be passed here."""
    assert irradiance_w_m2 >= 0
    assert 0 <= cover_fraction <= 1
    return (params.area_cm2 / 10000.0) * irradiance_w_m2 * params.solar_efficiency * (1 - cover_fraction)


def indoor_gross_w(electrical_power_density_uw_cm2: float, params: Params, cover_fraction: float = 0.0) -> float:
    """Hypothetical/measured electrical density, NOT lux-to-watt conversion."""
    assert electrical_power_density_uw_cm2 >= 0
    assert 0 <= cover_fraction <= 1
    return params.area_cm2 * electrical_power_density_uw_cm2 * (1-cover_fraction) * 1e-6


def inertial_dc_w(mass_kg: float, relative_amplitude_m: float, f_hz: float,
                  electrical_damping_ns_m: float, dc_efficiency: float) -> Dict[str, float]:
    """Conditional on measured relative amplitude maintained by external forcing.

    This harmonic calculation excludes resonance response and collisions.
    """
    assert mass_kg > 0 and relative_amplitude_m >= 0 and f_hz >= 0
    assert electrical_damping_ns_m >= 0 and 0 <= dc_efficiency <= 1
    omega = 2 * pi * f_hz
    velocity_peak = omega * relative_amplitude_m
    mechanical = 0.5 * electrical_damping_ns_m * velocity_peak**2
    return {
        'power_dc_w': mechanical * dc_efficiency,
        'mechanical_damping_power_w': mechanical,
        'kinetic_peak_j': 0.5 * mass_kg * velocity_peak**2,
        'reaction_force_peak_n': mass_kg * omega**2 * relative_amplitude_m,
        'damping_energy_per_cycle_j': mechanical / f_hz if f_hz else 0,
    }


def airflow_gross_w(speed_m_s: float, aperture_m2: float = 0.0004,
                     air_density_kg_m3: float = 1.2, net_electrical_fraction: float = 0.1) -> float:
    assert speed_m_s >= 0 and aperture_m2 >= 0 and 0 <= net_electrical_fraction <= 1
    return 0.5 * air_density_kg_m3 * aperture_m2 * speed_m_s**3 * net_electrical_fraction


def energy_budget(params: Params, *, pv_gross_w: float = 0, pv_h: float = 0,
                  motion_dc_w: float = 0, motion_h: float = 0,
                  thermal_gross_w: float = 0, thermal_h: float = 0,
                  air_dc_w: float = 0, air_h: float = 0,
                  rf_dc_w: float = 0, rf_h: float = 0) -> Dict[str, float]:
    """Energy in Wh; all channel outputs require actual external energy.

    PV power is before MPPT. Motion/air/RF power is DC after its own
    conditioning, before charging. Thermal power is before its conditioner.
    """
    for w, h in ((pv_gross_w,pv_h),(motion_dc_w,motion_h),(thermal_gross_w,thermal_h),
                 (air_dc_w,air_h),(rf_dc_w,rf_h)):
        assert w >= 0 and 0 <= h <= params.duration_h
    charged = {
        'pv_wh': pv_gross_w * pv_h * params.mppt_efficiency * params.storage_charge_efficiency,
        'motion_wh': motion_dc_w * motion_h * params.storage_charge_efficiency,
        'thermal_wh': thermal_gross_w * thermal_h * params.thermal_conditioner_efficiency * params.storage_charge_efficiency,
        'air_wh': air_dc_w * air_h * params.storage_charge_efficiency,
        'rf_wh': rf_dc_w * rf_h * params.storage_charge_efficiency,
    }
    standby_wh = params.standby_w * params.duration_h
    leakage_wh = params.leakage_a * params.storage_voltage_v * params.duration_h
    net_wh = sum(charged.values()) - standby_wh - leakage_wh
    usb_wh = max(0.0, net_wh) * params.storage_discharge_efficiency * params.usb_efficiency
    return {
        **charged,
        'standby_loss_wh': standby_wh, 'leakage_loss_wh': leakage_wh,
        'stored_net_wh': net_wh, 'usb_available_wh': usb_wh,
        'battery_15wh_equivalent_pct': 100 * usb_wh / params.battery_reference_wh,
        'average_5v_usb_current_a_if_delivered_over_full_day': (usb_wh / params.duration_h) / 5.0,
    }


def standard_scenarios(params: Params | None = None) -> Dict[str, Dict[str, Any]]:
    p = params or Params()
    walking = inertial_dc_w(.010,.005,2,.020,.45)['power_dc_w']
    vibration = inertial_dc_w(.010,.0001,10,.020,.45)['power_dc_w']
    scenarios = {
        'sun_80cm2_1h': dict(pv_gross_w=solar_gross_w(1000,p),pv_h=1),
        'sun_80cm2_4h': dict(pv_gross_w=solar_gross_w(1000,p),pv_h=4),
        'shade_100w_m2_3h': dict(pv_gross_w=solar_gross_w(100,p),pv_h=3),
        'indoor_200lux_hyp_2uw_cm2_8h': dict(pv_gross_w=indoor_gross_w(2,p),pv_h=8),
        'indoor_200lux_hyp_17uw_cm2_8h': dict(pv_gross_w=indoor_gross_w(17,p),pv_h=8),
        'hand_75pct_obscured_indoor_8h': dict(pv_gross_w=indoor_gross_w(2,p,.75),pv_h=8),
        'pocket_walking_dark_2h': dict(motion_dc_w=walking,motion_h=2),
        'desk_vibration_dark_8h': dict(motion_dc_w=vibration,motion_h=8),
        'suspended_dark_still_24h': {},
        'thermal_skin_rest_hyp_8h': dict(thermal_gross_w=126e-6,thermal_h=8),
        'thermal_skin_walking_hyp_8h': dict(thermal_gross_w=367e-6,thermal_h=8),
        'airflow_2ms_hyp_4h': dict(air_dc_w=airflow_gross_w(2),air_h=4),
        'rf_1uw_hyp_24h': dict(rf_dc_w=1e-6,rf_h=24),
    }
    return {name:{'inputs':inputs,'results':energy_budget(p,**inputs)} for name,inputs in scenarios.items()}


def main() -> None:
    params = Params()
    print(json.dumps({'parameters':asdict(params),
                      'status':'SIMULATED ONLY; NÃO MEDIDO NO ZEUS',
                      'scenarios':standard_scenarios(params)},indent=2,ensure_ascii=False))


if __name__ == '__main__':
    main()
