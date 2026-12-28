measured_voltage = 12.0
print(measured_voltage)
target_voltage = 12.0
print(target_voltage)
voltage_diff = measured_voltage - target_voltage
print("voltage difference" , voltage_diff , "V")
if target_voltage > measured_voltage :
     print("voltage below target") 
else:
     print("voltage at or above target")
measured_weight = 24.5
print(measured_weight , "kg")
max_weight = 25.0
print(max_weight , "kg")
weight_diff = measured_weight - max_weight
print("weight difference" , weight_diff , "kg")
if measured_weight > max_weight :
     print("Overload warning")
else: 
     print("Weight within limit")
