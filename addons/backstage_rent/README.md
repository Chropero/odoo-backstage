# BackStage Rent · Módulo de alquileres para Odoo

**Alumno/a:** *CHRISTIAN ROPERO AYORA* · SGE · 2.º DAM · IES El Majuelo

## Apartado 0 · Mi instalación de Odoo

> Sustituye todo lo que está en *cursiva* y borra las líneas que empiezan por `>`. Escribe con tus palabras.

### 1. Mi equipo, el sistema operativo y la base de datos

| | |
|---|---|
| Sistema operativo de mi equipo | *Windows 11 con WSL y Ubuntu…* |
| Sistema operativo dentro del contenedor de Odoo | *Ubuntu 24.04.5 LTS* |
| Gestor de base de datos y versión | *psql (PostgreSQL) 16.16 (Debian 16.16-1.pgdg13+1)* | 
| Versión de Odoo y puerto | *image: odoo:19.0  ports:"8069:8069"* |

*Utilizamos docker para utilizarlo como si fuese una maquina virtual y asi no trasteamos en el equipo fisico, esto nos permite poder hacer pruebas, aprender, etc. sin necesidad de hacerlo en nuestro equipo.*

### 2. Arquitectura

> Completa el esquema con los datos de tu `docker-compose.yml`.

```text
Navegador ──puerto 8089──▶ contenedor odoo ──▶ contenedor db
                                   │                          │
                            volumen odoo_web_data            volumen odoo_db_data
```

*(Cliente (navegador)): es como la interfaz grafica donde el usuario entra y puede usar los modulos
(Servidor aplicaciones (odoo)): es donde conecta lo que pide el usuario con la base de datos ademas de ejecutar la logica del negocio
(Capa de datos (PostgreSQL)): es la base de datos, donde se almacenan los datos*

### 3. Comprobación y copia de seguridad

![docker compose ps](docs/ps.png)

*En la captura te dice la informacion basica de nuestro docker, como por ejemplo: la version, la base de datos, el estado, los puertos, etc*

*Copia de seguridad: backstage_2026-11-25_14-51-39.zip Size:2,50MB guardado en: P:\2ºDAM\sge_python (fuera del repositorio en mi equipo)*

### 4. Licencia

*Odoo Community es la versión de código abierto y gratuita, y Odoo Enterprise es una versión comercial que va mas enfocada a algo mas profesional o para empresas y que ademas tendra mas funciones adicionales que seguramente tendra algun coste economico o suscripcion.

La licencia LGPL-3 que hemos indicado en el archivo __manifest__.py permite utilizar, estudiar, modificar y distribuir nuestro módulo, respetando las condiciones de dicha licencia. También permite su integración con otros programas que utilicen licencias diferentes.*

### 5. Incidencias

| Issue | Problema | Causa | Solución |
|---|---|---|---|
| *[#1](enlace a la issue)* | | | |


## Apartado 1 · Mi módulo `backstage_rent`


### 1. Modelos y campos

#### `backstage.equipo`

| Campo | Tipo | Para qué sirve |
|---|---|---|
| `name` | `Char` | Guarda el nombre del equipo. |
| `categoria` | `Selection` | Permite elegir la categoría del equipo. |
| `precio_dia` | `Float` | Guarda el precio del alquiler por día. |
| `estado` | `Selection` | Indica si el equipo está disponible, alquilado o en reparación. |
| `fecha_compra` | `Date` | Guarda la fecha en que se compró el equipo. |
| `notas` | `Text` | Permite añadir información sobre el equipo. |
| `active` | `Boolean` | Indica si el equipo está activo. |
| `imagen` | `Image` | Guarda una foto del equipo. |
| `alquiler_ids` | `One2many` | Muestra los alquileres relacionados con ese equipo. |
| *(los demás campos que tengas)* | | |

#### `backstage.alquiler`

| Campo | Tipo | Para qué sirve |
|---|---|---|
| `equipo_id` | `Many2one` | Indica qué equipo se alquila. |
| `cliente_id` | `Many2one` | Indica quién alquila el equipo. |
| `fecha_inicio` | `Date` | Guarda el primer día del alquiler. |
| `fecha_fin` | `Date` | Guarda el último día del alquiler. |
| `estado` | `Selection` | Indica si el alquiler está en presupuesto, en curso o devuelto. |
| `precio_dia` | `Float` | Muestra el precio diario del equipo seleccionado. |
| `dias` | `Integer` | Guarda el número de días del alquiler. |
| `total` | `Float` | Guarda el importe total del alquiler. |

### 2. Cómo se calcula el total

*El método `_compute_total` calcula cuántos días dura el alquiler, contando desde la fecha de inicio hasta la fecha de fin. Después multiplica los días por el precio diario del equipo. `@api.depends` hace que Odoo vuelva a calcular los valores cuando cambian las fechas o el precio del equipo.*

```python
# pega aquí tu método _compute_total
@api.depends('fecha_inicio', 'fecha_fin', 'equipo_id.precio_dia')
def _compute_total(self):
    for alquiler in self:
        if alquiler.fecha_inicio and alquiler.fecha_fin:
            alquiler.dias = (alquiler.fecha_fin - alquiler.fecha_inicio).days + 1
        else:
            alquiler.dias = 0
        alquiler.total = alquiler.dias * alquiler.equipo_id.precio_dia
```

### 3. Consultas con `odoo shell`

```python
# ====== MIS TRES CONSULTAS =======
# 1. (que quiero saber, con mis palabras) 
# Quiero saber que camaras estan disponibles para alquilar:
equipos.search([('categoria', '=', 'camara'), ('estado', '=', 'disponible')]).mapped('name')
# ['Sony FX3']

# 2. (que quiero saber, con mis palabras)
# quiero saber cuantos alquileres no estan en estado de presupuesto
alquileres.search_count([('estado', '!=', 'presupuesto')])
# 3

# 3. (que quiero saber, con mis palabras)
# quiero saber el importe de los alquileres de los clientes que el nombre contenga la palabra "bodas"
alquileres.search([('cliente_id.name', 'ilike', 'bodas')]).mapped('total')
# [350.0]
```

### 4. Capturas

![Catálogo de equipos](docs/catalogo.png)


![Formulario de un alquiler con su total](docs/alquiler.png)

