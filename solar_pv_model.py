print("Solar PV Carbon Footprint Model")

emission = float(input("Total emissions (g CO2e): "))
energy = float(input("Lifetime energy (kWh): "))

if energy > 0:
    result = emission / energy
    print("Carbon Footprint:", result, "g CO2e/kWh")
else:
    print("Invalid energy")
