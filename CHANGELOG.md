# Registro de cambios

## 0.2.0 — 2026-12-22

### Añadido

- Respuestas en inglés y francés con `idioma=en` o `idioma=fr` en la primera línea del mensaje. Sin la marca, el idioma no cambia. Las traducciones son `borrador-ia`: ninguna persona las ha revisado.
- Pruebas de coherencia del repositorio y de los scripts de lectura con datos ficticios, CI en Linux y macOS, `SECURITY.md` y este registro.

### Corregido

- Entrada manual: el skill buscaba `New Time Entry...` en el menú File, donde no existe, y recurría a Cmd+N, que crea una tarea. Ahora calcula los datos y guía por el formulario del botón **+**.

### Limitaciones

- La exportación a CSV del skill no funciona con Timemator 3.3.1: el menú File no tiene `Export...`.
- La salida de los scripts de Python sigue en español; el asistente la presenta en el idioma elegido.
- Timemator 3.3.1 solo trae menús en inglés y alemán. Con la app en alemán, el control del timer no funciona.
- No se han ejecutado escenarios de comportamiento con un modelo en inglés ni en francés.

## 0.1.0 — 2026-10-15

- Primera versión publicada como release: skill y comando para iniciar y pausar timers, consultar el tiempo trabajado, crear entradas manuales y generar reportes.

---

Elaborado con asistencia de IA; requiere revisión humana.
