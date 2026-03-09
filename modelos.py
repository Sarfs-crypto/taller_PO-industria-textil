class Persona:
    """Clase base para personas en el sistema"""

    def __init__(self, documento, nombres, apellidos):
        self.__documento = documento
        self.__nombres = nombres
        self.__apellidos = apellidos
        self.__telefono = ""
        self.__email = ""

    # Getters y Setters
    def get_documento(self):
        return self.__documento

    def set_documento(self, documento):
        if documento and len(documento) >= 5:
            self.__documento = documento
            return True
        return False

    def get_nombres(self):
        return self.__nombres

    def set_nombres(self, nombres):
        if nombres and len(nombres) >= 2:
            self.__nombres = nombres
            return True
        return False

    def get_apellidos(self):
        return self.__apellidos

    def set_apellidos(self, apellidos):
        if apellidos and len(apellidos) >= 2:
            self.__apellidos = apellidos
            return True
        return False

    def get_telefono(self):
        return self.__telefono

    def set_telefono(self, telefono):
        self.__telefono = telefono

    def get_email(self):
        return self.__email

    def set_email(self, email):
        if "@" in email and "." in email:
            self.__email = email
            return True
        return False

    def nombre_completo(self):
        return f"{self.__nombres} {self.__apellidos}"

    def __str__(self):
        return f"{self.__documento} - {self.nombre_completo()}"


class MateriaPrima:
    """Materias primas para producción textil"""

    def __init__(self, codigo, descripcion, tipo, unidad_medida):
        self.__codigo = codigo
        self.__descripcion = descripcion
        self.__tipo = tipo
        self.__unidad_medida = unidad_medida
        self.__caracteristicas = ""
        self.__proveedor = ""
        self.__pais_origen = ""
        self.__precio = 0.0
        self.__stock_minimo = 0
        self.__stock_actual = 0

    # Getters
    def get_codigo(self):
        return self.__codigo

    def get_descripcion(self):
        return self.__descripcion

    def get_tipo(self):
        return self.__tipo

    def get_unidad_medida(self):
        return self.__unidad_medida

    def get_caracteristicas(self):
        return self.__caracteristicas

    def get_proveedor(self):
        return self.__proveedor

    def get_pais_origen(self):
        return self.__pais_origen

    def get_precio(self):
        return self.__precio

    def get_stock_minimo(self):
        return self.__stock_minimo

    def get_stock_actual(self):
        return self.__stock_actual

    # Setters
    def set_codigo(self, codigo):
        self.__codigo = codigo

    def set_descripcion(self, desc):
        self.__descripcion = desc

    def set_tipo(self, tipo):
        self.__tipo = tipo

    def set_unidad_medida(self, uni):
        self.__unidad_medida = uni

    def set_caracteristicas(self, carac):
        self.__caracteristicas = carac

    def set_proveedor(self, prov):
        self.__proveedor = prov

    def set_pais_origen(self, pais):
        self.__pais_origen = pais

    def set_precio(self, precio):
        try:
            self.__precio = float(precio)
            return True
        except:
            return False

    def set_stock_minimo(self, stock):
        try:
            self.__stock_minimo = int(stock)
            return True
        except:
            return False

    def set_stock_actual(self, stock):
        try:
            self.__stock_actual = int(stock)
            return True
        except:
            return False


class MaquinaTextil:
    """Máquinas para producción textil"""

    def __init__(self, numero_serie, tipo, marca, modelo):
        self.__serie = numero_serie
        self.__tipo = tipo
        self.__marca = marca
        self.__modelo = modelo
        self.__anio = 2000
        self.__capacidad = 0.0
        self.__consumo = 0.0
        self.__ubicacion = ""
        self.__estado = "Activo"
        self.__ultimo_mantenimiento = ""

    # Getters
    def get_serie(self):
        return self.__serie

    def get_tipo(self):
        return self.__tipo

    def get_marca(self):
        return self.__marca

    def get_modelo(self):
        return self.__modelo

    def get_anio(self):
        return self.__anio

    def get_capacidad(self):
        return self.__capacidad

    def get_consumo(self):
        return self.__consumo

    def get_ubicacion(self):
        return self.__ubicacion

    def get_estado(self):
        return self.__estado

    def get_ultimo_mantenimiento(self):
        return self.__ultimo_mantenimiento

    # Setters
    def set_serie(self, serie):
        self.__serie = serie

    def set_tipo(self, tipo):
        self.__tipo = tipo

    def set_marca(self, marca):
        self.__marca = marca

    def set_modelo(self, modelo):
        self.__modelo = modelo

    def set_anio(self, anio):
        try:
            self.__anio = int(anio)
            return True
        except:
            return False

    def set_capacidad(self, cap):
        try:
            self.__capacidad = float(cap)
            return True
        except:
            return False

    def set_consumo(self, cons):
        try:
            self.__consumo = float(cons)
            return True
        except:
            return False

    def set_ubicacion(self, ubi):
        self.__ubicacion = ubi

    def set_estado(self, est):
        self.__estado = est

    def set_ultimo_mantenimiento(self, fecha):
        self.__ultimo_mantenimiento = fecha


class ProductoTextil:
    """Productos textiles terminados"""

    def __init__(self, codigo, nombre, categoria):
        self.__codigo = codigo
        self.__nombre = nombre
        self.__categoria = categoria
        self.__subcategoria = ""
        self.__composicion = ""
        self.__dimensiones = ""
        self.__peso = 0.0
        self.__colores = ""
        self.__tiempo_estandar = 0
        self.__costo_objetivo = 0.0

    # Getters
    def get_codigo(self):
        return self.__codigo

    def get_nombre(self):
        return self.__nombre

    def get_categoria(self):
        return self.__categoria

    def get_subcategoria(self):
        return self.__subcategoria

    def get_composicion(self):
        return self.__composicion

    def get_dimensiones(self):
        return self.__dimensiones

    def get_peso(self):
        return self.__peso

    def get_colores(self):
        return self.__colores

    def get_tiempo_estandar(self):
        return self.__tiempo_estandar

    def get_costo_objetivo(self):
        return self.__costo_objetivo

    # Setters
    def set_codigo(self, cod):
        self.__codigo = cod

    def set_nombre(self, nom):
        self.__nombre = nom

    def set_categoria(self, cat):
        self.__categoria = cat

    def set_subcategoria(self, sub):
        self.__subcategoria = sub

    def set_composicion(self, comp):
        self.__composicion = comp

    def set_dimensiones(self, dim):
        self.__dimensiones = dim

    def set_peso(self, peso):
        try:
            self.__peso = float(peso)
            return True
        except:
            return False

    def set_colores(self, col):
        self.__colores = col

    def set_tiempo_estandar(self, tiempo):
        try:
            self.__tiempo_estandar = int(tiempo)
            return True
        except:
            return False

    def set_costo_objetivo(self, costo):
        try:
            self.__costo_objetivo = float(costo)
            return True
        except:
            return False


class OrdenProduccion:
    """Órdenes de producción"""

    def __init__(self, numero, fecha_emision, cliente, producto, cantidad):
        self.__numero = numero
        self.__fecha_emision = fecha_emision
        self.__cliente = cliente
        self.__producto = producto
        self.__cantidad = cantidad
        self.__especificaciones = ""
        self.__fecha_entrega = ""
        self.__prioridad = "Normal"
        self.__estado = "Pendiente"

    # Getters
    def get_numero(self):
        return self.__numero

    def get_fecha_emision(self):
        return self.__fecha_emision

    def get_cliente(self):
        return self.__cliente

    def get_producto(self):
        return self.__producto

    def get_cantidad(self):
        return self.__cantidad

    def get_especificaciones(self):
        return self.__especificaciones

    def get_fecha_entrega(self):
        return self.__fecha_entrega

    def get_prioridad(self):
        return self.__prioridad

    def get_estado(self):
        return self.__estado

    # Setters
    def set_numero(self, num):
        self.__numero = num

    def set_fecha_emision(self, fec):
        self.__fecha_emision = fec

    def set_cliente(self, cli):
        self.__cliente = cli

    def set_producto(self, prod):
        self.__producto = prod

    def set_cantidad(self, cant):
        try:
            self.__cantidad = int(cant)
            return True
        except:
            return False

    def set_especificaciones(self, esp):
        self.__especificaciones = esp

    def set_fecha_entrega(self, fec):
        self.__fecha_entrega = fec

    def set_prioridad(self, pri):
        self.__prioridad = pri

    def set_estado(self, est):
        self.__estado = est


class EmpleadoProduccion(Persona):
    """Empleados de producción (hereda de Persona)"""

    def __init__(self, documento, nombres, apellidos, numero_empleado, especialidad):
        super().__init__(documento, nombres, apellidos)
        self.__numero = numero_empleado
        self.__especialidad = especialidad
        self.__nivel = "Junior"
        self.__area = ""
        self.__turno = "Diurno"
        self.__fecha_contratacion = ""
        self.__productividad = 0.0

    # Getters
    def get_numero(self):
        return self.__numero

    def get_especialidad(self):
        return self.__especialidad

    def get_nivel(self):
        return self.__nivel

    def get_area(self):
        return self.__area

    def get_turno(self):
        return self.__turno

    def get_fecha_contratacion(self):
        return self.__fecha_contratacion

    def get_productividad(self):
        return self.__productividad

    # Setters
    def set_numero(self, num):
        self.__numero = num

    def set_especialidad(self, esp):
        self.__especialidad = esp

    def set_nivel(self, niv):
        self.__nivel = niv

    def set_area(self, area):
        self.__area = area

    def set_turno(self, turno):
        self.__turno = turno

    def set_fecha_contratacion(self, fec):
        self.__fecha_contratacion = fec

    def set_productividad(self, prod):
        try:
            self.__productividad = float(prod)
            return True
        except:
            return False


class ClienteMayorista:
    """Clientes mayoristas"""

    def __init__(self, codigo, razon_social, ruc):
        self.__codigo = codigo
        self.__razon_social = razon_social
        self.__ruc = ruc
        self.__direccion = ""
        self.__telefono = ""
        self.__email = ""
        self.__contacto = ""
        self.__limite_credito = 0.0
        self.__condiciones_pago = ""
        self.__categoria = ""

    # Getters
    def get_codigo(self):
        return self.__codigo

    def get_razon_social(self):
        return self.__razon_social

    def get_ruc(self):
        return self.__ruc

    def get_direccion(self):
        return self.__direccion

    def get_telefono(self):
        return self.__telefono

    def get_email(self):
        return self.__email

    def get_contacto(self):
        return self.__contacto

    def get_limite_credito(self):
        return self.__limite_credito

    def get_condiciones_pago(self):
        return self.__condiciones_pago

    def get_categoria(self):
        return self.__categoria

    # Setters
    def set_codigo(self, cod):
        self.__codigo = cod

    def set_razon_social(self, rs):
        self.__razon_social = rs

    def set_ruc(self, ruc):
        self.__ruc = ruc

    def set_direccion(self, dir):
        self.__direccion = dir

    def set_telefono(self, tel):
        self.__telefono = tel

    def set_email(self, email):
        if "@" in email and "." in email:
            self.__email = email
            return True
        return False

    def set_contacto(self, con):
        self.__contacto = con

    def set_limite_credito(self, lim):
        try:
            self.__limite_credito = float(lim)
            return True
        except:
            return False

    def set_condiciones_pago(self, cond):
        self.__condiciones_pago = cond

    def set_categoria(self, cat):
        self.__categoria = cat