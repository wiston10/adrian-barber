# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

**Comprador de la demo:** dueños de barberías a quienes se enseña la web y las reservas para que contraten una versión para su negocio.

**Usuarios representados en la demo**, con la misma prioridad:

- **Cliente nuevo:** no conoce la barbería. Compara servicios, precios, equipo, ubicación y horario, y decide si reserva.
- **Cliente habitual:** ya conoce la barbería y quiere coger hora con su barbero rápidamente.

**Personal de la barbería:** usa el panel para consultar las citas y cambiar barberos, servicios, precios y horarios.

## Product Purpose

Demo comercial de una web de barbería con reservas online. Sirve para enseñar a barberías cómo quedaría su propia web y conseguir clientes. Adrián Barber es una marca de muestra.

Funciona si el dueño de una barbería entiende lo que recibiría, se imagina su negocio en ella y quiere contratarla.

## Positioning

La demo enseña el recorrido completo, no solo una portada: web pública, reserva por barbero con huecos libres y panel para la barbería.

## Operating Context

- El cliente entra por la web o por un enlace enviado por WhatsApp.
- La reserva tiene cuatro pasos: barbero, servicio, día y hora, y confirmación. Al terminar se da una referencia que se puede enviar por WhatsApp.
- El panel tiene cinco secciones: Citas, Barberos, Servicios, Horario y Negocio.
- También hay una app Android de demostración que muestra la misma web a pantalla completa.

## Capabilities and Constraints

- Web estática, en español de España y con precios en euros.
- Los datos salen de `web-reservas/index.html`. La portada sale de `web-barberia/_fuente/plantilla-web.html`.
- `web-barberia/index.html` y `web-barberia/reservas/index.html` se generan con `build.py`; no se editan a mano. Los archivos de la app Android se copian después.
- Las citas y los cambios del panel se guardan solo en cada navegador (localStorage). El panel se abre sin contraseña. Para usarla con clientes hacen falta un servidor con base de datos y acceso seguro.
- La demo muestra varias sedes con los mismos precios y usa WhatsApp como contacto. Ninguna de las dos cosas se ha confirmado como requisito fijo.

## Brand Commitments

- **Obligatorio:** mantener visible el aviso de que nombres, fotos, direcciones y precios son de ejemplo.
- El nombre Adrián Barber y el logo son los actuales, pero no se han confirmado como fijos.

## Evidence on Hand

- **Datos de ejemplo:** 4 barberos, 6 servicios de 8 a 18 € y 3 sedes (Centro, Norte y Sur), en `web-reservas/index.html`.
- **Fotos de ambiente:** `portada`, `tijeras` y `herramientas`, en `web-barberia/img/`, de Nick Demou (Pexels).
- **Retratos de barberos:** `web-barberia/img/barberos/`. Modelos de fotos de Pexels; enlaces en `README.md`.
- **Logo:** `web-reservas/logo-recortado.png` y `web-reservas/logo-dorado.jpg`.
- **No hay** reseñas, testimonios, clientes, cifras de resultados ni precio de venta de la demo. No se deben inventar.

## Product Principles

1. Que el dueño de una barbería vea su negocio en la demo, no solo el de Adrián.
2. Atender igual a quien está decidiendo y a quien solo quiere coger hora.
3. Enseñar el servicio funcionando antes que prometerlo.
4. Ser honesta: los datos de ejemplo se reconocen como tales y no se presentan límites de la demo como funciones listas para clientes.
