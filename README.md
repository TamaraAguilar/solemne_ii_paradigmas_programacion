# SISTEMA DE GESTIÓN DE VEHÍCULOS

---

## 📋 DESCRIPCIÓN

Este proyecto implementa un sistema completo de gestión de vehículos que demuestra:
- ✅ **Herencia**: Jerarquía de clases con clase base abstracta
- ✅ **Polimorfismo**: Métodos sobrescritos en subclases
- ✅ **Encapsulamiento**: Atributos privados con getters/setters
- ✅ **Concurrencia**: Simulación de carreras con threading
- ✅ **Comparación**: Versión concurrente vs secuencial

---

## 🚀 REQUISITOS

- Python 3.7 o superior
- No requiere librerías externas

---

## 📁 ARCHIVOS INCLUIDOS

1. **solemne_ii.py** - Código fuente principal
2. **README.md** - Este archivo de instrucciones

---

## 💻 CÓMO EJECUTAR

### Opción 1: Desde la terminal/línea de comandos

```bash
# 1. Abrir terminal
# 2. Navegar al directorio del archivo
cd ruta/donde/guardaste/el/archivo

# 3. Ejecutar el programa
python solemne_ii.py
```

### Opción 2: Desde un IDE (PyCharm, VS Code, etc.)

1. Abrir el archivo `solemne_ii.py` en tu IDE
2. Presionar el botón "Run" o F5
3. Seguir las instrucciones en la consola

---

## 🎮 FLUJO DEL PROGRAMA

1. **Inicio**: El programa muestra los vehículos creados
2. **Carrera Concurrente**: Presiona ENTER para iniciar
   - Todos los vehículos corren simultáneamente
   - Muestra progreso en tiempo real
   - Presenta resultados con tiempos
3. **Carrera Secuencial**: Presiona ENTER para comparar
   - Los vehículos corren uno después del otro
   - Muestra el mismo formato de resultados
4. **Análisis**: El programa compara ambas versiones
   - Muestra mejora de rendimiento
   - Calcula el factor de aceleración

---

## 📊 TIPOS DE VEHÍCULOS IMPLEMENTADOS

### 🏎️ Vehículo Deportivo
- Alta velocidad y aceleración
- Opción de turbo (30% más rápido)
- Factor de ventaja: 1.0 - 1.2x

### 🚗 Vehículo Clásico
- Velocidad moderada, estilo vintage
- Aceleración más lenta pero constante
- Factor de ventaja: 0.7x

### 🚙 Vehículo de Uso Diario
- Equilibrado y eficiente
- Rendimiento balanceado
- Factor de ventaja: 0.9x

### 🚜 Vehículo Todo Terreno
- Robusto y potente
- Tracción 4x4 opcional
- Factor de ventaja: 0.95 - 1.1x

---

## 📈 RESULTADOS ESPERADOS

### Ejemplo de Salida:

```
⏱️  Tiempo total CONCURRENTE: 8.45 segundos
⏱️  Tiempo total SECUENCIAL:   42.18 segundos

📊 Mejora de rendimiento: 79.9%
⚡ Factor de aceleración: 4.99x más rápido
```

**Interpretación:**
- La versión concurrente es ~5 veces más rápida
- Se reduce el tiempo de ejecución en ~80%
- Demuestra las ventajas claras de la concurrencia
