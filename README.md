# Temperature Unit Converter

A minimal CLI tool that converts temperatures between **Celsius**, **Fahrenheit**, and **Kelvin**.

## Requirements

Python 3.10+ (uses the `|` union syntax in type hints). No third-party packages required.

## Usage

```
python temp_unit_converter.py <value> <from> <to> [--precision N]
```

| Argument | Values | Description |
|---|---|---|
| `value` | any number | Temperature to convert |
| `from` | `c` / `f` / `k` | Source unit |
| `to` | `c` / `f` / `k` | Target unit |
| `--precision N` | integer (default `2`) | Decimal places in output |

## Examples

```bash
# Boiling point of water
python temp_unit_converter.py 100 c f
# 100 °C = 212.00 °F

# Freezing point
python temp_unit_converter.py 32 f c
# 32 °F = 0.00 °C

# Absolute zero in Celsius
python temp_unit_converter.py 0 k c
# 0 K = -273.15 °C

# Negative values
python temp_unit_converter.py -40 c f
# -40 °C = -40.00 °F

# Higher precision
python temp_unit_converter.py 98.6 f c --precision 4
# 98.6 °F = 37.0000 °C
```

## Error handling

The tool rejects values below absolute zero and unknown unit codes, printing a clear error message.

```bash
python temp_unit_converter.py -300 c f
# error: -300 °C is below absolute zero (-273.15 °C for Celsius)
```

## Supported conversions

| From \ To | Celsius | Fahrenheit | Kelvin |
|---|---|---|---|
| Celsius | — | `°C × 9/5 + 32` | `°C + 273.15` |
| Fahrenheit | `(°F − 32) × 5/9` | — | `→ °C + 273.15` |
| Kelvin | `K − 273.15` | `→ °C × 9/5 + 32` | — |
