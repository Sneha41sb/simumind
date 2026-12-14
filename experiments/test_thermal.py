
from backend.simulation.thermal_model import (
    ThermalInput,
    simulate_thermal_system
)

data = ThermalInput(
    heat_load_w=6000,
    airflow_kg_s=1.5,
    inlet_temp_c=22
)

result = simulate_thermal_system(data)

print("Inlet temperature:", result.inlet_temp_c, "°C")
print("Outlet temperature:", round(result.outlet_temp_c, 2), "°C")
print("Temperature rise:", round(result.temperature_rise_c, 2), "°C")
