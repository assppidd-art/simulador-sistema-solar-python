# Evaluación de la Unidad 3
# Estudiantes: García Aarón 33.050.303, González Andrea 32.502.537, Moros Jacneris 32.737.261, Rodriguez Sara 31.807.108
# Ejercicio: SISTEMA SOLAR (SIMULACIÓN 3D Y ÓRBITAS)

import math
import datetime
import random
import numpy as np
import tkinter as tk
from tkinter import ttk, messagebox, colorchooser
import matplotlib
matplotlib.use("TkAgg")
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
import psycopg2

class CuerpoCeleste:
    def __init__(self, nombre, masa, tipo, diametro, distancia_sol, color, composicion, id=None, padre_id=None):
        self.id = id
        self.nombre = nombre
        self.masa = float(masa)
        self.tipo = tipo
        self.diametro = float(diametro)
        self.distancia_sol = float(distancia_sol)
        self.color = color
        self.composicion = composicion
        self.padre_id = padre_id

    def __str__(self):
        return f"{self.nombre} ({self.tipo}) -M: {self.masa} T"

class SistemaSolar:
        def __init__(self):
            self.componentes = []
            self.sol = None
            self.constelaciones = []
            self.cargar_base_de_datos()
            self.cargar_constelaciones()

        def cargar_base_de_datos(self):
            try:
                conexion = psycopg2.connect(
                    host = "localhost", database = "sistema_solar",
                    user = "postgres", password = "12345", port="5432"
                )
                cursor = conexion.cursor()
                cursor.execute("SELECT id, nombre, masa, tipo, diametro, distancia_sol, color, composicion, padre_id FROM cuerpos_celestes")
                filas = cursor.fetchall()

                for fila in filas:
                    nuevo_cuerpo = CuerpoCeleste(
                        id = fila[0], nombre = fila[1], masa = fila[2], tipo = fila[3],
                        diametro = fila[4], distancia_sol = fila[5], color = fila[6], 
                        composicion = fila[7], padre_id = fila[8]
                    )
                    if nuevo_cuerpo.tipo.strip() == "Estrella":
                        self.sol = nuevo_cuerpo
                    else:
                        self.componentes.append(nuevo_cuerpo)

                cursor.close()
                conexion.close()
                print("✅ Datos de planetas cargados desde PostgreSQL.")
            except Exception as e:
                print(f"❌ Error al cargar planetas: {e}")
                messagebox.showerror("Error de Conexión",f"Error al cargar BD: \n{e}")

        def cargar_constelaciones(self):
            try:
                conexion = psycopg2.connect(
                    host = "localhost", database = "sistema_solar",
                    user = "postgres", password = "12345", port="5432"
                )
                cursor = conexion.cursor()
                cursor.execute("SELECT nombre, puntos, conexiones FROM constelaciones")
                filas = cursor.fetchall()
                
                for fila in filas:
                    self.constelaciones.append({
                        "nombre": fila[0],
                        "puntos": fila[1],
                        "conexiones": fila[2]
                    })
                cursor.close()
                conexion.close()
                print(f"✅ {len(self.constelaciones)} constelaciones cargadas desde PostgreSQL.")
            except Exception as e:
                print(f"⚠️ No se pudieron cargar las constelaciones: {e}")
    
        def agregar_componente(self, nuevo):
            self.componentes.append(nuevo)
            self.guardar_en_bd(nuevo)

        def guardar_en_bd(self, nuevo):
            try:
                conexion = psycopg2.connect(
                    host = "localhost", database = "sistema_solar",
                    user = "postgres", password = "12345", port = "5432"
                )
                cursor = conexion.cursor()
                sql_insert = """INSERT INTO cuerpos_celestes 
                                (nombre, masa, tipo, diametro, distancia_sol, color, composicion, padre_id)
                                VALUES (%s, %s, %s, %s, %s, %s, %s, %s) RETURNING id"""
                cursor.execute(sql_insert, (
                    nuevo.nombre, nuevo.masa, nuevo.tipo, nuevo.diametro, 
                    nuevo.distancia_sol, nuevo.color, nuevo.composicion, nuevo.padre_id
                ))
                nuevo.id = cursor.fetchone()[0]
                conexion.commit()
                cursor.close()
                conexion.close()
            except Exception as e:
                messagebox.showerror("Error BD", f"No se pudo guardar:\n{e}")
                
        def editar_en_bd(self, cuerpo):
            try:
                conexion = psycopg2.connect(
                    host = "localhost", database = "sistema_solar",
                    user = "postgres", password = "12345", port = "5432"
                )
                cursor = conexion.cursor()
                sql_update = """UPDATE cuerpos_celestes 
                                SET nombre=%s, masa=%s, tipo=%s, diametro=%s, distancia_sol=%s, color=%s, composicion=%s, padre_id=%s 
                                WHERE id=%s"""
                cursor.execute(sql_update, (
                    cuerpo.nombre, cuerpo.masa, cuerpo.tipo, cuerpo.diametro, 
                    cuerpo.distancia_sol, cuerpo.color, cuerpo.composicion, cuerpo.padre_id, cuerpo.id
                ))
                conexion.commit()
                cursor.close()
                conexion.close()
            except Exception as e:
                messagebox.showerror("Error BD", f"No se pudo actualizar:\n{e}")

        def eliminar_en_bd(self, id_cuerpo):
            try:
                conexion = psycopg2.connect(
                    host = "localhost", database = "sistema_solar",
                    user = "postgres", password = "12345", port = "5432"
                )
                cursor = conexion.cursor()
                cursor.execute("DELETE FROM cuerpos_celestes WHERE id = %s", (id_cuerpo,))
                conexion.commit()
                cursor.close()
                conexion.close()
            except Exception as e:
                messagebox.showerror("Error BD", f"No se pudo eliminar: \n{e}")

        def obtener_nombres(self): return [c.nombre for c in self.componentes]
        def obtener_masa(self): return [c.masa for c in self.componentes]
        def obtener_distancia(self): return [c.distancia_sol for c in self.componentes]

        def cargar_estado_simulacion(self):
            try:
                conexion = psycopg2.connect(
                    host="localhost", database="sistema_solar",
                    user="postgres", password="12345", port="5432"
                )
                cursor = conexion.cursor()
                cursor.execute("SELECT dias_simulados, velocidad, zoom, cam_yaw, cam_pitch FROM simulacion_estado WHERE id = 1")
                fila = cursor.fetchone()
                cursor.close()
                conexion.close()
                if fila:
                    return {
                        "dias_simulados": float(fila[0]), "velocidad": float(fila[1]),
                        "zoom": float(fila[2]), "cam_yaw": float(fila[3]), "cam_pitch": float(fila[4])
                    }
            except Exception as e:
                print(f"⚠️ No se pudo cargar estado: {e}")
            return {"dias_simulados": 0.0, "velocidad": 10.0, "zoom": 1.0, "cam_yaw": 0.5, "cam_pitch": 0.5}

        def guardar_estado_simulacion(self, dias, velocidad, zoom, cam_yaw, cam_pitch):
            try:
                conexion = psycopg2.connect(
                    host="localhost", database="sistema_solar",
                    user="postgres", password="12345", port="5432"
                )
                cursor = conexion.cursor()
                cursor.execute("""
                    INSERT INTO simulacion_estado (id, dias_simulados, velocidad, zoom, cam_yaw, cam_pitch, actualizado)
                    VALUES (1, %s, %s, %s, %s, %s, now())
                    ON CONFLICT (id) DO UPDATE SET
                        dias_simulados = EXCLUDED.dias_simulados, velocidad = EXCLUDED.velocidad,
                        zoom = EXCLUDED.zoom, cam_yaw = EXCLUDED.cam_yaw,
                        cam_pitch = EXCLUDED.cam_pitch, actualizado = now()
                    """, (dias, velocidad, zoom, cam_yaw, cam_pitch))
                conexion.commit()
                cursor.close()
                conexion.close()
            except Exception as e:
                print(f"❌ Error al guardar estado: {e}")

class VentanaGraficas:
    def __init__(self, parent, sistema):
        self.sistema = sistema
        self.ventana = tk.Toplevel(parent)
        self.ventana.title("Gráficas Estadísticas")
        self.ventana.geometry("900x650")
        self.ventana.configure(bg="#2b2b2b")
        
        notebook = ttk.Notebook(self.ventana)
        notebook.pack(fill=tk.BOTH, expand=True, padx=8, pady=8)
        
        nombres = self.sistema.obtener_nombres()
        masas = np.array(self.sistema.obtener_masa())
        distancias = np.array(self.sistema.obtener_distancia())
        
        f1 = ttk.Frame(notebook); notebook.add(f1, text="Línea (Distancias)")
        fig1, ax1 = plt.subplots(figsize=(7, 5))
        canvas1 = FigureCanvasTkAgg(fig1, master=f1); canvas1.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        ax1.plot(nombres, distancias, marker='o', color='darkorange', linewidth=2)
        ax1.set_title("Distancia al Sol por componente"); ax1.set_ylabel("Millones de km")
        ax1.grid(True, linestyle='--', alpha=0.6); ax1.tick_params(axis='x', rotation=45)
        fig1.tight_layout(); canvas1.draw()

        f2 = ttk.Frame(notebook); notebook.add(f2, text="Histograma (Masas)")
        fig2, ax2 = plt.subplots(figsize=(7, 5))
        canvas2 = FigureCanvasTkAgg(fig2, master=f2); canvas2.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        ax2.hist(masas, bins=8, color='skyblue', edgecolor='black')
        ax2.set_title("Distribución de masas"); ax2.set_xlabel("Masa (Tierra = 1)"); ax2.set_ylabel("Cantidad")
        fig2.tight_layout(); canvas2.draw()

        f3 = ttk.Frame(notebook); notebook.add(f3, text="Sectores (% Masa)")
        fig3, ax3 = plt.subplots(figsize=(7, 5))
        canvas3 = FigureCanvasTkAgg(fig3, master=f3); canvas3.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        ax3.pie(masas, labels=nombres, autopct='%1.1f%%', startangle=140)
        ax3.set_title("Proporción de masa por componente")
        fig3.tight_layout(); canvas3.draw()

class VentanaSimulacion3D:
    """Motor 3D con sistema de Foco, Alineación y Constelaciones Reales."""
    FECHA_BASE = datetime.datetime(2000, 1, 1)

    def __init__(self, parent, sistema):
        self.sistema = sistema
        self.ventana = tk.Toplevel(parent)
        self.ventana.title("🌌 Simulación 3D del Sistema Solar")
        self.ventana.geometry("1200x850")
        self.ventana.configure(bg="#050510")
        self.ventana.protocol("WM_DELETE_WINDOW", self._al_cerrar)

        estado = self.sistema.cargar_estado_simulacion()
        self.dias_actuales = estado["dias_simulados"]
        self.velocidad     = estado["velocidad"]
        self.zoom          = estado["zoom"]
        self.cam_yaw       = estado["cam_yaw"]
        self.cam_pitch     = estado["cam_pitch"]

        self.reproduciendo = True
        self.fps = 30
        self.job_animacion = None
        self.job_guardado  = None
        
        self.drag_x = 0
        self.drag_y = 0
        
        self.foco_id = None
        self.cam_target = (0, 0, 0)

        self.offset_angulos = {}
        self.anim_offset = 1.0
        self.animando_alineacion = False

        # Estrellas de relleno
        self.estrellas_fondo = []
        for _ in range(150):
            self.estrellas_fondo.append({
                'x': random.random(),
                'y': random.random(),
                'r': random.uniform(0.5, 1.5),
                'color': random.choice(['#777777', '#888888', '#999999', '#aaaaaa'])
            })

        self._crear_ui()
        self._iniciar()

    def _crear_ui(self):
        top = tk.Frame(self.ventana, bg="#111122")
        top.pack(fill=tk.X, padx=8, pady=6)

        self.btn_play = tk.Button(top, text="⏸ Pausar", command=self._toggle_play, bg="#e67e22", fg="white", font=("Arial", 10, "bold"), width=8)
        self.btn_play.pack(side=tk.LEFT, padx=2)

        tk.Button(top, text="↺ Reiniciar", command=self._reiniciar_sim, bg="#c0392b", fg="white", font=("Arial", 9, "bold"), width=9).pack(side=tk.LEFT, padx=2)
        tk.Button(top, text="✨ Alinear", command=self._alinear_planetas, bg="#8e44ad", fg="white", font=("Arial", 9, "bold"), width=9).pack(side=tk.LEFT, padx=2)

        tk.Label(top, text="Velocidad:", fg="white", bg="#111122").pack(side=tk.LEFT, padx=(10, 2))
        self.scale_vel = tk.Scale(top, from_=0.1, to=500, resolution=0.1, orient=tk.HORIZONTAL, bg="#111122", fg="white", highlightthickness=0, length=120, command=self._cambiar_velocidad)
        self.scale_vel.set(self.velocidad)
        self.scale_vel.pack(side=tk.LEFT, padx=2)

        tk.Label(top, text="Centrar en:", fg="white", bg="#111122").pack(side=tk.LEFT, padx=(10, 2))
        self.combo_foco = ttk.Combobox(top, state="readonly", width=12)
        self.combo_foco.pack(side=tk.LEFT, padx=2)
        self.combo_foco.bind("<<ComboboxSelected>>", self._cambiar_foco)
        
        opciones_foco = ["Vista libre", "Sol"] + [c.nombre for c in self.sistema.componentes]
        self.combo_foco['values'] = opciones_foco
        self.combo_foco.current(0)

        tk.Button(top, text="Reset Cámara", command=self._reset_vista, bg="#3498db", fg="white", font=("Arial", 9, "bold")).pack(side=tk.RIGHT, padx=4)
        
        self.lbl_fecha = tk.Label(self.ventana, text="", fg="#f1c40f", bg="#050510", font=("Consolas", 14, "bold"))
        self.lbl_fecha.pack(fill=tk.X, pady=(0, 4))
        self._actualizar_fecha()

        self.canvas = tk.Canvas(self.ventana, bg="black", highlightthickness=0)
        self.canvas.pack(fill=tk.BOTH, expand=True, padx=8, pady=6)
        
        self.canvas.bind("<Configure>", lambda e: self._dibujar())
        self.canvas.bind("<MouseWheel>", self._hacer_zoom)
        self.canvas.bind("<Button-4>", self._hacer_zoom)
        self.canvas.bind("<Button-5>", self._hacer_zoom)
        self.canvas.bind("<ButtonPress-1>", self._iniciar_arrastre)
        self.canvas.bind("<B1-Motion>", self._arrastrar)

        self.lbl_status = tk.Label(self.ventana, text="Arrastra para rotar | Rueda para zoom", fg="#7f8c8d", bg="#050510")
        self.lbl_status.pack(fill=tk.X, pady=(0, 4))

    def _iniciar(self):
        self._bucle_animacion()
        self._guardar_periodico()

    def _bucle_animacion(self):
        if self.reproduciendo:
            self.dias_actuales += self.velocidad * (1.0 / self.fps)
            self._actualizar_fecha()

        if self.animando_alineacion:
            self.anim_offset = min(1.0, self.anim_offset + 0.015)
            if self.anim_offset >= 1.0:
                self.animando_alineacion = False

        self._dibujar()
        self.job_animacion = self.ventana.after(int(1000 / self.fps), self._bucle_animacion)

    def _guardar_periodico(self):
        self.sistema.guardar_estado_simulacion(self.dias_actuales, self.velocidad, self.zoom, self.cam_yaw, self.cam_pitch)
        self.job_guardado = self.ventana.after(5000, self._guardar_periodico)

    def _al_cerrar(self):
        for job in (self.job_animacion, self.job_guardado):
            if job:
                try: self.ventana.after_cancel(job)
                except: pass
        self.sistema.guardar_estado_simulacion(self.dias_actuales, self.velocidad, self.zoom, self.cam_yaw, self.cam_pitch)
        self.ventana.destroy()

    def _reiniciar_sim(self):
        if messagebox.askyesno("Reiniciar Simulación", "¿Volver al día 0 (01/01/2000) y reiniciar todo?"):
            self.dias_actuales = 0.0
            self.zoom = 1.0
            self.cam_yaw = 0.5
            self.cam_pitch = 0.5
            self.foco_id = None
            self.combo_foco.current(0)
            self.offset_angulos = {}
            self.anim_offset = 1.0
            self.animando_alineacion = False
            self._actualizar_fecha()
            self.sistema.guardar_estado_simulacion(self.dias_actuales, self.velocidad, self.zoom, self.cam_yaw, self.cam_pitch)
            self._dibujar()

    def _alinear_planetas(self):
        self.offset_angulos = {}
        for c in self.sistema.componentes:
            if c.padre_id is None or c.padre_id == self.sistema.sol.id:
                if c.distancia_sol > 0:
                    periodo = 365.25 * ((c.distancia_sol / 149.6) ** 1.5)
                    angulo = (self.dias_actuales * 360.0 / periodo) % 360
                else: angulo = 0
                self.offset_angulos[c.id] = -angulo
        
        self.anim_offset = 0.0
        self.animando_alineacion = True

    def _toggle_play(self):
        self.reproduciendo = not self.reproduciendo
        if self.reproduciendo: self.btn_play.config(text="⏸ Pausar", bg="#e67e22")
        else: self.btn_play.config(text="▶ Reanudar", bg="#27ae60")

    def _cambiar_velocidad(self, valor):
        self.velocidad = float(valor)

    def _cambiar_foco(self, event=None):
        seleccion = self.combo_foco.get()
        if seleccion == "Vista libre":
            self.foco_id = None
        elif seleccion == "Sol":
            self.foco_id = self.sistema.sol.id
        else:
            cuerpo = next((c for c in self.sistema.componentes if c.nombre == seleccion), None)
            self.foco_id = cuerpo.id if cuerpo else None

    def _reset_vista(self):
        self.zoom = 1.0
        self.cam_yaw = 0.5
        self.cam_pitch = 0.5
        self.foco_id = None
        self.combo_foco.current(0)
        self._dibujar()

    def _hacer_zoom(self, event):
        if event.num == 4 or (hasattr(event, 'delta') and event.delta > 0): self.zoom *= 1.1
        elif event.num == 5 or (hasattr(event, 'delta') and event.delta < 0): self.zoom /= 1.1
        self.zoom = max(0.1, min(self.zoom, 20.0))
        self._dibujar()

    def _iniciar_arrastre(self, event):
        self.drag_x = event.x
        self.drag_y = event.y

    def _arrastrar(self, event):
        dx = event.x - self.drag_x
        dy = event.y - self.drag_y
        self.cam_yaw += dx * 0.01
        self.cam_pitch += dy * 0.01
        self.cam_pitch = max(-1.5, min(1.5, self.cam_pitch))
        self.drag_x = event.x
        self.drag_y = event.y
        self._dibujar()

    def _actualizar_fecha(self):
        fecha = self.FECHA_BASE + datetime.timedelta(days=self.dias_actuales)
        self.lbl_fecha.config(text=f"📅 {fecha.strftime('%d/%m/%Y')}   ·   Días: {self.dias_actuales:,.1f}")

    def _proyectar(self, x, y, z, w, h):
        tx, ty, tz = self.cam_target
        x -= tx; y -= ty; z -= tz

        x1 = x * math.cos(self.cam_yaw) - y * math.sin(self.cam_yaw)
        y1 = x * math.sin(self.cam_yaw) + y * math.cos(self.cam_yaw)
        y2 = y1 * math.cos(self.cam_pitch) - z * math.sin(self.cam_pitch)
        z2 = y1 * math.sin(self.cam_pitch) + z * math.cos(self.cam_pitch)

        fov = 800 
        z_cam = z2 + fov
        if z_cam < 1: z_cam = 1 
        
        factor = fov / z_cam
        screen_x = (w / 2) + (x1 * self.zoom * factor)
        screen_y = (h / 2) + (y2 * self.zoom * factor)
        
        return screen_x, screen_y, z2

    def _dibujar(self):
        self.canvas.delete("all")
        w = self.canvas.winfo_width()
        h = self.canvas.winfo_height()
        if w < 50 or h < 50: return

        # 1. DIBUJAR CONSTELACIONES
        for est in self.estrellas_fondo:
            ex = est['x'] * w
            ey = est['y'] * h
            er = est['r']
            self.canvas.create_oval(ex-er, ey-er, ex+er, ey+er, fill=est['color'], outline="")

        for constelacion in self.sistema.constelaciones:
            puntos = constelacion["puntos"]
            conexiones = constelacion["conexiones"]
            nombre = constelacion["nombre"]

            for con in conexiones:
                x1, y1 = puntos[con[0]][0] * w, puntos[con[0]][1] * h
                x2, y2 = puntos[con[1]][0] * w, puntos[con[1]][1] * h
                self.canvas.create_line(x1, y1, x2, y2, fill="#1c2838", width=1, dash=(2, 4))
            
            for i, (sx, sy) in enumerate(puntos):
                ex = sx * w
                ey = sy * h
                er = 2.0 if (nombre == "Osa Menor" and i == 0) else 1.2
                color = "#7c8b99" if (nombre == "Osa Menor" and i == 0) else "#3b4d61"
                self.canvas.create_oval(ex-er, ey-er, ex+er, ey+er, fill=color, outline="")

        # 2. DIBUJAR PLANETAS Y ÓRBITAS
        dist_max = max([c.distancia_sol for c in self.sistema.componentes if c.padre_id == self.sistema.sol.id or c.padre_id is None] + [1])
        r_ini = 40
        r_max = min(w, h) * 0.45

        objetos_dibujar = []
        posiciones = {self.sistema.sol.id: (0, 0, 0)} if self.sistema.sol else {}

        for c in self.sistema.componentes:
            if c.padre_id is None or (self.sistema.sol and c.padre_id == self.sistema.sol.id):
                proporcion = math.sqrt(c.distancia_sol) / math.sqrt(dist_max) if c.distancia_sol > 0 else 0
                r_orbita = r_ini + proporcion * (r_max - r_ini)
                
                if c.distancia_sol > 0:
                    periodo = 365.25 * ((c.distancia_sol / 149.6) ** 1.5)
                    angulo = (self.dias_actuales * 360.0 / periodo) % 360
                else: angulo = 0
                
                if c.id in self.offset_angulos:
                    angulo = (angulo + self.offset_angulos[c.id] * self.anim_offset) % 360

                rad = math.radians(angulo)
                px = r_orbita * math.cos(rad)
                py = r_orbita * math.sin(rad)
                posiciones[c.id] = (px, py, 0)

                puntos_orbita = []
                for a in range(0, 360, 15):
                    ox = r_orbita * math.cos(math.radians(a))
                    oy = r_orbita * math.sin(math.radians(a))
                    ox_s, oy_s, _ = self._proyectar(ox, oy, 0, w, h)
                    puntos_orbita.extend([ox_s, oy_s])
                self.canvas.create_line(puntos_orbita, fill="#1a2a3a", smooth=True, width=1, dash=(2, 4))

        for c in self.sistema.componentes:
            if c.padre_id in posiciones and (not self.sistema.sol or c.padre_id != self.sistema.sol.id):
                padre_pos = posiciones[c.padre_id]
                r_orbita = max(18, c.distancia_sol * 1.5) 
                
                periodo = max(5.0, 365.25 * ((c.distancia_sol / 149.6) ** 1.5))
                angulo = (self.dias_actuales * 360.0 / periodo) % 360
                rad = math.radians(angulo)
                
                px = padre_pos[0] + r_orbita * math.cos(rad)
                py = padre_pos[1] + r_orbita * math.sin(rad)
                posiciones[c.id] = (px, py, 0)

                puntos_orbita = []
                for a in range(0, 360, 20):
                    ox = padre_pos[0] + r_orbita * math.cos(math.radians(a))
                    oy = padre_pos[1] + r_orbita * math.sin(math.radians(a))
                    ox_s, oy_s, _ = self._proyectar(ox, oy, 0, w, h)
                    puntos_orbita.extend([ox_s, oy_s])
                self.canvas.create_line(puntos_orbita, fill="#2a3a4a", smooth=True, width=1, dash=(1, 5))

        if self.foco_id and self.foco_id in posiciones:
            self.cam_target = posiciones[self.foco_id]
        else:
            self.cam_target = (0, 0, 0)

        if self.sistema.sol:
            x_sol, y_sol, z_sol = self._proyectar(0, 0, 0, w, h)
            r_sol = 25 * self.zoom * (800 / (800 + z_sol))
            color_sol = self.sistema.sol.color
            objetos_dibujar.append({'x': x_sol, 'y': y_sol, 'z': z_sol, 'r': r_sol, 'color': color_sol, 'tipo': 'sol'})

        for c in self.sistema.componentes:
            if c.id in posiciones:
                px, py, pz = posiciones[c.id]
                scr_x, scr_y, scr_z = self._proyectar(px, py, pz, w, h)
                
                factor_z = 800 / (800 + scr_z)
                
                if c.tipo in ["Satélite", "Asteroide", "Cometa"]:
                    radio_px = max(1.5, (c.diametro ** 0.2) / 3) * self.zoom * factor_z
                else:
                    radio_px = (max(3, min(15, (c.diametro ** 0.3) / 4)) * self.zoom * factor_z) if c.diametro > 0 else (4 * self.zoom * factor_z)
                
                objetos_dibujar.append({
                    'x': scr_x, 'y': scr_y, 'z': scr_z, 'r': radio_px, 'color': c.color, 'nombre': c.nombre, 'tipo': 'planeta'
                })

        objetos_dibujar.sort(key=lambda obj: obj['z'], reverse=True)

        for obj in objetos_dibujar:
            x, y, r = obj['x'], obj['y'], obj['r']
            if obj['tipo'] == 'sol':
                self.canvas.create_oval(x-r-10, y-r-10, x+r+10, y+r+10, outline="#F39C12", width=1)
                self.canvas.create_oval(x-r, y-r, x+r, y+r, fill=obj['color'], outline="white")
            else:
                self.canvas.create_oval(x-r, y-r, x+r, y+r, fill=obj['color'], outline="white", width=1)
                if r > 2:
                    self.canvas.create_text(x, y - r - 8, text=obj['nombre'], fill="#ecf0f1", font=("Arial", max(6, int(9*self.zoom))))

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema Solar - Menú Principal")
        self.root.geometry("1150x700")
        self.root.configure(bg="#2b2b2b")

        self.sistema = SistemaSolar()
        
        self.zoom = 1.0
        self.offset_x = 0
        self.offset_y = 0
        self.drag_start_x = 0
        self.drag_start_y = 0

        self.modo_edicion = False
        self.cuerpo_editando = None
        self.color_seleccionado = "#00FFFF"
        
        self.lista_ids = []

        self._configurar_scroll_global()
        self._crear_layout()
        self.actualizar_todo()

    def _configurar_scroll_global(self):
        self.main_canvas = tk.Canvas(self.root, bg="#2b2b2b", highlightthickness=0)
        self.main_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self.scrollbar = tk.Scrollbar(self.root, orient=tk.VERTICAL, command=self.main_canvas.yview)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.main_canvas.configure(yscrollcommand=self.scrollbar.set)

        self.contenedor = tk.Frame(self.main_canvas, bg="#2b2b2b")
        self.canvas_window = self.main_canvas.create_window((0, 0), window=self.contenedor, anchor="nw")

        self.main_canvas.bind("<Configure>", self._on_canvas_configure)
        self.contenedor.bind("<Configure>", self._on_contenedor_configure)

        self.root.bind_all("<MouseWheel>", self.scroll_ventana)
        self.root.bind_all("<Button-4>", self.scroll_ventana)
        self.root.bind_all("<Button-5>", self.scroll_ventana)

    def _on_canvas_configure(self, event):
        if event.width > 100: self.main_canvas.itemconfig(self.canvas_window, width=event.width)

    def _on_contenedor_configure(self, event):
        self.main_canvas.configure(scrollregion=self.main_canvas.bbox("all"))

    def scroll_ventana(self, event):
        if event.widget == self.canvas: return "break"
        if event.num == 4 or (hasattr(event, 'delta') and event.delta > 0):
            self.main_canvas.yview_scroll(-1, "units")
        elif event.num == 5 or (hasattr(event, 'delta') and event.delta < 0):
            self.main_canvas.yview_scroll(1, "units")
        return "break"

    def _crear_layout(self):
        # Se agrega height=850 para forzar el scroll global en la ventana
        self.panel_izq = tk.Frame(self.contenedor, bg="#2b2b2b", width=330, height=850)
        self.panel_izq.pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=10)
        self.panel_izq.pack_propagate(False)

        tk.Label(self.panel_izq, text="AGREGAR COMPONENTE", font=("Arial", 12, "bold"), fg="white", bg="#2b2b2b").pack(pady=5)
        
        tk.Label(self.panel_izq, text="Nombre:", fg="white", bg="#2b2b2b").pack(anchor="w")
        self.entry_nombre = tk.Entry(self.panel_izq)
        self.entry_nombre.pack(fill=tk.X, pady=2)

        frame_datos = tk.Frame(self.panel_izq, bg="#2b2b2b"); frame_datos.pack(fill=tk.X, pady=2)
        frame_masa = tk.Frame(frame_datos, bg="#2b2b2b"); frame_masa.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0,2))
        tk.Label(frame_masa, text="Masa (Tierra=1):", fg="white", bg="#2b2b2b").pack(anchor="w")
        self.entry_masa = tk.Entry(frame_masa); self.entry_masa.pack(fill=tk.X)

        frame_diam = tk.Frame(frame_datos, bg="#2b2b2b"); frame_diam.pack(side=tk.RIGHT, fill=tk.X, expand=True, padx=(2,0))
        tk.Label(frame_diam, text="Diámetro (km):", fg="white", bg="#2b2b2b").pack(anchor="w")
        self.entry_diametro = tk.Entry(frame_diam); self.entry_diametro.pack(fill=tk.X)

        tk.Label(self.panel_izq, text="Distancia (Mkm):", fg="white", bg="#2b2b2b").pack(anchor="w")
        self.entry_distancia = tk.Entry(self.panel_izq)
        self.entry_distancia.pack(fill=tk.X, pady=2)

        frame_color = tk.Frame(self.panel_izq, bg="#2B2B2B"); frame_color.pack(fill=tk.X, pady=2)
        tk.Label(frame_color, text="Color:", fg="white", bg="#2b2b2b").pack(side=tk.LEFT)
        self.btn_color = tk.Button(frame_color, text=" ", bg=self.color_seleccionado, command=self.elegir_color)
        self.btn_color.pack(side=tk.RIGHT, fill=tk.X, expand=True, padx=5)

        frame_combos = tk.Frame(self.panel_izq, bg="#2b2b2b"); frame_combos.pack(fill=tk.X, pady=2)
        frame_tipo = tk.Frame(frame_combos, bg="#2b2b2b"); frame_tipo.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0,2))
        tk.Label(frame_tipo, text="Tipo:", fg="white", bg="#2b2b2b").pack(anchor="w")
        self.combo_tipo = ttk.Combobox(frame_tipo, values=["Planeta", "Estrella", "Satélite", "Planeta enano", "Asteroide", "Cometa"], state="readonly")
        self.combo_tipo.current(0)
        self.combo_tipo.bind("<<ComboboxSelected>>", self._actualizar_combo_padre)
        self.combo_tipo.pack(fill=tk.X)

        frame_comp = tk.Frame(frame_combos, bg="#2b2b2b"); frame_comp.pack(side=tk.RIGHT, fill=tk.X, expand=True, padx=(2,0))
        tk.Label(frame_comp, text="Composición:", fg="white", bg="#2b2b2b").pack(anchor="w")
        self.combo_comp = ttk.Combobox(frame_comp, values=["Sólido", "Gaseoso", "Helado", "Rocoso", "Metálico"], state="readonly")
        self.combo_comp.current(0); self.combo_comp.pack(fill=tk.X)

        frame_padre = tk.Frame(self.panel_izq, bg="#2b2b2b"); frame_padre.pack(fill=tk.X, pady=2)
        tk.Label(frame_padre, text="Orbita a:", fg="white", bg="#2b2b2b").pack(side=tk.LEFT)
        self.combo_padre = ttk.Combobox(frame_padre, state="disabled")
        self.combo_padre.pack(side=tk.RIGHT, fill=tk.X, expand=True, padx=5)
        self.combo_padre.set("Sol")

        self.btn_accion = tk.Button(self.panel_izq, text="Agregar al sistema", command=self.ejecutar_accion, bg="green", fg="white", font=("Arial", 10, "bold"))
        self.btn_accion.pack(fill=tk.X, pady=10)

        self.btn_cancelar = tk.Button(self.panel_izq, text="Cancelar Edición", command=self.cancelar_edicion, bg="gray", fg="White", font=("Arial", 10, "bold"))

        tk.Label(self.panel_izq, text="COMPONENTES EN EL SISTEMA", font=("Arial", 12, "bold"), fg="white", bg="#2b2b2b").pack(pady=(5, 5))
        frame_lista = tk.Frame(self.panel_izq, bg="#2b2b2b"); frame_lista.pack(fill=tk.X, pady=2)
        scroll = tk.Scrollbar(frame_lista); scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.lista = tk.Listbox(frame_lista, bg="#1e1e1e", fg="white", font=("Consolas", 10), height=10, yscrollcommand=scroll.set)
        self.lista.pack(side=tk.LEFT, fill=tk.X, expand=True)
        scroll.config(command=self.lista.yview); self.lista.bind("<<ListboxSelect>>", self.mostrar_detalles)

        frame_crud = tk.Frame(self.panel_izq, bg="#2b2b2b"); frame_crud.pack(fill=tk.X, pady=5)
        btn_editar = tk.Button(frame_crud, text="Editar", command=self.preparar_edicion, bg="green", fg="white")
        btn_editar.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=2)
        btn_eliminar = tk.Button(frame_crud, text="Eliminar", command=self.eliminar_seleccionado, bg="red", fg="white")
        btn_eliminar.pack(side=tk.RIGHT, expand=True, fill=tk.X, padx=2)

        # Detalles expandidos (height=18)
        tk.Label(self.panel_izq, text="DETALLES DEL COMPONENTE", font=("Arial", 12, "bold"), fg="white", bg="#2b2b2b").pack(pady=(10, 5))
        
        frame_detalles = tk.Frame(self.panel_izq, bg="#1e1e1e")
        frame_detalles.pack(fill=tk.BOTH, expand=True, pady=5)
        
        scroll_detalles = tk.Scrollbar(frame_detalles)
        scroll_detalles.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.txt_detalles = tk.Text(frame_detalles, height=18, bg="#1e1e1e", fg="cyan", font=("Consolas", 10), state=tk.DISABLED, wrap=tk.WORD, relief=tk.FLAT, yscrollcommand=scroll_detalles.set)
        self.txt_detalles.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        scroll_detalles.config(command=self.txt_detalles.yview)

        self.panel_centro = tk.Frame(self.contenedor, bg="#2b2b2b"); self.panel_centro.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        tk.Label(self.panel_centro, text="VISTA PREVIA 2D", font=("Arial", 11, "bold"), fg="white", bg="#2b2b2b").pack(pady=5)

        self.canvas = tk.Canvas(self.panel_centro, bg="black", width=600, height=550)
        self.canvas.pack(fill=tk.BOTH, expand=True)
        self.canvas.bind("<Configure>", lambda e: self.dibujar_vista())
        self.canvas.bind("<MouseWheel>", self.hacer_zoom)
        self.canvas.bind("<Button-4>", self.hacer_zoom)
        self.canvas.bind("<Button-5>", self.hacer_zoom)
        self.canvas.bind("<ButtonPress-1>", self.iniciar_arrastre)
        self.canvas.bind("<B1-Motion>", self.arrastrar)

        self.frame_botones = tk.Frame(self.panel_centro, bg="#2b2b2b")
        self.frame_botones.pack(side=tk.BOTTOM, fill=tk.X, pady=10)
        
        tk.Button(self.frame_botones, text="Ver gráficas", command=self.abrir_graficas, bg="#3a7bd5", fg="white", font=("Arial", 11, "bold")).pack(side=tk.LEFT, padx=5, expand=True, fill=tk.X)
        tk.Button(self.frame_botones, text="🚀 Simulación 3D", command=self.abrir_simulacion_3d, bg="#8e44ad", fg="white", font=("Arial", 11, "bold")).pack(side=tk.LEFT, padx=5, expand=True, fill=tk.X)
        tk.Button(self.frame_botones, text="Salir", command=self.root.destroy, bg="red", fg="white", font=("Arial", 11, "bold")).pack(side=tk.RIGHT, padx=5, expand=True, fill=tk.X)

    def _actualizar_combo_padre(self, event=None):
        tipo = self.combo_tipo.get()
        if tipo in ["Planeta", "Estrella"]:
            self.combo_padre.config(state="disabled")
            self.combo_padre.set("Sol")
        else:
            self.combo_padre.config(state="readonly")
            padres = ["Sol"] + [c.nombre for c in self.sistema.componentes if c.tipo == "Planeta"]
            self.combo_padre['values'] = padres
            if not self.combo_padre.get() or self.combo_padre.get() not in padres:
                self.combo_padre.set("Sol")

    def elegir_color(self):
        color = colorchooser.askcolor(title="Selecciona un color", initialcolor=self.color_seleccionado)[1]
        if color:
            self.color_seleccionado = color
            self.btn_color.config(bg=self.color_seleccionado)

    def mostrar_detalles(self, event=None):
        seleccion = self.lista.curselection()
        if not seleccion: return
        indice = seleccion[0]
        
        if indice >= len(self.lista_ids): return
        id_sel = self.lista_ids[indice]
        
        cuerpo = None
        if self.sistema.sol is not None and self.sistema.sol.id == id_sel:
            cuerpo = self.sistema.sol
        else:
            cuerpo = next((c for c in self.sistema.componentes if c.id == id_sel), None)
            
        if not cuerpo: return
        
        orbita_a = "Nada"
        if cuerpo.padre_id:
            padre = next((c for c in self.sistema.componentes if c.id == cuerpo.padre_id), None)
            if padre: 
                orbita_a = padre.nombre
            elif self.sistema.sol is not None and cuerpo.padre_id == self.sistema.sol.id: 
                orbita_a = "Sol"
            
        texto = f"NOMBRE: {cuerpo.nombre}\nTIPO: {cuerpo.tipo}\nCOMPOSICIÓN: {cuerpo.composicion}\nMASA: {cuerpo.masa:,.2f} T\nDIÁMETRO: {cuerpo.diametro:,.0f} km\nDISTANCIA: {cuerpo.distancia_sol:,.2f} Mkm\nORBITA A: {orbita_a}"
        self.txt_detalles.config(state=tk.NORMAL)
        self.txt_detalles.delete(1.0, tk.END)
        self.txt_detalles.insert(tk.END, texto)
        self.txt_detalles.config(state=tk.DISABLED)

    def hacer_zoom(self, event):
        if event.num == 4 or event.delta > 0: self.zoom *= 1.1
        elif event.num == 5 or event.delta < 0: self.zoom /= 1.1
        self.zoom = max(0.2, min(self.zoom, 5.0))
        self.dibujar_vista()

    def iniciar_arrastre(self, event):
        self.drag_start_x = event.x; self.drag_start_y = event.y

    def arrastrar(self, event):
        self.offset_x += event.x - self.drag_start_x
        self.offset_y += event.y - self.drag_start_y
        self.drag_start_x = event.x; self.drag_start_y = event.y
        self.dibujar_vista()

    def agregar(self):
        try:
            nombre = self.entry_nombre.get().strip()
            if not nombre: raise ValueError("El nombre no puede estar vacío.")
            masa = float(self.entry_masa.get()); diametro = float(self.entry_diametro.get()); distancia = float(self.entry_distancia.get())
            tipo = self.combo_tipo.get(); composicion = self.combo_comp.get(); color = self.color_seleccionado
            
            padre_nombre = self.combo_padre.get()
            padre_id = self.sistema.sol.id if padre_nombre == "Sol" else next((c.id for c in self.sistema.componentes if c.nombre == padre_nombre), self.sistema.sol.id)

            nuevo = CuerpoCeleste(nombre, masa, tipo, diametro, distancia, color, composicion, padre_id=padre_id)
            self.sistema.agregar_componente(nuevo)
            
            self.entry_nombre.delete(0, tk.END); self.entry_masa.delete(0, tk.END); self.entry_diametro.delete(0, tk.END); self.entry_distancia.delete(0, tk.END)
            self.color_seleccionado = "#00FFFF"; self.btn_color.config(bg=self.color_seleccionado)
            self.actualizar_todo()
        except ValueError as e:
            messagebox.showerror("Error", f"Revisa que Masa, Diámetro y Distancia sean números.\n{e}")

    def abrir_graficas(self): VentanaGraficas(self.root, self.sistema)
    def abrir_simulacion_3d(self): VentanaSimulacion3D(self.root, self.sistema)

    def actualizar_todo(self):
        self.actualizar_lista(); self.dibujar_vista()
        self.txt_detalles.config(state=tk.NORMAL); self.txt_detalles.delete(1.0, tk.END)
        self.txt_detalles.insert(tk.END, "Selecciona un componente de la lista."); self.txt_detalles.config(state=tk.DISABLED)

    def actualizar_lista(self):
        self.lista.delete(0, tk.END)
        self.lista_ids = [] 
        
        if self.sistema.sol is not None:
            self.lista.insert(tk.END, f"[Estrella] {self.sistema.sol.nombre}")
            self.lista.itemconfig(0, {'fg': self.sistema.sol.color})
            self.lista_ids.append(self.sistema.sol.id)
            
        for c in self.sistema.componentes:
            self.lista.insert(tk.END, f"[{c.tipo}] {c.nombre}")
            try: self.lista.itemconfig(tk.END, {'fg': c.color})
            except: pass
            self.lista_ids.append(c.id)

    def dibujar_vista(self):
        self.canvas.delete("all")
        w = self.canvas.winfo_width(); h = self.canvas.winfo_height()
        if w < 50 or h < 50: w, h = 600, 600
        cx = (w / 2) + self.offset_x; cy = (h / 2) + self.offset_y

        r_sol = 25 * self.zoom
        color_sol = self.sistema.sol.color if self.sistema.sol else "yellow"
        self.canvas.create_oval(cx-r_sol, cy-r_sol, cx+r_sol, cy+r_sol, fill=color_sol, outline="orange")
        self.canvas.create_text(cx, cy - r_sol - 10, text="Sol", fill="white", font=("Arial", max(8, int(10*self.zoom)), "bold"))

        if not self.sistema.componentes: return
        dist_max = max([c.distancia_sol for c in self.sistema.componentes if c.padre_id == self.sistema.sol.id or c.padre_id is None] + [1])
        r_ini = 40 * self.zoom; r_max = (min(w, h) * 0.45) * self.zoom
        dias_transcurridos = (datetime.datetime.now() - datetime.datetime(2000, 1, 1)).days

        for c in self.sistema.componentes:
            proporcion_distancia = math.sqrt(c.distancia_sol) / math.sqrt(dist_max)
            r_orbita = r_ini + proporcion_distancia * (r_max - r_ini)
            self.canvas.create_oval(cx-r_orbita, cy-r_orbita, cx+r_orbita, cy+r_orbita, outline="#333333")
            
            if c.distancia_sol > 0:
                periodo_dias = 365.25 * ((c.distancia_sol / 149.6) ** 1.5)
                angulo_actual = (dias_transcurridos * (360.0 / periodo_dias)) % 360
            else: angulo_actual = 0
            
            angulo_rad = math.radians(angulo_actual)
            x = cx + r_orbita * math.cos(angulo_rad); y = cy + r_orbita * math.sin(angulo_rad)
            radio_px = max(3, min(15, (c.diametro ** 0.3) / 4)) * self.zoom if c.diametro > 0 else 4 * self.zoom
            
            self.canvas.create_oval(x-radio_px, y-radio_px, x+radio_px, y+radio_px, fill=c.color, outline="white")
            self.canvas.create_text(x, y - radio_px - 8, text=c.nombre, fill="white", font=("Arial", max(8, int(9*self.zoom))))

    def obtener_seleccionado(self):
        seleccion = self.lista.curselection()
        if not seleccion: return None
        indice = seleccion[0]
        
        if indice >= len(self.lista_ids): return None
        id_sel = self.lista_ids[indice]
        
        if self.sistema.sol is not None and self.sistema.sol.id == id_sel:
            return self.sistema.sol
        return next((c for c in self.sistema.componentes if c.id == id_sel), None)

    def ejecutar_accion(self):
        if self.modo_edicion: self.guardar_edicion()
        else: self.agregar()

    def preparar_edicion(self):
        cuerpo = self.obtener_seleccionado()
        if not cuerpo: return
        if cuerpo.nombre in ["Sol", "Mercurio", "Venus", "Tierra", "Marte", "Júpiter", "Saturno", "Urano", "Neptuno"]:
            messagebox.showerror("Error", "No puedes editar planetas fijos."); return
        
        self.entry_nombre.delete(0, tk.END); self.entry_nombre.insert(0, cuerpo.nombre)
        self.entry_masa.delete(0, tk.END); self.entry_masa.insert(0, str(cuerpo.masa))
        self.entry_diametro.delete(0, tk.END); self.entry_diametro.insert(0, str(cuerpo.diametro))
        self.entry_distancia.delete(0, tk.END); self.entry_distancia.insert(0, str(cuerpo.distancia_sol))
        self.combo_tipo.set(cuerpo.tipo); self.combo_comp.set(cuerpo.composicion)
        
        self._actualizar_combo_padre()
        if cuerpo.padre_id:
            padre = next((c for c in self.sistema.componentes if c.id == cuerpo.padre_id), None)
            if padre: self.combo_padre.set(padre.nombre)
            elif self.sistema.sol is not None and cuerpo.padre_id == self.sistema.sol.id: self.combo_padre.set("Sol")
            
        self.color_seleccionado = cuerpo.color; self.btn_color.config(bg=self.color_seleccionado)
        self.modo_edicion = True; self.cuerpo_editando = cuerpo
        self.btn_accion.config(text="Guardar cambios", bg="orange"); self.btn_cancelar.pack(fill=tk.X, pady=5)

    def cancelar_edicion(self):
        self.modo_edicion = False; self.cuerpo_editando = None
        self.entry_nombre.delete(0, tk.END); self.entry_masa.delete(0, tk.END); self.entry_diametro.delete(0, tk.END); self.entry_distancia.delete(0, tk.END)
        self.color_seleccionado = "#00FFFF"; self.btn_color.config(bg=self.color_seleccionado)
        self.combo_tipo.current(0); self._actualizar_combo_padre()
        self.btn_accion.config(text="Agregar al sistema", bg="green"); self.btn_cancelar.pack_forget()

    def guardar_edicion(self):
        try:
            self.cuerpo_editando.nombre = self.entry_nombre.get().strip()
            self.cuerpo_editando.masa = float(self.entry_masa.get().replace(",", "."))
            self.cuerpo_editando.diametro = float(self.entry_diametro.get().replace(",", "."))
            self.cuerpo_editando.distancia_sol = float(self.entry_distancia.get().replace(",", "."))
            self.cuerpo_editando.tipo = self.combo_tipo.get(); self.cuerpo_editando.composicion = self.combo_comp.get()
            self.cuerpo_editando.color = self.color_seleccionado
            
            padre_nombre = self.combo_padre.get()
            self.cuerpo_editando.padre_id = self.sistema.sol.id if padre_nombre == "Sol" else next((c.id for c in self.sistema.componentes if c.nombre == padre_nombre), self.sistema.sol.id)

            self.sistema.editar_en_bd(self.cuerpo_editando)
            self.cancelar_edicion(); self.actualizar_todo()
        except ValueError: messagebox.showerror("Error", "Datos numéricos inválidos.")

    def eliminar_seleccionado(self):
        cuerpo = self.obtener_seleccionado()
        if not cuerpo: return
        if cuerpo.nombre in ["Sol", "Mercurio", "Venus", "Tierra", "Marte", "Júpiter", "Saturno", "Urano", "Neptuno"]:
            messagebox.showerror("Error", "No puedes eliminar planetas fijos."); return
        if messagebox.askyesno("Confirmar", f"¿Eliminar {cuerpo.nombre}?"):
            self.sistema.eliminar_en_bd(cuerpo.id)
            if cuerpo in self.sistema.componentes: self.sistema.componentes.remove(cuerpo)
            self.actualizar_todo()

if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()
