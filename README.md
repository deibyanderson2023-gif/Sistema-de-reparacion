# RepairDesk — prototipo (Flask)

Plataforma multiempresa para gestión y seguimiento de reparaciones móviles.
**Sin módulo de cobro:** no hay planes, prueba de 90 días, pasarela ni webhooks (pendiente).
Los daños reportados, incluidas las observaciones del cliente y del equipo y el estado físico al ingreso, se registran juntos en un solo campo por orden.
Los administradores pueden eliminar órdenes (se liberan los repuestos reservados) y clientes sin equipos ni órdenes vinculados.

## Mostrar el proyecto en GitHub
El archivo `index.html` de la raíz sirve como portada estática para GitHub Pages. Para publicarlo, abre **Settings → Pages**, elige desplegar desde la rama principal y selecciona la carpeta raíz (`/root`).

GitHub Pages solo publica contenido estático: esa portada presenta el proyecto, pero no ejecuta Flask ni permite iniciar sesión. Para probar el sistema completo, sigue los pasos de instalación de abajo y ábrelo localmente, o despliega la aplicación Flask en un servicio compatible.

## Ejecutar
En Windows, ejecuta `iniciar.bat`: crea el entorno virtual si hace falta, instala las dependencias y abre la aplicación en `http://127.0.0.1:5000`.

También puede iniciarse manualmente:
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python seed.py          # datos de demostración (opcional)
python run.py           # http://127.0.0.1:5000
python -m pytest -q     # pruebas automáticas
```

## Usuarios de demostración (tras `python seed.py`)
| Rol | Correo | Clave |
|---|---|---|
| Superadmin | super@plataforma.local | super12345 |
| Administrador | admin@demo.co | demo12345 |
| Técnico | tecnico@demo.co | demo12345 |
| Recepcionista | recepcion@demo.co | demo12345 |

Portal del cliente: `/seguimiento`. El código de seguimiento de cada orden aparece en su detalle y en el
comprobante. Mientras `DEV_SHOW_OTP=1`, el código también se muestra en pantalla para desarrollo. Activa SMTP y usa `DEV_SHOW_OTP=0` para producción.

## Correo electrónico automático
Copia `mail.env.example` como `mail.env` y completa los datos de tu proveedor SMTP.

```bat
copy mail.env.example mail.env
notepad mail.env
iniciar.bat
```

`mail.env` no se incluye en Git por contener credenciales. Para Gmail normalmente se necesita una contraseña de aplicación y no la contraseña normal de la cuenta.

Para servidores con SSL directo usa `MAIL_PORT=465`, `MAIL_USE_SSL=1` y `MAIL_USE_TLS=0`. La aplicación registra cada intento en `notificaciones` y envía automáticamente cambios de estado, presupuestos y códigos OTP.

## Dónde conectar lo que falta
- Cobros/suscripciones: modelos y rutas nuevos + bloqueo de acceso por estado de suscripción.
- PDF: hoy el comprobante es HTML imprimible (`/ordenes/<id>/comprobante`); falta ReportLab.
- Producción: PostgreSQL (`DATABASE_URL`), `SECRET_KEY` real, `COOKIE_SECURE=1`, `DEV_SHOW_OTP=0`, Flask-Migrate.
