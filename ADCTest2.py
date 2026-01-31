import sys
sys.path.append("/home/leonardo-lpz-p/High-Precision-AD-DA-Board/RaspberryPI/AD-DA/python")
import time

from ADS1256 import ADS1256 
import time 

adc = ADS1256() #Creando objeto de clas ADS1256

adc.ADS1256_init() #inicializamos el ADC

print("Leyendo canal AN0... teclee Ctrl+C para salir")

adc.ADS1256_SetChannal(0)
time.sleep(0.1)

try:
	while True:
		rawValue = adc.ADS1256_Read_ADC_Data() # Leemos el canal 0
		print("En el Canal 0 el ADC lee:", rawValue)
		time.sleep(0.2)
except KeyboardInterrupt:
	print("\nFinalizado")

