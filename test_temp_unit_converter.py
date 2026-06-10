"""Pytest suite for temp_unit_converter.py."""

import pytest
from unittest.mock import patch
from temp_unit_converter import (
    celcius_to_fahrenheit,
    celcius_to_kelvin,
    fahrenheit_to_celcius,
    fahrenheit_to_kelvin,
    kelvin_to_celcius,
    kelvin_to_fahrenheit,
    validate_temperature,
    convert,
    build_parser,
    main,
)


# Conversion function tests
class TestCelciusToFahrenheit:
    def test_boiling_point(self):
        assert celcius_to_fahrenheit(100) == pytest.approx(212.0)

    def test_freezing_point(self):
        assert celcius_to_fahrenheit(0) == pytest.approx(32.0)

    def test_negative_40(self):
        assert celcius_to_fahrenheit(-40) == pytest.approx(-40.0)

    def test_body_temp(self):
        assert celcius_to_fahrenheit(37) == pytest.approx(98.6, rel=1e-4)


class TestCelciusToKelvin:
    def test_zero(self):
        assert celcius_to_kelvin(0) == pytest.approx(273.15)

    def test_boiling(self):
        assert celcius_to_kelvin(100) == pytest.approx(373.15)

    def test_absolute_zero(self):
        assert celcius_to_kelvin(-273.15) == pytest.approx(0.0, abs=1e-9)


class TestFahrenheitToCelcius:
    def test_boiling(self):
        assert fahrenheit_to_celcius(212) == pytest.approx(100.0)

    def test_freezing(self):
        assert fahrenheit_to_celcius(32) == pytest.approx(0.0)

    def test_negative_40(self):
        assert fahrenheit_to_celcius(-40) == pytest.approx(-40.0)


class TestFahrenheitToKelvin:
    def test_freezing(self):
        assert fahrenheit_to_kelvin(32) == pytest.approx(273.15)

    def test_boiling(self):
        assert fahrenheit_to_kelvin(212) == pytest.approx(373.15)

    def test_absolute_zero(self):
        assert fahrenheit_to_kelvin(-459.67) == pytest.approx(0.0, abs=1e-3)


class TestKelvinToCelcius:
    def test_zero_kelvin(self):
        assert kelvin_to_celcius(0) == pytest.approx(-273.15)

    def test_boiling(self):
        assert kelvin_to_celcius(373.15) == pytest.approx(100.0)


class TestKelvinToFahrenheit:
    def test_freezing(self):
        assert kelvin_to_fahrenheit(273.15) == pytest.approx(32.0, abs=1e-3)

    def test_boiling(self):
        assert kelvin_to_fahrenheit(373.15) == pytest.approx(212.0, abs=1e-3)


# Validation function tests
class TestValidateTemperature:
    def test_valid_celsius(self):
        validate_temperature(0, "c")

    def test_valid_fahrenheit(self):
        validate_temperature(32, "f")

    def test_valid_kelvin(self):
        validate_temperature(0, "k")

    def test_below_absolute_zero_celsius(self):
        with pytest.raises(ValueError, match="below absolute zero"):
            validate_temperature(-300, "c")

    def test_below_absolute_zero_fahrenheit(self):
        with pytest.raises(ValueError, match="below absolute zero"):
            validate_temperature(-500, "f")

    def test_below_absolute_zero_kelvin(self):
        with pytest.raises(ValueError, match="below absolute zero"):
            validate_temperature(-1, "k")

    def test_exactly_at_absolute_zero_celsius(self):
        validate_temperature(-273.15, "c")

    def test_exactly_at_absolute_zero_kelvin(self):
        validate_temperature(0.0, "k")


# Convert function tests
class TestConvert:
    def test_c_to_f(self):
        assert convert(100, "c", "f") == pytest.approx(212.0)

    def test_c_to_k(self):
        assert convert(0, "c", "k") == pytest.approx(273.15)

    def test_f_to_c(self):
        assert convert(32, "f", "c") == pytest.approx(0.0)

    def test_f_to_k(self):
        assert convert(32, "f", "k") == pytest.approx(273.15)

    def test_k_to_c(self):
        assert convert(273.15, "k", "c") == pytest.approx(0.0, abs=1e-9)

    def test_k_to_f(self):
        assert convert(273.15, "k", "f") == pytest.approx(32.0, abs=1e-3)

    def test_same_unit_c(self):
        assert convert(42, "c", "c") == 42

    def test_same_unit_f(self):
        assert convert(42, "f", "f") == 42

    def test_same_unit_k(self):
        assert convert(42, "k", "k") == 42

    def test_unsupported_to_unit_raises(self):
        with pytest.raises(ValueError, match="Unsupported conversion"):
            convert(100, "c", "x")

    def test_below_absolute_zero_raises(self):
        with pytest.raises(ValueError, match="below absolute zero"):
            convert(-300, "c", "f")


# Build parser tests
class TestBuildParser:
    def test_returns_parser(self):
        import argparse
        assert isinstance(build_parser(), argparse.ArgumentParser)

    def test_parse_basic_args(self):
        parser = build_parser()
        args = parser.parse_args(["100", "c", "f"])
        assert args.value == 100.0
        assert args.from_unit == "c"
        assert args.to_unit == "f"
        assert args.precision == 2

    def test_parse_precision_flag(self):
        parser = build_parser()
        args = parser.parse_args(["100", "c", "f", "--precision", "4"])
        assert args.precision == 4

    def test_invalid_unit_choice_exits(self):
        parser = build_parser()
        with pytest.raises(SystemExit):
            parser.parse_args(["100", "x", "f"])


# Main function tests
class TestMain:
    def test_basic_conversion_output(self, capsys):
        with patch("sys.argv", ["prog", "100", "c", "f"]):
            main()
        out = capsys.readouterr().out
        assert "212.00" in out

    def test_precision_flag(self, capsys):
        with patch("sys.argv", ["prog", "100", "c", "f", "--precision", "4"]):
            main()
        out = capsys.readouterr().out
        assert "212.0000" in out

    def test_same_unit_passthrough(self, capsys):
        with patch("sys.argv", ["prog", "25", "c", "c"]):
            main()
        out = capsys.readouterr().out
        assert "25" in out

    def test_below_absolute_zero_prints_error(self, capsys):
        with patch("sys.argv", ["prog", "-300", "c", "f"]):
            main()
        out = capsys.readouterr().out
        assert "Error" in out

    def test_kelvin_to_celsius_output(self, capsys):
        with patch("sys.argv", ["prog", "0", "k", "c"]):
            main()
        out = capsys.readouterr().out
        assert "-273.15" in out
