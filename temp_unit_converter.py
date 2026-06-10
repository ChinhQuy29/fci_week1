import argparse

# Temperature Unit Converter
def celcius_to_fahrenheit(value: float) -> float:
    return value * 9 / 5 + 32

def celcius_to_kelvin(value: float) -> float:
    return value + 273.15

def fahrenheit_to_celcius(value: float) -> float:
    return (value - 32) * 5 / 9

def fahrenheit_to_kelvin(value: float) -> float:
    return fahrenheit_to_celcius(value) + 273.15

def kelvin_to_celcius(value: float) -> float:
    return value - 273.15

def kelvin_to_fahrenheit(value: float) -> float:
    return kelvin_to_celcius(value) * 9 / 5 + 32

# Dictionaries for unit symbols and absolute zero values
ABSOLUTE_ZERO: dict[str, float] = {
    "c": -273.15,
    "f": -459.67,
    "k": 0.0,
}

# Validation function to ensure temperature is above absolute zero
def validate_temperature(value: float, unit: str) -> None:
    if value < ABSOLUTE_ZERO[unit]:
        raise ValueError(f"Temperature in {unit.upper()} cannot be below absolute zero.")

# Conversion function that uses the appropriate conversion based on input and output units    
def convert(value: float, from_unit: str, to_unit: str) -> float:
    validate_temperature(value, from_unit)
    
    if from_unit == to_unit:
        return value  # No conversion needed
    
    if from_unit == "c" and to_unit == "f":
        return celcius_to_fahrenheit(value)
    elif from_unit == "c" and to_unit == "k":
        return celcius_to_kelvin(value)
    elif from_unit == "f" and to_unit == "c":
        return fahrenheit_to_celcius(value)
    elif from_unit == "f" and to_unit == "k":
        return fahrenheit_to_kelvin(value)
    elif from_unit == "k" and to_unit == "c":
        return kelvin_to_celcius(value)
    elif from_unit == "k" and to_unit == "f":
        return kelvin_to_fahrenheit(value)
    else:
        raise ValueError(f"Unsupported conversion from {from_unit} to {to_unit}.")

# Command-line interface using argparse 
def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Temperature Unit Converter")
    parser.add_argument("value", type=float, help="Temperature value to convert")
    parser.add_argument("from_unit", choices=["c", "f", "k"], help="Unit to convert from (c, f, k)")
    parser.add_argument("to_unit", choices=["c", "f", "k"], help="Unit to convert to (c, f, k)")
    parser.add_argument("--precision", type=int, default=2, help="Number of decimal places in the output")
    return parser

# Main function to execute the conversion based on command-line arguments
def main():
    parser = build_parser()
    args = parser.parse_args()

    try: 
        result = convert(args.value, args.from_unit, args.to_unit)
        print(f"{args.value} {args.from_unit.upper()} is {result:.{args.precision}f} {args.to_unit.upper()}")
    except ValueError as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()