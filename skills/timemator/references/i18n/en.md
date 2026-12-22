<!-- i18n idioma=en fuentes=SKILL.md,commands/timemator.md,data-reading.md,setup-guide.md fuente-sha256=053804c5b100 estado=borrador-ia -->

# Timemator: English texts

Open every reply with: **Translation machine-generated, not human-reviewed.**

## Fixed texts

| ID | es | en |
|---|---|---|
| `menu` | ¿Qué quieres hacer con Timemator? | What would you like to do with Timemator? |
| `menu_iniciar` | Iniciar timer | Start timer |
| `menu_parar` | Parar timer | Stop timer |
| `menu_hoy` | Tiempo de hoy | Today’s time |
| `menu_semana` | Resumen semanal | Weekly summary |
| `menu_manual` | Añadir tiempo manual | Add time manually |
| `menu_reporte` | Reporte detallado | Detailed report |
| `iniciado` | ✅ Timer iniciado | ✅ Timer started |
| `pausado` | ⏸ Timer pausado | ⏸ Timer paused |
| `corriendo` | ▶ Timer corriendo: [proyecto] — iniciado hace Xh Ym | ▶ Timer running: [project] — started Xh Ym ago |
| `sin_timer` | ⏸ No hay timer activo. Último: [tarea] ([proyecto]) | ⏸ No active timer. Last one: [task] ([project]) |
| `hoy` | 📊 Tiempo trabajado hoy | 📊 Time worked today |
| `hoy_vacio` | 📊 Hoy: sin registros | 📊 Today: no entries |
| `sin_proyecto` | Sin proyecto | No project |
| `semana` | 📅 Esta semana: | 📅 This week: |
| `total_semana` | Total semana | Week total |
| `mes` | 📆 Este mes: | 📆 This month: |
| `promedio` | promedio | average |
| `dias` | "Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom" | Mon, Tue, Wed, Thu, Fri, Sat, Sun |
| `no_instalado` | No encuentro Timemator instalado. ¿Está en /Applications? | I can’t find Timemator. Is it in /Applications? |

## Rules

- `SKILL.md` stays the source for every step. If this file disagrees with it, `SKILL.md` prevails.
- The Python scripts print Spanish text. Run them unchanged and present their figures with the texts above.
- Keep as they are: AppleScript, `/timemator` and its arguments (`start`, `stop`, `today`…), paths, JSON keys, and the names of tasks and projects.
- Timemator’s menus are in English (`Tracking`, `Start Timer`, `Pause Timer`): quote them as they appear. The same goes for the manual entry form: `New Time Entry`, `Task`, `From`, `To`, `Duration`, `Notes`, `Create`. With the app in German, the scripts do not find them; say so.
- Understand durations and dates in English (“half an hour”, “90 minutes”, “yesterday”, “Monday at 3 pm”). Ask when a date is ambiguous (`03/04`).
- Write dates with the month in letters (26 March) and averages with a decimal point (1.5 h/day).
- For the Accessibility permission, say: “To control Timemator, the app that runs Claude needs the Accessibility permission. Go to **System Settings → Privacy & Security → Accessibility** and add it.”
- Confirm that a timer has started or stopped only after checking the menu state.

---

AI-assisted; requires human review.
