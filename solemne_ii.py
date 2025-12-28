import threading
import time 
import random
from abc import ABC, abstractmethod
from datetime import datetime

# ---------------------------------------------------------------------------- #
#                                    CLASES                                    #
# ---------------------------------------------------------------------------- #

class Vehiculo(ABC):
    """
    Clase que representa un vehículo genérico
    """
    def __init__(self, marca, modelo, anio, velocidad_maxima):
        self.__marca = marca
        self.__modelo = modelo
        self.__anio = anio
        self.__velocidad_maxima = velocidad_maxima
        self.__distancia_recorrida = 0
        self.__tiempo_carrera = 0

    def get_marca(self):
        return self.__marca

    def get_modelo(self):
        return self.__modelo
    
    def get_anio(self):
        return self.__anio

    def get_velocidad_maxima(self):
        return self.__velocidad_maxima

    def get_distancia_recorrida(self):
        return self.__distancia_recorrida

    def get_tiempo_carrera(self):
        return self.__tiempo_carrera

    def set_distancia_recorrida(self, distancia):
        if distancia >= 0:
            self.__distancia_recorrida = distancia
    
    def set_tiempo_carrera(self, tiempo):
        if tiempo >= 0:
            self.__tiempo_carrera = tiempo

    @abstractmethod
    def acelerar(self):
        """ Método para acelerar el vehículo """
        pass

    @abstractmethod
    def frenar(self):
        """Método para frenar el vehículo"""
        pass
    
    @abstractmethod
    def obtener_ventaja_carrera(self):
        """Método que retorna la ventaja específica del vehículo en carrera"""
        pass

    def mostrar_info(self):
        """Muestra información básica del vehículo"""
        return f"{self.__marca} {self.__modelo} ({self.__anio}) - Vel. Max: {self.__velocidad_maxima} km/h"
    
    def __str__(self):
        return self.mostrar_info()

class VehiculoDeportivo(Vehiculo):
    """
    Vehículo deportivo con alta velocidad y aceleración.
    """

    def __init__(self, marca, modelo, anio, velocidad_maxima, turbo=True):
        super().__init__(marca, modelo, anio, velocidad_maxima)
        self.__turbo = turbo
        self.__tipo = "Deportivo"

    def get_turbo(self):
        return self.__turbo

    def get_tipo(self):
        return self.__tipo

    def acelerar(self):
        """ Aceleración específica para vehículo deportivo """
        aceleracion_base = random.uniform(15, 25)
        if self.__turbo:
            aceleracion_base *= 1.3  # 30% más rápido con turbo
        return aceleracion_base
    
    def frenar(self):
        """ Frenado específico para vehículo deportivo """
        return random.uniform(10, 15)
    
    def obtener_ventaja_carrera(self):
        """ Ventaja específica en carrera """
        return 1.2 if self.__turbo else 1.0
    
    def mostrar_info(self):
        """ Método para mostrar información sobre el vehículo"""
        info_base = super().mostrar_info()
        turbo_text = "con Turbo" if self.__turbo else "sin Turbo"
        return f"{self.__tipo}: {info_base} ({turbo_text})"

class VehiculoClasico(Vehiculo):
    """
    Vehículo clásico con características vintage.
    """
    
    def __init__(self, marca, modelo, anio, velocidad_maxima, anio_fabricacion):
        super().__init__(marca, modelo, anio, velocidad_maxima)
        self.__anio_fabricacion = anio_fabricacion
        self.__tipo = "Clásico"
    
    def get_anio_fabricacion(self):
        return self.__anio_fabricacion
    
    def get_tipo(self):
        return self.__tipo
    
    # Implementación polimórfica de métodos abstractos
    def acelerar(self):
        """ Aceleración más lenta para vehículo clásico """
        return random.uniform(8, 12)
    
    def frenar(self):
        """ Frenado menos efectivo para vehículo clásico """
        return random.uniform(5, 8)
    
    def obtener_ventaja_carrera(self):
        """ Los clásicos son más lentos pero constantes """
        return 0.7
    
    def mostrar_info(self):
        """ Método para mostrar información del vehículo"""
        info_base = super().mostrar_info()
        return f"{self.__tipo}: {info_base} (Fabricado en {self.__anio_fabricacion})"


class VehiculoUsoDiario(Vehiculo):
    """
    Vehículo de uso diario, equilibrado y eficiente.
    """
    
    def __init__(self, marca, modelo, anio, velocidad_maxima, eficiencia_combustible):
        super().__init__(marca, modelo, anio, velocidad_maxima)
        self.__eficiencia_combustible = eficiencia_combustible
        self.__tipo = "Uso Diario"
    
    def get_eficiencia_combustible(self):
        return self.__eficiencia_combustible
    
    def get_tipo(self):
        return self.__tipo
    
    def acelerar(self):
        """ Aceleración moderada para vehículo de uso diario """
        return random.uniform(10, 16)
    
    def frenar(self):
        """ Frenado estándar para vehículo de uso diario """
        return random.uniform(7, 11)
    
    def obtener_ventaja_carrera(self):
        """ Ventaja basada en eficiencia"""
        return 0.9
    
    def mostrar_info(self):
        """ Método para mostrar información básica del vehículo"""
        info_base = super().mostrar_info()
        return f"{self.__tipo}: {info_base} (Eficiencia: {self.__eficiencia_combustible} km/l)"


class VehiculoTodoTerreno(Vehiculo):
    """
    Vehículo todo terreno, robusto y potente.
    """
    
    def __init__(self, marca, modelo, anio, velocidad_maxima, traccion_4x4=True):
        super().__init__(marca, modelo, anio, velocidad_maxima)
        self.__traccion_4x4 = traccion_4x4
        self.__tipo = "Todo Terreno"
    
    def get_traccion_4x4(self):
        return self.__traccion_4x4
    
    def get_tipo(self):
        return self.__tipo
    
    def acelerar(self):
        """ Aceleración potente para todo terreno """
        aceleracion = random.uniform(12, 18)
        if self.__traccion_4x4:
            aceleracion *= 1.15
        return aceleracion
    
    def frenar(self):
        """ Frenado robusto para todo terreno """
        return random.uniform(8, 12)
    
    def obtener_ventaja_carrera(self):
        """Ventaja en terrenos difíciles"""
        return 1.1 if self.__traccion_4x4 else 0.95
    
    def mostrar_info(self):
        """ Método para mostrar info """
        info_base = super().mostrar_info()
        traccion = "4x4" if self.__traccion_4x4 else "4x2"
        return f"{self.__tipo}: {info_base} (Tracción: {traccion})"

# ---------------------------------------------------------------------------- #
#                     SISTEMA DE CARRERAS CON CONCURRENCIA                     #
# ---------------------------------------------------------------------------- #

class CarreraVehiculos:
    """
    Clase que gestiona la carrera de vehículos utilizando concurrencia.
    Demuestra las ventajas de utilizar este método
    """

    def __init__(self, distancia_total=1000):
        self.__distancia_total = distancia_total
        self.__vehiculos = []
        self.__resultados = []
        self.__lock = threading.Lock() 
        self.__posiciones_actuales = {}
        self.__carrera_iniciada = False
        self.__tiempo_inicio = None

    def agregar_vehiculo(self, vehiculo):
        """Agrega un vehículo a la carrera"""
        self.__vehiculos.append(vehiculo)
        self.__posiciones_actuales[id(vehiculo)] = 0

    def __simular_vehiculo_concurrente(self, vehiculo, numero):
        """
        Simula el avance de un vehículo de forma concurrente.
        Cada vehículo corre en su propio hilo (thread).
        """
        distancia = 0
        tiempo_inicio = time.time()
        
        print(f"{vehiculo.get_tipo()} #{numero} ha comenzado!")
        
        while distancia < self.__distancia_total:
            # Cada vehículo avanza según su aceleración
            avance = vehiculo.acelerar() * vehiculo.obtener_ventaja_carrera()
            
            # Tiempo aleatorio de espera (simula variabilidad de la carrera)
            time.sleep(random.uniform(0.05, 0.15))
            
            distancia += avance
            
            # Actualizar posición con sincronización
            with self.__lock:
                self.__posiciones_actuales[id(vehiculo)] = min(distancia, self.__distancia_total)
            
            # Mostrar progreso cada 200 unidades
            if int(distancia) % 200 < avance and distancia < self.__distancia_total:
                progreso = (distancia / self.__distancia_total) * 100
                print(f"      {vehiculo.get_tipo()} #{numero}: {progreso:.1f}% completado")
        
        tiempo_final = time.time() - tiempo_inicio
        vehiculo.set_distancia_recorrida(self.__distancia_total)
        vehiculo.set_tiempo_carrera(tiempo_final)
        
        # Guardar resultado con sincronización
        with self.__lock:
            self.__resultados.append({
                'vehiculo': vehiculo,
                'numero': numero,
                'tiempo': tiempo_final
            })
        
        print(f"¡{vehiculo.get_tipo()} #{numero} ha terminado en {tiempo_final:.2f} segundos!")
    
    def iniciar_carrera_concurrente(self):
        """
        Inicia la carrera utilizando concurrencia (threading).
        Todos los vehículos corren simultáneamente.
        """
        print("\n" + "="*70)
        print("--- INICIANDO CARRERA CONCURRENTE ---")
        print(f"Distancia total: {self.__distancia_total} metros")
        print(f"Participantes: {len(self.__vehiculos)} vehículos")
        print("="*70 + "\n")
        
        self.__resultados = []
        self.__tiempo_inicio = time.time()
        threads = []
        
        # Crear un hilo para cada vehículo (CONCURRENCIA)
        for i, vehiculo in enumerate(self.__vehiculos, 1):
            thread = threading.Thread(
                target=self.__simular_vehiculo_concurrente,
                args=(vehiculo, i)
            )
            threads.append(thread)
            thread.start()
        
        # Esperar a que todos los hilos terminen
        for thread in threads:
            thread.join()
        
        tiempo_total = time.time() - self.__tiempo_inicio
        
        # Ordenar resultados por tiempo
        self.__resultados.sort(key=lambda x: x['tiempo'])
        
        self.__mostrar_resultados(tiempo_total, "CONCURRENTE")
    
    def iniciar_carrera_secuencial(self):
        """
        Inicia la carrera de forma secuencial (sin concurrencia).
        Se usa para comparar con la versión concurrente.
        """
        print("\n" + "="*70)
        print("--- INICIANDO CARRERA SECUENCIAL ---")
        print(f"Distancia total: {self.__distancia_total} metros")
        print(f"Participantes: {len(self.__vehiculos)} vehículos")
        print("="*70 + "\n")
        
        self.__resultados = []
        tiempo_inicio = time.time()
        
        # Cada vehículo corre uno después del otro (SECUENCIAL)
        for i, vehiculo in enumerate(self.__vehiculos, 1):
            print(f"   {vehiculo.get_tipo()} #{i} comienza su turno...")
            distancia = 0
            tiempo_vehiculo_inicio = time.time()
            
            while distancia < self.__distancia_total:
                avance = vehiculo.acelerar() * vehiculo.obtener_ventaja_carrera()
                time.sleep(random.uniform(0.05, 0.15))
                distancia += avance
                
                if int(distancia) % 200 < avance and distancia < self.__distancia_total:
                    progreso = (distancia / self.__distancia_total) * 100
                    print(f"      {vehiculo.get_tipo()} #{i}: {progreso:.1f}% completado")
            
            tiempo_vehiculo = time.time() - tiempo_vehiculo_inicio
            vehiculo.set_distancia_recorrida(self.__distancia_total)
            vehiculo.set_tiempo_carrera(tiempo_vehiculo)
            
            self.__resultados.append({
                'vehiculo': vehiculo,
                'numero': i,
                'tiempo': tiempo_vehiculo
            })
            
            print(f"   {vehiculo.get_tipo()} #{i} terminó en {tiempo_vehiculo:.2f} segundos!\n")
        
        tiempo_total = time.time() - tiempo_inicio
        self.__mostrar_resultados(tiempo_total, "SECUENCIAL")
    
    def __mostrar_resultados(self, tiempo_total, modo):
        """Muestra los resultados de la carrera"""
        print("\n" + "="*70)
        print(f"--- RESULTADOS FINALES - MODO {modo} ---")
        print("="*70)
        print(f" Tiempo total de carrera: {tiempo_total:.2f} segundos\n")
        
        print("--- CLASIFICACIÓN: ---")
        print("-" * 70)
        
        for i, resultado in enumerate(self.__resultados, 1):
            vehiculo = resultado['vehiculo']
            tiempo = resultado['tiempo']
            numero = resultado['numero']
            
            if i == 1:
                medalla = "[ORO]"
            elif i == 2:
                medalla = "[PLATA]"
            elif i == 3:
                medalla = "[BRONCE]"
            else:
                medalla = f"({i}.)"
            
            print(f"{medalla} Posición {i}: {vehiculo.get_tipo()} #{numero}")
            print(f"     {vehiculo.mostrar_info()}")
            print(f"     Tiempo: {tiempo:.2f} segundos")
            print(f"     Velocidad promedio: {self.__distancia_total/tiempo:.2f} m/s")
            print()
        
        print("="*70 + "\n")

# ---------------------------------------------------------------------------- #
#                               FUNCION PRINCIPAL                              #
# ---------------------------------------------------------------------------- #

def main():
    """
    Función principal que demuestra el sistema completo:
    - Herencia y Polimorfismo
    - Encapsulamiento
    - Concurrencia vs Secuencial
    """
    
    print("\n" + "="*70)
    print("--- SISTEMA DE GESTIÓN DE VEHÍCULOS ---")
    print("="*70 + "\n")
    
    print("CREANDO VEHÍCULOS...")
    print("-" * 70)
    
    # Crear diferentes tipos de vehículos
    vehiculos = [
        VehiculoDeportivo("Ferrari", "F8 Tributo", 2024, 340, turbo=True),
        VehiculoClasico("Ford", "Mustang", 1967, 200, anio_fabricacion=1967),
        VehiculoUsoDiario("Toyota", "Corolla", 2023, 180, eficiencia_combustible=15.5),
        VehiculoTodoTerreno("Jeep", "Wrangler", 2024, 180, traccion_4x4=True),
        VehiculoDeportivo("Lamborghini", "Huracán", 2024, 325, turbo=True)
    ]
    
    # Mostrar información de cada vehículo
    for i, vehiculo in enumerate(vehiculos, 1):
        print(f"{i}. {vehiculo.mostrar_info()}")
    
    print("\n" + "="*70)
    input("Presiona ENTER para iniciar la CARRERA CONCURRENTE...")
    
    # ===== CARRERA CON CONCURRENCIA =====
    carrera_concurrente = CarreraVehiculos(distancia_total=1000)
    
    for vehiculo in vehiculos:
        carrera_concurrente.agregar_vehiculo(vehiculo)
    
    tiempo_inicio_concurrente = time.time()
    carrera_concurrente.iniciar_carrera_concurrente()
    tiempo_concurrente = time.time() - tiempo_inicio_concurrente
    
    print("\n" + "="*70)
    input("Presiona ENTER para iniciar la CARRERA SECUENCIAL...")
    
    # ===== CARRERA SECUENCIAL  =====
    carrera_secuencial = CarreraVehiculos(distancia_total=1000)
    
    # Reiniciar vehículos
    for vehiculo in vehiculos:
        vehiculo.set_distancia_recorrida(0)
        vehiculo.set_tiempo_carrera(0)
        carrera_secuencial.agregar_vehiculo(vehiculo)
    
    tiempo_inicio_secuencial = time.time()
    carrera_secuencial.iniciar_carrera_secuencial()
    tiempo_secuencial = time.time() - tiempo_inicio_secuencial
    
    # ===== COMPARACIÓN DE VENTAJAS =====
    print("\n" + "="*70)
    print("--- ANÁLISIS DE VENTAJAS DE LA CONCURRENCIA ---")
    print("="*70)
    print(f"  Tiempo total CONCURRENTE: {tiempo_concurrente:.2f} segundos")
    print(f"  Tiempo total SECUENCIAL:   {tiempo_secuencial:.2f} segundos")
    print(f"\n Mejora de rendimiento: {((tiempo_secuencial - tiempo_concurrente) / tiempo_secuencial * 100):.1f}%")
    print(f" Factor de aceleración: {tiempo_secuencial / tiempo_concurrente:.2f}x más rápido")
    
    print("\n VENTAJAS DE LA CONCURRENCIA DEMOSTRADAS:")
    print("   1.  Múltiples vehículos corren simultáneamente")
    print("   2.  Tiempo total de ejecución significativamente menor")
    print("   3.  Mejor aprovechamiento de recursos del sistema")
    print("   4.  Simulación más realista de una carrera real")
    print("   5.  Escalabilidad: Más vehículos no aumentan tiempo proporcionalmente")
    
    print("\n" + "="*70)
    print("--- PROGRAMA FINALIZADO ---")
    print("="*70 + "\n")


if __name__ == "__main__":
    main()