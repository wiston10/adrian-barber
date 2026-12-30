# Adrián Barber · web y reservas

![Reserva en cuatro pasos: barbero, servicio, día y hora, y confirmación](docs/portada.png)

Demo de la web de la barbería y de su app de reservas. Los barberos, sedes, precios y horarios son de ejemplo.

- `web-reservas/`: app de reservas. `index.html` es la fuente de los datos (barberos, servicios, sedes, horario). Incluye logo, sonido de aviso y las letras en `fonts/` (licencia OFL).
- `web-barberia/`: web lista para publicar, con las reservas en `reservas/`.
- `web-barberia/img/`: incluye tres fotos de Nick Demou (Pexels, uso comercial libre): `portada`, `tijeras` y `herramientas`.
- `web-barberia/_fuente/`: plantilla de la web, `build.py` y proyecto Android.

## Actualizar la web

1. Edita `web-reservas/index.html` o `web-barberia/_fuente/plantilla-web.html`.
2. Ejecuta `python3 web-barberia/_fuente/build.py` (necesita Pillow y google-chrome).
3. Para la app Android, copia `index.html`, `img/`, `fonts/` y `reservas/` de `web-barberia/` a `web-barberia/_fuente/android/app/src/main/assets/`.

El dominio se cambia en la constante `DOMINIO` de `build.py`.

## Antes de usarla con clientes

El panel de la demo se abre sin contraseña. Los datos se guardan solo en cada navegador (localStorage). La versión real necesita un servidor con base de datos y acceso seguro.
