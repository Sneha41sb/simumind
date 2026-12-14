
from dataclasses import dataclass


@dataclass
class ThermalInput:
    heat_load_w: float
    airflow_kg_s: float
    inlet_temp_c: float


@dataclass
class ThermalResult:
    inlet_temp_c: float
    outlet_temp_c: float
    temperature_rise_c: float
    heat_load_w: float


def simulate_thermal_system(data: ThermalInput) -> ThermalResult:

    cp_air = 1005.0  # J/(kg K)

    if data.heat_load_w < 0:
        raise ValueError("Heat load cannot be negative")

    if data.airflow_kg_s <= 0:
        raise ValueError("Airflow must be positive")

    if not -50 <= data.inlet_temp_c <= 100:
        raise ValueError("Inlet temperature is outside the model's supported range")

    temperature_rise = (
        data.heat_load_w /
        (data.airflow_kg_s * cp_air)
    )

    outlet_temp = data.inlet_temp_c + temperature_rise

    return ThermalResult(
        inlet_temp_c=data.inlet_temp_c,
        outlet_temp_c=outlet_temp,
        temperature_rise_c=temperature_rise,
        heat_load_w=data.heat_load_w
    )
