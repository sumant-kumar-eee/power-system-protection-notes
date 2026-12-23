# Power System Protection Notes

Study and field notes on power system protection by **Sumant Kumar**, Electrical Engineer, covering the protection schemes used in substations and distribution systems, plus a Python relay setting calculator.

## Why Protection Matters

Faults (short circuits, earth faults, overloads) can destroy equipment, start fires, and black out large areas. A protection system detects the fault and isolates only the faulty part, as fast as possible, while keeping the healthy network running. Good protection is **selective** (trips only the faulty section), **sensitive** (detects even small fault currents), **fast**, and **reliable**.

## 1. Overcurrent Protection (50/51)

- Relay operates when current exceeds a set pickup value.
- **Instantaneous (50):** no intentional delay, used for close-in high-current faults.
- **Time-delayed (51):** inverse-time characteristic — higher fault current trips faster (IDMT curves: standard inverse, very inverse, extremely inverse).
- Pickup is typically set at 125-150% of full-load current.
- Time grading between downstream and upstream relays (grading margin about 0.3-0.4 s) ensures selectivity.

## 2. Earth Fault Protection (50N/51N, 64)

- Detects current leaking to earth using the residual connection of three CTs or a core-balance CT (CBCT).
- Sensitive earth fault settings (for example 10-20% of CT rating) are used where fault current is limited by neutral earthing resistance.
- Restricted earth fault (REF, 64) protects a specific zone such as a transformer winding.

## 3. Differential Protection (87)

- Compares current entering and leaving a protected zone (transformer, busbar, generator).
- Any difference above the bias characteristic indicates an internal fault — trips instantly.
- Percentage bias prevents maloperation during external faults and CT saturation.
- Transformer differential must handle inrush current (2nd harmonic restraint) and vector group / tap changer compensation.

## 4. Distance Protection (21)

- Used on transmission lines; measures impedance (V/I) to the fault.
- Zone 1: about 80% of line, instantaneous. Zone 2: about 120%, delayed about 0.3-0.4 s. Zone 3: remote backup, longer delay.
- Mho / quadrilateral characteristics on the R-X diagram.

## 5. Transformer Protection

| Protection | Purpose |
|---|---|
| Buchholz relay (63) | Gas accumulation and oil surge from internal faults |
| Oil/winding temperature (49) | Overheating alarm and trip |
| Pressure relief device | Tank pressure rise |
| Differential (87T) | Internal winding faults |
| REF (64) | Earth faults inside the zone |
| Overcurrent + earth fault (51/51N) | Backup protection |

## 6. CT and PT Basics

- **CT (current transformer):** steps down current for relays/meters (for example 400/1 A or 400/5 A). Protection CTs are class 5P/10P with an accuracy limit factor; metering CTs are class 0.2/0.5. Never open-circuit a CT secondary — dangerous high voltage appears.
- **PT/VT (potential transformer):** steps down voltage (for example 11 kV / 110 V) for protection and metering.
- Knee-point voltage matters for differential and REF stability.

## 7. Relay Setting and Coordination Basics

1. Calculate full-load current and maximum/minimum fault currents at each location.
2. Set pickup above maximum load (with margin) but below minimum fault current.
3. Choose curve and time multiplier setting (TMS) so downstream devices trip first.
4. Verify grading margin at maximum fault current.
5. Record approved settings; never change settings without authorisation and documentation.

## Included Tool

`relay_setting_calculator.py` — calculates relay pickup current, plug setting multiplier (PSM), and IDMT operating time (IEC standard inverse curve) for a given fault current.

```bash
python relay_setting_calculator.py
```

## About the Author

**Sumant Kumar** — Electrical Engineer, Bihar, India, working in electrical maintenance and facility operations with substation exposure. See also my [Substation Maintenance Checklist](https://github.com/sumant-kumar-eee/substation-maintenance-checklist) and [Electrical Maintenance Toolkit](https://github.com/sumant-kumar-eee/electrical-maintenance-toolkit).

- GitHub: https://github.com/sumant-kumar-eee
- LinkedIn: https://www.linkedin.com/in/sumant-kumar-8698633a0/

## License

Open source under the [MIT License](LICENSE). Corrections and additions from protection engineers are welcome.
