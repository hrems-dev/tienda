PROYECTO ODOO COMERCIO DEMO

Contenido:
- docker-compose.yml: inicia Odoo 19 + PostgreSQL 15.
- config/odoo.conf: contraseña maestra admin.
- addons/tienda_comercio_demo: módulo con categorías, productos e imágenes.

Pasos:
1) Extraer esta carpeta en C:\odoo-comercio
2) Abrir CMD o PowerShell:
   cd C:\odoo-comercio
   docker compose up -d
3) Abrir:
   http://localhost:8070
4) Crear base de datos:
   Master Password: admin
   Database Name: comercio_odoo
   Email: tu correo
   Password: tu contraseña de usuario
   Language: Spanish
   Country: Peru
5) Entrar a Odoo:
   Aplicaciones -> Actualizar lista de aplicaciones
   Buscar: Tienda Comercio Demo
   Instalar
6) Ver tienda:
   http://localhost:8070/shop

Si modificas el módulo:
   docker compose restart
   Luego actualiza el módulo desde Aplicaciones o con:
   docker compose exec odoo odoo -d comercio_odoo -u tienda_comercio_demo --stop-after-init
   docker compose restart odoo


ACTUALIZACIÓN DISEÑO ELEGANTE
-----------------------------
Esta versión incluye una página de inicio más completa y llamativa en:

http://localhost:8070/inicio

Secciones incluidas:
- Hero principal a pantalla completa
- Estadísticas y beneficios
- Categorías principales
- Productos destacados
- Banner de oferta
- Proceso de compra
- Testimonios de presentación
- Llamado final a la tienda

Para aplicar cambios si ya tenías la base creada:

docker compose exec -T odoo odoo -d comercio_odoo -u tienda_comercio_demo --stop-after-init
docker compose restart

Luego entra a:
http://localhost:8070/inicio
