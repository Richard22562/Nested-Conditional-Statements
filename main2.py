Electricity_Used=float(input("Enter amount of electricity used:"))

if Electricity_Used<50:
    amount=Electricity_Used*2.60
    surcharge=25
elif Electricity_Used<=100:
    amount=130+((Electricity_Used-50)*3.25)
    surcharge=35
elif Electricity_Used<=200:
    amount=130+162.50+((Electricity_Used-100)*5.26)
    surcharge=45
else:
    amount=130+162.526+((Electricity_Used-200)*8.45)
    surcharge=75

total_amount=amount+surcharge
print(f"Electricity bill equals to ${total_amount}")