# -*- coding: utf-8 -*-
import base64
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError

Product = env["product.template"].sudo()
PublicCategory = env["product.public.category"].sudo()

def descargar_imagen(url):
    """
    Descarga una imagen desde URL y la convierte a base64 para Odoo.
    """
    try:
        req = Request(
            url,
            headers={
                "User-Agent": "Mozilla/5.0"
            }
        )
        with urlopen(req, timeout=30) as response:
            content_type = response.headers.get("Content-Type", "")
            data = response.read()

            if not data:
                print("Imagen vacía:", url)
                return False

            if "image" not in content_type:
                print("El enlace no devolvió imagen:", url, content_type)
                return False

            return base64.b64encode(data)

    except HTTPError as e:
        print("Error HTTP descargando imagen:", url, e)
        return False
    except URLError as e:
        print("Error URL descargando imagen:", url, e)
        return False
    except Exception as e:
        print("Error inesperado descargando imagen:", url, e)
        return False


def obtener_categoria(nombre):
    """
    Crea o busca una categoría pública de eCommerce.
    """
    categoria = PublicCategory.search([("name", "=", nombre)], limit=1)
    if not categoria:
        categoria = PublicCategory.create({
            "name": nombre
        })
        print("Categoría creada:", nombre)
    return categoria


productos = [
    {
        "codigo": "TEC-LAP-002",
        "nombre": "Laptop Ultrabook 15",
        "precio": 2899.00,
        "categoria": "Tecnología",
        "descripcion": "Laptop moderna para estudios, oficina, programación y navegación diaria.",
        "imagen": "https://loremflickr.com/900/700/laptop?lock=101"
    },
    {
        "codigo": "TEC-LAP-003",
        "nombre": "Laptop Gamer Ryzen",
        "precio": 4299.00,
        "categoria": "Tecnología",
        "descripcion": "Equipo de alto rendimiento para videojuegos, edición y trabajos exigentes.",
        "imagen": "https://loremflickr.com/900/700/gaming,laptop?lock=102"
    },
    {
        "codigo": "ACC-KEY-002",
        "nombre": "Teclado RGB Mecánico",
        "precio": 189.00,
        "categoria": "Accesorios",
        "descripcion": "Teclado mecánico con iluminación RGB ideal para estudio, oficina y gaming.",
        "imagen": "https://loremflickr.com/900/700/keyboard?lock=103"
    },
    {
        "codigo": "ACC-MOU-002",
        "nombre": "Mouse Gamer RGB",
        "precio": 89.00,
        "categoria": "Accesorios",
        "descripcion": "Mouse ergonómico con sensor preciso y luces RGB.",
        "imagen": "https://loremflickr.com/900/700/computer,mouse?lock=104"
    },
    {
        "codigo": "TEC-MON-002",
        "nombre": "Monitor Curvo 27 pulgadas",
        "precio": 899.00,
        "categoria": "Tecnología",
        "descripcion": "Monitor curvo Full HD para trabajo, clases virtuales y entretenimiento.",
        "imagen": "https://loremflickr.com/900/700/monitor,computer?lock=105"
    },
    {
        "codigo": "ACC-AUD-002",
        "nombre": "Audífonos Gamer con Micrófono",
        "precio": 159.00,
        "categoria": "Accesorios",
        "descripcion": "Audífonos cómodos con micrófono para reuniones, clases y juegos.",
        "imagen": "https://loremflickr.com/900/700/headphones?lock=106"
    },
    {
        "codigo": "TEC-CEL-001",
        "nombre": "Smartphone Android 128GB",
        "precio": 1199.00,
        "categoria": "Tecnología",
        "descripcion": "Celular moderno con buena cámara, memoria amplia y batería duradera.",
        "imagen": "https://loremflickr.com/900/700/smartphone?lock=107"
    },
    {
        "codigo": "TEC-TAB-001",
        "nombre": "Tablet para Estudiantes",
        "precio": 749.00,
        "categoria": "Tecnología",
        "descripcion": "Tablet ligera para lectura, clases virtuales, apuntes y navegación.",
        "imagen": "https://loremflickr.com/900/700/tablet?lock=108"
    },
    {
        "codigo": "ACC-WAT-001",
        "nombre": "Smartwatch Deportivo",
        "precio": 229.00,
        "categoria": "Accesorios",
        "descripcion": "Reloj inteligente para actividad física, notificaciones y control diario.",
        "imagen": "https://loremflickr.com/900/700/smartwatch?lock=109"
    },
    {
        "codigo": "EST-MOC-002",
        "nombre": "Mochila Universitaria Antirrobo",
        "precio": 139.00,
        "categoria": "Oficina y estudio",
        "descripcion": "Mochila resistente con compartimento para laptop y accesorios.",
        "imagen": "https://loremflickr.com/900/700/backpack?lock=110"
    },
    {
        "codigo": "EST-SIL-001",
        "nombre": "Silla Ergonómica de Escritorio",
        "precio": 499.00,
        "categoria": "Oficina y estudio",
        "descripcion": "Silla cómoda para estudiar, trabajar y programar por varias horas.",
        "imagen": "https://loremflickr.com/900/700/office,chair?lock=111"
    },
    {
        "codigo": "EST-LAM-001",
        "nombre": "Lámpara LED de Escritorio",
        "precio": 79.00,
        "categoria": "Oficina y estudio",
        "descripcion": "Lámpara LED regulable para escritorio, lectura y estudio nocturno.",
        "imagen": "https://loremflickr.com/900/700/desk,lamp?lock=112"
    },
    {
        "codigo": "EST-CUA-001",
        "nombre": "Cuaderno Ejecutivo A5",
        "precio": 24.90,
        "categoria": "Oficina y estudio",
        "descripcion": "Cuaderno elegante para apuntes universitarios, reuniones y planificación.",
        "imagen": "https://loremflickr.com/900/700/notebook?lock=113"
    },
    {
        "codigo": "EST-BOT-001",
        "nombre": "Botella Térmica Acero 750ml",
        "precio": 49.90,
        "categoria": "Oficina y estudio",
        "descripcion": "Botella térmica reutilizable para estudiantes y trabajadores.",
        "imagen": "https://loremflickr.com/900/700/water,bottle?lock=114"
    },
    {
        "codigo": "EST-CAL-001",
        "nombre": "Calculadora Científica",
        "precio": 69.90,
        "categoria": "Oficina y estudio",
        "descripcion": "Calculadora para cursos de matemática, física, estadística e ingeniería.",
        "imagen": "https://loremflickr.com/900/700/calculator?lock=115"
    },
    {
        "codigo": "TEC-CAM-001",
        "nombre": "Cámara Digital Compacta",
        "precio": 899.00,
        "categoria": "Tecnología",
        "descripcion": "Cámara práctica para fotografía, videos y creación de contenido.",
        "imagen": "https://loremflickr.com/900/700/camera?lock=116"
    },
    {
        "codigo": "TEC-IMP-001",
        "nombre": "Impresora Multifuncional WiFi",
        "precio": 599.00,
        "categoria": "Tecnología",
        "descripcion": "Impresora para tareas, documentos, copias y escaneo en casa u oficina.",
        "imagen": "https://loremflickr.com/900/700/printer?lock=117"
    },
    {
        "codigo": "TEC-ROU-001",
        "nombre": "Router WiFi Doble Banda",
        "precio": 189.00,
        "categoria": "Tecnología",
        "descripcion": "Router para mejorar la conexión de internet en casa, oficina o estudio.",
        "imagen": "https://loremflickr.com/900/700/router,wifi?lock=118"
    },
    {
        "codigo": "ACC-PAR-001",
        "nombre": "Parlante Bluetooth Portátil",
        "precio": 129.00,
        "categoria": "Accesorios",
        "descripcion": "Parlante inalámbrico portátil con sonido potente y batería recargable.",
        "imagen": "https://loremflickr.com/900/700/bluetooth,speaker?lock=119"
    },
    {
        "codigo": "ACC-WEB-001",
        "nombre": "Webcam Full HD",
        "precio": 149.00,
        "categoria": "Accesorios",
        "descripcion": "Cámara web para clases virtuales, reuniones, entrevistas y streaming.",
        "imagen": "https://loremflickr.com/900/700/webcam?lock=120"
    },
]


creados = 0
actualizados = 0

for item in productos:
    categoria = obtener_categoria(item["categoria"])
    imagen_base64 = descargar_imagen(item["imagen"])

    valores = {
        "name": item["nombre"],
        "list_price": item["precio"],
        "sale_ok": True,
        "description_sale": item["descripcion"],
        "public_categ_ids": [(6, 0, [categoria.id])],
    }

    # Compatibilidad con varias versiones de Odoo
    if "default_code" in Product._fields:
        valores["default_code"] = item["codigo"]

    if "detailed_type" in Product._fields:
        valores["detailed_type"] = "consu"
    elif "type" in Product._fields:
        valores["type"] = "consu"

    if "is_published" in Product._fields:
        valores["is_published"] = True

    if "website_published" in Product._fields:
        valores["website_published"] = True

    descripcion_html = """
        <section>
            <h3>{}</h3>
            <p>{}</p>
            <ul>
                <li>Producto disponible en tienda online.</li>
                <li>Ideal para estudiantes, oficina y uso diario.</li>
                <li>Imagen cargada automáticamente desde enlace web.</li>
            </ul>
        </section>
    """.format(item["nombre"], item["descripcion"])

    if "website_description" in Product._fields:
        valores["website_description"] = descripcion_html

    if "description_ecommerce" in Product._fields:
        valores["description_ecommerce"] = descripcion_html

    if imagen_base64:
        valores["image_1920"] = imagen_base64

    dominio = []
    if "default_code" in Product._fields:
        dominio = [("default_code", "=", item["codigo"])]
    else:
        dominio = [("name", "=", item["nombre"])]

    producto = Product.search(dominio, limit=1)

    if producto:
        producto.write(valores)
        actualizados += 1
        print("Actualizado:", item["nombre"])
    else:
        Product.create(valores)
        creados += 1
        print("Creado:", item["nombre"])

env.cr.commit()

print("=======================================")
print("Proceso terminado")
print("Productos creados:", creados)
print("Productos actualizados:", actualizados)
print("Total procesados:", len(productos))
print("=======================================")