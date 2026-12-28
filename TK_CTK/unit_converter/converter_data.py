CONVERSION_DATA: dict[str, dict[str, float]] = {
    "length": {
        "meter": 1.0,
        "centimeter": 100.0,
        "millimeter": 1000.0,
        "feet": 3.28084,
        "inches": 39.3701,
    },
    "mass": {
        "kilogram": 1.0,
        "gram": 1000.0,
        "milligram": 1e6,
        "pounds": 2.20462,
        "ounces": 35.274,
    },
    "time": {
        "second": 1.0,
        "minutes": 1.0 / 60.0,
        "hours": 1.0 / 3600.0,
        "days": 1.0 / 86400.0,
    },
    "electric current": {
        "amperes": 1.0,
        "milliamperes": 1000.0,
        "microamperes": 1e6,
    },
    "amount of substance": {
        "moles": 1.0,
        "kilomoles": 0.001,
    },
    "luminous intensity": {
        "candelas": 1.0,
        "millicandelas": 1000.0,
    },
    "speed": {
        "meter per second": 1.0,
        "kilometer per hour": 3.6,
        "miles per hour": 2.23694,
    },
    "area": {
        "square meters": 1.0,
        "square kilometer": 1e-6,
        "square feet": 10.7639,
        "acres": 0.000247105,
        "hectares": 1e-4,
    },
    "volume": {
        "cubic meters": 1.0,
        "liters": 1000.0,
        "milliliters": 1e6,
        "cubic feet": 35.3147,
        "us gallons": 264.172,
    },
    "pressure": {
        "pascal": 1.0,
        "atmospheres": 9.86923e-6,
        "bars": 0.00001,
        "torr": 0.00750062,
    },
    "power": {
        "watts": 1.0,
        "kilowatts": 0.001,
        "horsepower": 0.00134102,
    },
    "frequency": {
        "hertz": 1.0,
        "kilohertz": 0.001,
        "megahertz": 1e-6,
    },
    "digital storage": {
        "bytes": 1.0,
        "kilobytes": 0.001,
        "megabytes": 1e-6,
        "gigabytes": 1e-9,
        "terabytes": 1e-12,
    },
    "energy": {
        "joules": 1.0,
        "kilojoules": 0.001,
        "calories": 1.0 / 4.184,
        "kilocalories": 1.0 / 4184.0,
    },
    "temperature": {
        "celsius": 1.0,
        "fahrenheit": 1.0,
        "kelvin": 1.0,
    },
}


def _convert_temperature(from_unit: str, to_unit: str, value: float) -> float:
    if from_unit == "celsius":
        celsius = value
    elif from_unit == "fahrenheit":
        celsius = (value - 32.0) * 5.0 / 9.0
    elif from_unit == "kelvin":
        celsius = value - 273.15
    else:
        raise ValueError("Invalid temperature unit.")

    if to_unit == "celsius":
        return celsius
    if to_unit == "fahrenheit":
        return (celsius * 9.0 / 5.0) + 32.0
    if to_unit == "kelvin":
        return celsius + 273.15
    raise ValueError("Invalid temperature unit.")


def convert_unit(category: str, from_unit: str, to_unit: str, value: float) -> float:
    units = CONVERSION_DATA.get(category)
    if not units or from_unit not in units or to_unit not in units:
        raise ValueError("Invalid unit selection.")

    if category == "temperature":
        return _convert_temperature(from_unit, to_unit, value)

    base_value = value / units[from_unit]
    return base_value * units[to_unit]
