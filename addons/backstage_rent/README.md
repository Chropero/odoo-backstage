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
