#problema 5: calculo de horas semanalesy clasificacion de jornadaslaboral 
#enfoqueestructurado de listas (matrices) y ciclos repetitivos en python 

def procesar_jornadas(matriz_recursos):
    """ 
     Calcula el total de horas semanales por recurso y clasifica su jornada.
        - Mayor a 40 horas: 'Sobretiempo'
        - Hasta 40 horas: 'Horario estándar'  
    """
    
    print("--- REPORTE SEMANAL DE JORNADAS LABORAL ---") 
    for recurso in matriz_recursos: 
        nombre = recurso[0]
        horas_dias = recurso[1:] # [lunes,martes,miercoles,jueves,viernes] 
        
        total_horas= 0
        for hora in horas_dias:
            total_horas += hora

        if total_horas>40: 
           clasificacion="sobretiempo"

        else:
           clasificacion="horario estándar"
           
        print(
            f"Recurso: {nombre} | Total horas: {total_horas} | Jornada:"
            f" {clasificacion}"
        )
           
           
def main(): 
   # matriz con recursos : [nombre, lunes, martes, miercoles, jueves, viernes]
   matriz_horas = [
      ["saray ortiz", 8, 8, 8, 8, 8,], #total: 40 -> horario estandar
      ["carlos lopera", 9, 9, 8, 9, 8,],  #total: 43 -> sobretiempo
      ["cecilia cardenas", 8, 7, 8, 8, 6,], #total: 37 -> horario estandar 
      ["Betzaida diaz", 10, 8, 9, 8, 7] #total: 42 -> sobretiempo      
              
   ]
   procesar_jornadas (matriz_horas)

if __name__=="__main__": 
   main() 