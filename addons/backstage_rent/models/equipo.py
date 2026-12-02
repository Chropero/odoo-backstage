from odoo import models, fields    # Trae de odoo las herramientas que se van a usar:
                                    # models: para crear modelos de datos (tablas)
                                    # fields: tipos de campo (las columnas de la tabla)          


class Equipo(models.Model):         #Creamos la clase Equipo. El models.Model indica que
                                    #esta clase hereda de Model (un modelo con tablas en una 
                                    #base de datos)
    _name = 'backstage.equipo'              # Es el nombre tecnico del modelo. Odoo crea
                                            # en PostgreSQL la tabla llamada backstage_equipo
    _description = 'Equipo audiovisual'     # Un nombre legible para las personas.

    name = fields.Char(string='Nombre', required=True)
    categoria = fields.Selection([
        ('camara', 'Cámara'),
        ('luz', 'Iluminación'),
        ('sonido', 'Sonido'),
        ('dron', 'Dron'),
    ], string='Categoría', required=True)
    precio_dia = fields.Float(string='Precio por día')
    estado = fields.Selection([
        ('disponible', 'Disponible'),
        ('alquilado', 'Alquilado'),
        ('reparacion', 'En el taller'),
    ], string='Estado', default='disponible')
    #Reto
    fecha_compra = fields.Date(string='Fecha Compra', required=True)
    notas = fields.Text(string='Notas')

    #Extra
    active = fields.Boolean(string='Activo', default=True)

    imagen = fields.Image(string='Foto', max_width=1024, max_height=1024)

    alquiler_ids = fields.One2many('backstage.alquiler', 'equipo_id', string='Alquileres')  # Un equipo puede tener muchos alquileres
    # Esto se lee asi: los alquileres cuyo equipo_id es este equipo. Odoo simplemente los esta buscando