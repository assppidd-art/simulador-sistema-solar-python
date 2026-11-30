# simulador-sistema-solar-python
Aplicación de escritorio en Python (Tkinter) para gestionar un sistema solar con CRUD en PostgreSQL, simulación 3D interactiva, órbitas de Kepler y gráficas estadísticas con Matplotlib.

# 🌌 Sistema Solar - Simulación 3D y Gestión de Cuerpos Celestes

Aplicación de escritorio desarrollada en **Python** con **Tkinter** que permite gestionar y visualizar un sistema solar interactivo, combinando un panel CRUD de cuerpos celestes con una simulación 3D animada y análisis estadístico de los datos. La persistencia se realiza sobre **PostgreSQL**.

## ✨ Características principales

- **Gestión CRUD de cuerpos celestes** (planetas, estrellas, satélites, asteroides, cometas) con atributos como masa, diámetro, distancia al Sol, color y composición, todo respaldado en PostgreSQL.
- **Vista previa 2D** con órbitas calculadas según la tercera ley de Kepler, con zoom y arrastre.
- **Simulación 3D animada** con:
  - Cámara rotatoria (yaw/pitch) y zoom con la rueda del ratón.
  - Sistema de foco (centrar la cámara en cualquier cuerpo).
  - Botón de alineación planetaria animada.
  - Control de velocidad y pausa.
  - Reloj con fecha simulada (base: 01/01/2000).
- **Renderizado de constelaciones reales** cargadas desde BD sobre un cielo estrellado.
- **Persistencia del estado** de la simulación (días transcurridos, velocidad, cámara) con autoguardado periódico.
- **Gráficas estadísticas** con Matplotlib: distancias, distribución de masas y proporción de masa por componente.

## 🛠️ Tecnologías utilizadas

- **Python 3**
- **Tkinter** (Interfaz gráfica)
- **Matplotlib** (Gráficas)
- **NumPy** (Cálculos matemáticos)
- **Psycopg2** (Conexión a base de datos)
- **PostgreSQL** (Base de datos)

## 📁 Estructura del código

- `CuerpoCeleste`: Modelo de datos de cada astro.
- `SistemaSolar`: Lógica de negocio y acceso a la base de datos.
- `VentanaGraficas`: Panel estadístico con Matplotlib.
- `VentanaSimulacion3D`: Motor de render 3D sobre Canvas.
- `App`: Ventana principal con el CRUD y vista 2D.

## ⚙️ Requisitos e Instalación

1. Clona este repositorio.
2. Instala las dependencias necesarias:
   ```bash
   pip install numpy matplotlib psycopg2-binary
