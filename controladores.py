import sqlite3
from modelos import MateriaPrima, MaquinaTextil, ProductoTextil, OrdenProduccion, EmpleadoProduccion, ClienteMayorista


class BaseController:
    def __init__(self, db_name="textilpro.db"):
        self.db_name = db_name

    def conectar(self):
        return sqlite3.connect(self.db_name)

    def ejecutar_consulta(self, consulta, parametros=()):
        try:
            conn = self.conectar()
            cursor = conn.cursor()
            cursor.execute(consulta, parametros)
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error: {e}")
            return False

    def obtener_datos(self, consulta, parametros=()):
        try:
            conn = self.conectar()
            cursor = conn.cursor()
            cursor.execute(consulta, parametros)
            resultados = cursor.fetchall()
            conn.close()
            return resultados
        except Exception as e:
            print(f"Error: {e}")
            return []


class ControladorMateriasPrimas(BaseController):
    def guardar(self, datos):
        consulta = """
        INSERT OR REPLACE INTO materias_primas 
        (codigo, descripcion, tipo, unidad_medida, caracteristicas, proveedor, pais_origen, precio, stock_minimo)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """
        return self.ejecutar_consulta(consulta, (
            datos['codigo'], datos['descripcion'], datos['tipo'], datos['unidad'],
            datos['caracteristicas'], datos['proveedor'], datos['pais'],
            float(datos['precio']) if datos['precio'] else 0,
            int(datos['stock_minimo']) if datos['stock_minimo'] else 0
        ))

    def listar(self):
        consulta = "SELECT * FROM materias_primas"
        resultados = self.obtener_datos(consulta)
        materias = []
        for r in resultados:
            mp = MateriaPrima(r[0], r[1], r[2], r[3])
            mp.set_caracteristicas(r[4] or "")
            mp.set_proveedor(r[5] or "")
            mp.set_pais_origen(r[6] or "")
            mp.set_precio(r[7] or 0)
            mp.set_stock_minimo(r[8] or 0)
            materias.append(mp)
        return materias

    def buscar_por_codigo(self, codigo):
        consulta = "SELECT * FROM materias_primas WHERE codigo = ?"
        r = self.obtener_datos(consulta, (codigo,))
        if r:
            r = r[0]
            mp = MateriaPrima(r[0], r[1], r[2], r[3])
            mp.set_caracteristicas(r[4] or "")
            mp.set_proveedor(r[5] or "")
            mp.set_pais_origen(r[6] or "")
            mp.set_precio(r[7] or 0)
            mp.set_stock_minimo(r[8] or 0)
            return mp
        return None

    def eliminar(self, codigo):
        return self.ejecutar_consulta("DELETE FROM materias_primas WHERE codigo = ?", (codigo,))


class ControladorMaquinas(BaseController):
    def guardar(self, datos):
        consulta = """
        INSERT OR REPLACE INTO maquinas 
        (serie, tipo, marca, modelo, anio, capacidad, consumo, ubicacion, estado, ultimo_mantenimiento)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """
        return self.ejecutar_consulta(consulta, (
            datos['serie'], datos['tipo'], datos['marca'], datos['modelo'],
            int(datos['anio']) if datos['anio'] else 2000,
            float(datos['capacidad']) if datos['capacidad'] else 0,
            float(datos['consumo']) if datos['consumo'] else 0,
            datos['ubicacion'], datos['estado'], datos['ultimo_mantenimiento']
        ))

    def listar(self):
        consulta = "SELECT * FROM maquinas"
        resultados = self.obtener_datos(consulta)
        maquinas = []
        for r in resultados:
            m = MaquinaTextil(r[0], r[1], r[2], r[3])
            m.set_anio(r[4] or 2000)
            m.set_capacidad(r[5] or 0)
            m.set_consumo(r[6] or 0)
            m.set_ubicacion(r[7] or "")
            m.set_estado(r[8] or "Activo")
            m.set_ultimo_mantenimiento(r[9] or "")
            maquinas.append(m)
        return maquinas


class ControladorProductos(BaseController):
    def guardar(self, datos):
        consulta = """
        INSERT OR REPLACE INTO productos 
        (codigo, nombre, categoria, subcategoria, composicion, dimensiones, peso, colores, tiempo_estandar, costo_objetivo)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """
        return self.ejecutar_consulta(consulta, (
            datos['codigo'], datos['nombre'], datos['categoria'], datos['subcategoria'],
            datos['composicion'], datos['dimensiones'],
            float(datos['peso']) if datos['peso'] else 0,
            datos['colores'],
            int(datos['tiempo_estandar']) if datos['tiempo_estandar'] else 0,
            float(datos['costo_objetivo']) if datos['costo_objetivo'] else 0
        ))

    def listar(self):
        consulta = "SELECT * FROM productos"
        resultados = self.obtener_datos(consulta)
        productos = []
        for r in resultados:
            p = ProductoTextil(r[0], r[1], r[2])
            p.set_subcategoria(r[3] or "")
            p.set_composicion(r[4] or "")
            p.set_dimensiones(r[5] or "")
            p.set_peso(r[6] or 0)
            p.set_colores(r[7] or "")
            p.set_tiempo_estandar(r[8] or 0)
            p.set_costo_objetivo(r[9] or 0)
            productos.append(p)
        return productos


class ControladorOrdenesProduccion(BaseController):
    def guardar(self, datos):
        consulta = """
        INSERT OR REPLACE INTO ordenes_produccion 
        (numero, fecha_emision, cliente, producto, cantidad, especificaciones, fecha_entrega, prioridad, estado)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """
        return self.ejecutar_consulta(consulta, (
            datos['numero'], datos['fecha_emision'], datos['cliente'], datos['producto'],
            int(datos['cantidad']) if datos['cantidad'] else 0,
            datos['especificaciones'], datos['fecha_entrega'], datos['prioridad'], datos['estado']
        ))

    def listar(self):
        consulta = "SELECT * FROM ordenes_produccion"
        return self.obtener_datos(consulta)


class ControladorEmpleados(BaseController):
    def guardar(self, datos):
        consulta = """
        INSERT OR REPLACE INTO empleados 
        (numero, documento, nombres, apellidos, especialidad, nivel, area, turno, fecha_contratacion, productividad, telefono, email)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """
        return self.ejecutar_consulta(consulta, (
            datos['numero'], datos['documento'], datos['nombres'], datos['apellidos'],
            datos['especialidad'], datos['nivel'], datos['area'], datos['turno'],
            datos['fecha_contratacion'],
            float(datos['productividad']) if datos['productividad'] else 0,
            datos['telefono'], datos['email']
        ))

    def listar(self):
        consulta = "SELECT * FROM empleados"
        resultados = self.obtener_datos(consulta)
        empleados = []
        for r in resultados:
            e = EmpleadoProduccion(r[1], r[2], r[3], r[0], r[4])
            e.set_nivel(r[5] or "Junior")
            e.set_area(r[6] or "")
            e.set_turno(r[7] or "Diurno")
            e.set_fecha_contratacion(r[8] or "")
            e.set_productividad(r[9] or 0)
            e.set_telefono(r[10] or "")
            e.set_email(r[11] or "")
            empleados.append(e)
        return empleados


class ControladorClientes(BaseController):
    def guardar(self, datos):
        consulta = """
        INSERT OR REPLACE INTO clientes 
        (codigo, razon_social, ruc, direccion, telefono, email, contacto, limite_credito, condiciones_pago, categoria)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """
        return self.ejecutar_consulta(consulta, (
            datos['codigo'], datos['razon_social'], datos['ruc'], datos['direccion'],
            datos['telefono'], datos['email'], datos['contacto'],
            float(datos['limite_credito']) if datos['limite_credito'] else 0,
            datos['condiciones_pago'], datos['categoria']
        ))

    def listar(self):
        consulta = "SELECT * FROM clientes"
        return self.obtener_datos(consulta)


def inicializar_base_datos_textil():
    """Crea todas las tablas necesarias"""
    try:
        conn = sqlite3.connect("textilpro.db")
        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS materias_primas (
            codigo TEXT PRIMARY KEY,
            descripcion TEXT NOT NULL,
            tipo TEXT,
            unidad_medida TEXT,
            caracteristicas TEXT,
            proveedor TEXT,
            pais_origen TEXT,
            precio REAL,
            stock_minimo INTEGER
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS maquinas (
            serie TEXT PRIMARY KEY,
            tipo TEXT,
            marca TEXT,
            modelo TEXT,
            anio INTEGER,
            capacidad REAL,
            consumo REAL,
            ubicacion TEXT,
            estado TEXT,
            ultimo_mantenimiento TEXT
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            codigo TEXT PRIMARY KEY,
            nombre TEXT NOT NULL,
            categoria TEXT,
            subcategoria TEXT,
            composicion TEXT,
            dimensiones TEXT,
            peso REAL,
            colores TEXT,
            tiempo_estandar INTEGER,
            costo_objetivo REAL
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS ordenes_produccion (
            numero TEXT PRIMARY KEY,
            fecha_emision TEXT,
            cliente TEXT,
            producto TEXT,
            cantidad INTEGER,
            especificaciones TEXT,
            fecha_entrega TEXT,
            prioridad TEXT,
            estado TEXT
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS empleados (
            numero TEXT PRIMARY KEY,
            documento TEXT,
            nombres TEXT,
            apellidos TEXT,
            especialidad TEXT,
            nivel TEXT,
            area TEXT,
            turno TEXT,
            fecha_contratacion TEXT,
            productividad REAL,
            telefono TEXT,
            email TEXT
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS clientes (
            codigo TEXT PRIMARY KEY,
            razon_social TEXT,
            ruc TEXT,
            direccion TEXT,
            telefono TEXT,
            email TEXT,
            contacto TEXT,
            limite_credito REAL,
            condiciones_pago TEXT,
            categoria TEXT
        )
        """)

        conn.commit()
        conn.close()
        return True
    except Exception as e:
        print(f"Error: {e}")
        return False