import sys 
sys.path.append("/home/leonardo-lpz-p/High-Precision-AD-DA-Board/RaspberryPI/AD-DA/python")
import time

from ADS1256 import ADS1256 
import time 

#------Configuracion-----

CHANNEL = 0
VREF = 2.5 #Referencia real del ADC
V_ARTIFICIAL33 = 3.3 #referencia artificial 3.3 V
V_ARTIFICIAL5 = 5 #referencia articifial 5 V
FULL_SCALE =  8388607 # 2^(23) teórico

adc = ADS1256() #Creando objeto de clase ADS1256
adc.ADS1256_init() #inicializamos el ADC
adc.ADS1256_SetChannal(CHANNEL)
time.sleep(0.1)

print("Leyendo canal AD0... teclee Ctrl+C para salir")
print(" Raw_ADC | V_real(V) | V_artificial (V)")
print("\n")

try:
	while True:
		rawValue = adc.ADS1256_Read_ADC_Data() # Leemos el canal 0
		v_real = rawValue * VREF / FULL_SCALE 
		v_artificial3 = rawValue * V_ARTIFICIAL33 / FULL_SCALE
		v_artificial5 = rawValue * V_ARTIFICIAL5 / FULL_SCALE
		print(f"{rawValue:8d} | {v_real:9.4f} | {v_artificial3:13.4f} | {v_artificial5:13.4f}")
		time.sleep(0.3)
except KeyboardInterrupt:
	print("\nFinalizado")
