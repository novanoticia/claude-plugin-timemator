# Plugin: Timemator para Claude

[![Versión en main](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fnovanoticia%2Fclaude-plugin-timemator%2Fmain%2Fplugin.json&query=%24.version&prefix=v&label=Versi%C3%B3n%20en%20main&color=blue)](https://github.com/novanoticia/claude-plugin-timemator/blob/main/plugin.json)
[![Última versión publicada](https://img.shields.io/github/v/release/novanoticia/claude-plugin-timemator?display_name=tag&label=%C3%9Altima%20versi%C3%B3n%20publicada&color=green)](https://github.com/novanoticia/claude-plugin-timemator/releases/latest)

Controla Timemator desde Claude usando lenguaje natural o el comando `/timemator`.

**En esta página:** [En 3 pasos](#en-3-pasos) · [Qué puede hacer](#qué-puede-hacer) · [Instalación](#instalación) · [Configuración inicial](#configuración-inicial-una-sola-vez) · [Uso](#uso) · [Cómo funciona](#cómo-funciona) · [Limitaciones](#limitaciones-conocidas)

## En 3 pasos

1. **Instala el plugin** con los comandos de [Instalación](#instalación).
2. **Da permiso de Accesibilidad** a la app que ejecuta Claude ([cómo](#1-permiso-de-accesibilidad)). Solo hace falta para iniciar y parar timers; las consultas funcionan sin él.
3. **Pídeselo**: «¿cuánto llevo trabajado hoy?», «inicia el timer de Proyecto X» o `/timemator today`.

## Qué puede hacer

- **Iniciar y parar timers** para cualquier proyecto
- **Consultar tiempo trabajado** hoy o esta semana
- **Preparar entradas manuales** ("registra 2h de diseño de ayer"): calcula los datos y te guía por el formulario de Timemator
- **Generar reportes** por proyecto y período

## Instalación

### Desde el marketplace (Claude Code)

```
/plugin marketplace add https://github.com/novanoticia/claude-plugin-timemator
/plugin install timemator@timemator
/reload-plugins
```

Lo que va después de la arroba es el nombre del **marketplace** (el campo `name` de
`.claude-plugin/marketplace.json`), no un usuario de GitHub.

### En Cowork

Comprime la **raíz del repositorio** —donde están `plugin.json`, `.claude-plugin/` y
`skills/`— y súbela en *Customize → Plugins → Upload*.

### Actualizar

```
/plugin marketplace update timemator
/plugin update timemator
/reload-plugins
```

### Otros clientes

> **Compatible con [Agent Plugins 1.0.0](https://agent-plugins.org/specification)** — el formato portátil de empaquetado de la Agentic AI Foundation (OpenAI, Amazon,
> Microsoft, Cursor y Vercel, con Google como *core maintainer*).
> El paquete lleva el manifiesto portable `plugin.json` en la raíz del plugin y
> el skill en `skills/timemator/SKILL.md`, así que cualquier cliente conformante lo descubre.
>
> **Qué necesita el cliente para ejecutarlo.** El skill viaja a cualquier cliente
> conformante, pero para *controlar Timemator de verdad* el cliente tiene que poder
> ejecutar `osascript` en el mismo Mac donde está la app, con permisos de accesibilidad
> para el GUI scripting. Con esa capacidad funciona; sin ella el skill se carga y puede
> explicar la operación, pero no actúa sobre la app. Está declarado en el campo
> `compatibility`, que es donde la especificación de Agent Skills manda poner los
> requisitos de entorno.
>
> Deliberadamente no lleva una lista de qué productos pueden y no pueden: las
> capacidades de cada cliente cambian y una lista así envejece mal. Si no sabes si el
> tuyo puede, pídele que ejecute
> `osascript -e 'tell application "Timemator" to activate'` y observa si la app se abre.

## Configuración inicial (una sola vez)

### 1. Permiso de Accesibilidad

Para controlar los timers, macOS necesita que autorices el acceso de asistencia:

1. **Ajustes del Sistema** (o **Preferencias del Sistema** antes de macOS Ventura) **→ Privacidad y Seguridad → Accesibilidad**
2. Añade y activa la app que ejecuta Claude (Terminal o la app de Claude)

> Sin este permiso, los reportes y consultas de tiempo seguirán funcionando.
> Solo el control de timer (start/stop) requiere este permiso.

### 2. Requiere

- macOS 10.15 o superior
- Timemator instalado en `/Applications/Timemator.app`
- MCP "Control your Mac" conectado en Claude

## Uso

```
/timemator start Proyecto X      → inicia timer para "Proyecto X"
/timemator stop                  → para el timer activo
/timemator status                → ¿qué está corriendo ahora?
/timemator today                 → resumen del día
/timemator week                  → resumen semanal
/timemator report 14             → reporte de los últimos 14 días
/timemator add 2h Diseño ayer    → prepara una entrada manual
```

También puedes hablar en lenguaje natural:
- "¿Cuánto tiempo llevo trabajando hoy?"
- "Para el timer"
- "Registra una hora de reuniones esta mañana"

## Idiomas · Languages · Langues

Por defecto, todo sigue en español. Para cambiar el idioma de las respuestas, escribe la marca en la primera línea:

| Idioma | Marca | Ejemplo | Estado (2026-12-22) |
|---|---|---|---|
| Español | ninguna o `idioma=es` | `/timemator today` | original |
| English | `idioma=en` | `/timemator idioma=en today` | `borrador-ia` |
| Français | `idioma=fr` | `/timemator idioma=fr today` | `borrador-ia` |

- **English:** add `idioma=en` to the first line of your message. Machine translation, not human-reviewed.
- **Français :** ajoute `idioma=fr` à la première ligne de ton message. Traduction automatique, non révisée par une personne.

No se traducen los comandos, los scripts, los menús de Timemator ni los nombres de tus tareas y proyectos. Timemator 3.3.1 solo trae menús en inglés y alemán: con la app en alemán, el control del timer no funciona.

Para añadir un idioma, copia `skills/timemator/references/i18n/en.md`, tradúcelo, añade su código al apartado «Idioma» de `SKILL.md`, a esta tabla y a `IDIOMAS` de `tests/test_repo.py`, y pasa las pruebas. Si cambias los textos en español, revisa las traducciones y actualiza su `fuente-sha256`; la prueba indica el valor esperado.

## Cómo funciona

Timemator no tiene API ni AppleScript nativo, así que el plugin usa tres estrategias:

1. **Control de UI**: GUI scripting vía System Events para start/stop
2. **Lectura directa**: Lee los archivos de datos de Timemator (no requiere permisos extra)
3. **Exportación CSV**: Para reportes detallados

## Archivos del plugin

```
timemator/
├── commands/timemator.md           ← comando /timemator
└── skills/timemator/
    ├── SKILL.md                    ← lógica principal
    └── references/
        ├── setup-guide.md          ← configuración y troubleshooting
        ├── data-reading.md         ← scripts Python para leer datos
        └── i18n/                   ← textos en inglés y francés
```

## Limitaciones conocidas

- El control de timer requiere que Timemator esté abierto (se abre automáticamente si no lo está)
- Las entradas manuales no se crean solas: Timemator solo las ofrece en el botón **+** de su ventana, así que el plugin te da los datos y tú las guardas
- La lectura de datos puede requerir ajustes si Timemator cambia su formato interno

## Desarrollo

Los cambios están en [CHANGELOG.md](CHANGELOG.md) y la forma de comunicar una vulnerabilidad, en [SECURITY.md](SECURITY.md). Las pruebas necesitan Python 3.9 o posterior, sin dependencias, y usan datos ficticios:

```bash
python3 -B -m unittest discover -s tests
```

Las secciones «Idiomas» y «Desarrollo» se han elaborado con asistencia de IA; requieren revisión humana.

---

*Desarrollado por Pablo • Plugin experimental — puede requerir ajustes según tu configuración*
