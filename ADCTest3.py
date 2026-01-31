import sys 
sys.path.append("/home/leonardo-lpz-p/High-Precision-AD-DA-Board/RaspberryPI/AD-DA/python")
import time

from ADS1256 import ADS1256 
import time 

#------Configuracion-----

VREF = 2.5 #Referencia real del ADC
FULL_SCALE =  8388607 # 2^(23)

adc = ADS1256() #Creando objeto de clas ADS1256
adc.ADS1256_init() #inicializamos el ADC
adc.ADS1256_SetChannal(7)
time.sleep(0.1)

print("Leyendo canal AIN0... teclee Ctrl+C para salir")

try:
	while True:
		rawValue = adc.ADS1256_GetChannalValue(7) # Leemos el canal 0
		voltage = rawValue * VREF / (FULL_SCALE*PGA)
		print(f"En el Canal 0 el ADC lee: {voltage:.6f}")
		time.sleep(0.2)
except KeyboardInterrupt:
	print("\nFinalizado")
