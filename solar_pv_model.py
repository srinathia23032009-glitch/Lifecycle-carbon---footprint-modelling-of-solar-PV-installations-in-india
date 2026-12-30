print("Solar PV Lifecycle Carbon Footprint Model")
print("----------------------------------------")

# Lifecycle emissions in grams of CO2 equivalent
manufacturing = float(input("Manufacturing emissions: "))
transport = float(input("Transportation emissions: "))
installation = float(input("Installation emissions: "))
operation = float(input("Operation emissions: "))
disposal = float(input("End-of-life emissions: "))

# Solar PV system details
capacity = float(input("System capacity (kW): "))
yield_per_kw = float(input("Annual yield (kWh per kW): "))
lifetime = float(input("System lifetime (years): "))

# Calculate total lifecycle emissions
total = (manufacturing + transport + installation
         + operation + disposal)

# Calculate lifetime electricity generation
energy = capacity * yield_per_kw * lifetime

# Display results
if energy > 0 and total >= 0:
    footprint = total / energy

    print("\n--- Project Results ---")
    print("Total emissions:", total, "g CO2e")
    print("Lifetime energy:", energy, "kWh")
    print("Carbon footprint:", round(footprint, 2),
          "g CO2e/kWh")
else:
    print("Please check the input values.")