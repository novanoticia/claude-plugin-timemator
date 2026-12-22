<!-- i18n idioma=fr fuentes=SKILL.md,commands/timemator.md,data-reading.md,setup-guide.md fuente-sha256=1f43d17ac52c estado=borrador-ia -->

# Timemator : textes en français

Commence chaque réponse par : **Traduction générée automatiquement, non révisée par une personne.**

## Textes fixes

| ID | es | fr |
|---|---|---|
| `menu` | ¿Qué quieres hacer con Timemator? | Que veux-tu faire avec Timemator ? |
| `menu_iniciar` | Iniciar timer | Démarrer le minuteur |
| `menu_parar` | Parar timer | Arrêter le minuteur |
| `menu_hoy` | Tiempo de hoy | Temps du jour |
| `menu_semana` | Resumen semanal | Résumé de la semaine |
| `menu_manual` | Añadir tiempo manual | Ajouter du temps manuellement |
| `menu_reporte` | Reporte detallado | Rapport détaillé |
| `iniciado` | ✅ Timer iniciado | ✅ Minuteur démarré |
| `pausado` | ⏸ Timer pausado | ⏸ Minuteur en pause |
| `corriendo` | ▶ Timer corriendo: [proyecto] — iniciado hace Xh Ym | ▶ Minuteur en cours : [projet] — démarré il y a X h Y min |
| `sin_timer` | ⏸ No hay timer activo. Último: [tarea] ([proyecto]) | ⏸ Aucun minuteur actif. Dernier : [tâche] ([projet]) |
| `hoy` | 📊 Tiempo trabajado hoy | 📊 Temps travaillé aujourd’hui |
| `hoy_vacio` | 📊 Hoy: sin registros | 📊 Aujourd’hui : aucune entrée |
| `sin_proyecto` | Sin proyecto | Sans projet |
| `semana` | 📅 Esta semana: | 📅 Cette semaine : |
| `total_semana` | Total semana | Total de la semaine |
| `mes` | 📆 Este mes: | 📆 Ce mois-ci : |
| `promedio` | promedio | moyenne |
| `dias` | "Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom" | lun., mar., mer., jeu., ven., sam., dim. |
| `no_instalado` | No encuentro Timemator instalado. ¿Está en /Applications? | Je ne trouve pas Timemator. Est-il dans /Applications ? |

## Règles

- `SKILL.md` reste la source de chaque étape. Si ce fichier le contredit, `SKILL.md` prévaut.
- Les scripts Python affichent du texte en espagnol. Exécute-les sans les modifier et présente leurs chiffres avec les textes ci-dessus.
- Garde tels quels : l’AppleScript, `/timemator` et ses arguments (`start`, `stop`, `today`…), les chemins, les clés JSON et les noms des tâches et des projets.
- Les menus de Timemator sont en anglais (`Tracking`, `Start Timer`, `Pause Timer`) : cite-les tels qu’ils apparaissent. Même chose pour le formulaire de saisie manuelle : `New Time Entry`, `Task`, `From`, `To`, `Duration`, `Notes`, `Create`. Si l’app est en allemand, les scripts ne les trouvent pas ; dis-le.
- Comprends les durées et les dates en français (« une demi-heure », « 1h30 », « 90 minutes », « hier », « lundi à 15 h »).
- Écris les dates avec le mois en lettres (26 mars) et les moyennes avec une virgule (1,5 h/jour).
- Pour l’autorisation d’accessibilité, dis : « Pour contrôler Timemator, l’app qui exécute Claude a besoin de l’autorisation d’accessibilité. Va dans **Réglages Système → Confidentialité et sécurité → Accessibilité** et ajoute-la. »
- N’affirme qu’un minuteur a démarré ou s’est arrêté qu’après avoir vérifié l’état du menu.

---

Élaboré avec l’assistance de l’IA ; nécessite une révision humaine.
