# Practical 18: Rule-based expert system for car fault diagnosis
RULES = [
    ({"engine_not_cranking", "lights_dim"}, "Battery is weak or dead"),
    ({"engine_not_cranking", "lights_ok"}, "Starter motor fault"),
    ({"engine_cranks", "no_start", "fuel_empty"}, "Out of fuel"),
    ({"engine_cranks", "no_start", "no_spark"}, "Spark plug / ignition fault"),
    ({"overheating", "coolant_low"}, "Coolant leak"),
    ({"brake_noise"}, "Brake pads worn out"),
]

def diagnose(symptoms):
    return [fault for cond, fault in RULES if cond <= symptoms]

cases = [{"engine_not_cranking", "lights_dim"},
         {"engine_cranks", "no_start", "no_spark"},
         {"overheating", "coolant_low", "brake_noise"},
         {"flat_tyre"}]
for c in cases:
    print(sorted(c), "->", diagnose(c) or "No rule matched, see a mechanic")
