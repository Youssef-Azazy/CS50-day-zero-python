def is_criticality_balanced(temperature, neutrons_emitted):
    product_of_temperature_and_neutrons = temperature * neutrons_emitted 
    if temperature < 800 and neutrons_emitted > 500 and product_of_temperature_and_neutrons < 500000 :
        return True
    else:
        return False

def reactor_efficiency(voltage, current, theoretical_max_power):
    generated_power = voltage * current
    percentage_value = (generated_power/theoretical_max_power)*100
    if percentage_value >= 80:
        return "green"
    elif percentage_value >= 60:
        return "orange"
    elif percentage_value >= 30:
        return "red"
    else:
        return "black"


def fail_safe(temperature, neutrons_produced_per_second, threshold):
    percentage = temperature * neutrons_produced_per_second / threshold * 100
    if percentage < 90 :
        return "LOW"
    elif 110 > percentage > 90:
        return "NORMAL"
    else:
        return "DANGER"

print(is_criticality_balanced(750 , 600))
print(reactor_efficiency(200,50,15000))
print(fail_safe(temperature=1000, neutrons_produced_per_second=30, threshold=5000))