import sys
import time
sys.path.append("/home/leonardo-lpz-p/High-Precision-AD-DA-Board/RaspberryPI/AD-DA/python")
import time

from ADS1256 import ADS1256 

#------Configuracion-----

CO_WE_CHANNEL = 0
CO_AE_CHANNEL = 1 #} CO-B4

NO2_WE_CHANNEL = 2
NO2_AE_CHANNEL = 3 #} NO-B43F

VREF_5 = 5 #referencia 5 V
FULL_SCALE =  8388607 # 2^(23)-1 teórico

ETHA_CO_20 = -0.9
ETHA_NO2_20 = 0.6

SENSITIVITY_CO = 0.489
WECO_0 = 0.333
AECO_0 = 0.346

SENSITIVITY_NO2 = 0.334
WENO2_0 = 0.230
AENO2_0 = 0.235

adc = ADS1256() #Creando objeto de clase ADS1256
adc.ADS1256_init() #inicializamos el ADC

print("Leyendo canal CO-B4 (WE y AE)... teclee Ctrl+C para salir")

try:
	while True:
	#--- Para el CO-B4----
		#--- Para el WE ---
		adc.ADS1256_SetChannal(CO_WE_CHANNEL)
		time.sleep(0.05)
		raw_we_co = adc.ADS1256_Read_ADC_Data() 
		we_co = raw_we_co * VREF_5 / FULL_SCALE 
		
		#--- Para el AE ---
		adc.ADS1256_SetChannal(CO_AE_CHANNEL)
		time.sleep(0.05)
		raw_ae_co = adc.ADS1256_Read_ADC_Data() 
		ae_co = raw_ae_co * VREF_5 / FULL_SCALE 
		
		we_co_c = (we_co - WECO_0) - (ETHA_CO_20 * (ae_co - AECO_0))
		ppm_co = we_co_c/SENSITIVITY_CO
			
	#--- Para el NO2-B43F----
		#--- Para el WE ---
		adc.ADS1256_SetChannal(NO2_WE_CHANNEL)
		time.sleep(0.05)
		raw_we_no2 = adc.ADS1256_Read_ADC_Data()
		we_no2 = raw_we_no2 * VREF_5 / FULL_SCALE 
		
		#--- Para el AE ---
		adc.ADS1256_SetChannal(NO2_AE_CHANNEL)
		time.sleep(0.05)
		raw_ae_no2 = adc.ADS1256_Read_ADC_Data() 
		ae_no2 = raw_ae_no2 * VREF_5 / FULL_SCALE
		
		we_no2_c = (we_no2 - WENO2_0) - (ETHA_CO_20 *(ae_no2 - AENO2_0))
		ppm_no2 = we_co_c/SENSITIVITY_NO2
		
		print(
			f"WE_CO = {we_co:0.4f} V | "
			f"AE_CO = {ae_co:0.4f} V | "
			f"WE_CO_c = {we_co_c:0.4f} | "
			f"Concentración de CO = {ppm_co:0.4f} ppm"
			)
		
		print(f"WE_NO2: = {we_no2:0.4f} V | "
			f"AE_NO2: = {ae_no2:0.4f} V | "
			f"WE_NO2_c = {we_no2_c:0.4f} | "
			f"Concentración de NO2 = {ppm_no2:0.4f} ppm "
			f"\n"
			)
		
		time.sleep(0.05)
		
		
except KeyboardInterrupt:
	print("\nFinalizado")
