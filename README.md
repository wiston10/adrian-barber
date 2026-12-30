# Adrián Barber · web y reservas

![Reserva en cuatro pasos: barbero, servicio, día y hora, y confirmación](docs/portada.png)

Demo de la web de la barbería y de su app de reservas. Los barberos, sedes, precios y horarios son de ejemplo.

- `web-reservas/`: app de reservas. `index.html` es la fuente de los datos (barberos, servicios, sedes, horario). Incluye logo, sonido de aviso y las letras en `fonts/` (licencia OFL).
- `web-barberia/`: web lista para publicar, con las reservas en `reservas/`.
- `web-barberia/img/`: incluye tres fotos de Nick Demou (Pexels, uso comercial libre): `portada`, `tijeras` y `herramientas`.
- Los retratos de los barberos (`img/barberos/`) también son de Pexels: Leo [7697649](https://www.pexels.com/photo/a-man-in-white-button-down-shirt-folding-black-fabric-7697649/), Iker [7518766](https://www.pexels.com/photo/a-man-wearing-white-loong-sleeve-shirt-7518766/), Rubén [8552627](https://www.pexels.com/photo/a-barber-with-tattoos-8552627/) y Yeray [20302331](https://www.pexels.com/photo/barber-holding-scissors-20302331/). Son modelos, no barberos del negocio.
- `web-barberia/_fuente/`: plantilla de la web, `build.py` y proyecto Android.

## Actualizar la web

1. Edita `web-reservas/index.html` o `web-barberia/_fuente/plantilla-web.html`.
2. Ejecuta `python3 web-barberia/_fuente/build.py` (necesita Pillow y google-chrome).
3. Para la app Android, copia `index.html`, `img/`, `fonts/` y `reservas/` de `web-barberia/` a `web-barberia/_fuente/android/app/src/main/assets/`.

El dominio se cambia en la constante `DOMINIO` de `build.py`. Con `DEMO = True` la web pide a los buscadores que no la indexen; ponlo en `False` cuando tenga datos reales.

El WhatsApp de la demo es inventado (`DEF_WHATSAPP` en `web-reservas/index.html`). Cámbialo ahí por el del negocio; el que se guarda en el panel solo vale para ese navegador.

## Antes de usarla con clientes

El panel de la demo se abre sin contraseña. Los datos se guardan solo en cada navegador (localStorage). La versión real necesita un servidor con base de datos y acceso seguro.
