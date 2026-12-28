
def calculate_electrical_power(voltage, current):
    return voltage * current


def calculate_mechanical_output_power(input_power, efficiency):
    return input_power * efficiency


def main():
    voltage = 220
    current = 10

    power = calculate_electrical_power(voltage, current)

    print(f"Electrical input power: {power} W")

    efficiency = 0.85

    output_power = calculate_mechanical_output_power(
        power, efficiency
    )

    print(f"Mechanical output power: {output_power} W")


if __name__ == "__main__":
    main()


# Practice: learning how to stage individual files in Git.

# Feature branch practice: testing independent development.

# GitHub practice: learning how to pull remote changes.

# Local practice: creating a commit independently.

# Practising GitHub Pull Requests

# Testing GitHub branch protection.

# Testing enforced branch protection.
