"""Comprueba la coherencia del repositorio y los scripts de lectura con datos ficticios."""
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from datetime import date, datetime, time, timedelta
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SKILL = RAIZ / 'skills/timemator/SKILL.md'
COMANDO = RAIZ / 'commands/timemator.md'
LECTURA = RAIZ / 'skills/timemator/references/data-reading.md'
GUIA = RAIZ / 'skills/timemator/references/setup-guide.md'
FUENTES = (SKILL, COMANDO, LECTURA, GUIA)
I18N = RAIZ / 'skills/timemator/references/i18n'
IDIOMAS = ('en', 'fr')
INTACTOS = ('`SKILL.md`', '`/timemator`', '`start`', '`stop`', '`today`', '`Tracking`', '`Start Timer`', '`Pause Timer`',
            '`New Time Entry`', '`Create`')
DATOS = 'Library/Group Containers/UZ3GNZNN2A.com.catforce.timemator.group/widgetData'


def leer(ruta):
    return ruta.read_text(encoding='utf-8')


def filas(idioma):
    """Devuelve {ID: (texto en español, traducción)} de la tabla de un idioma."""
    texto = leer(I18N / f'{idioma}.md')
    return {m[1]: (m[2], m[3]) for m in re.finditer(r'^\| `(\w+)` \| (.+?) \| (.+?) \|$', texto, re.M)}


class TestVersiones(unittest.TestCase):
    def test_todas_las_versiones_coinciden(self):
        mercado = json.loads(leer(RAIZ / '.claude-plugin/marketplace.json'))
        version = json.loads(leer(RAIZ / 'plugin.json'))['version']
        self.assertEqual({
            json.loads(leer(RAIZ / '.claude-plugin/plugin.json'))['version'],
            mercado['metadata']['version'],
            mercado['plugins'][0]['version'],
            re.search(r'^  version: "(.+)"$', leer(SKILL), re.M)[1],
        }, {version})
        self.assertIn(f'## {version} ', leer(RAIZ / 'CHANGELOG.md'))


class TestIdiomas(unittest.TestCase):
    def test_hay_un_fichero_por_idioma_declarado(self):
        self.assertEqual({p.stem for p in I18N.glob('*.md')}, set(IDIOMAS))
        bloque = leer(SKILL).split('<!-- i18n:inicio -->')[1].split('<!-- i18n:fin -->')[0]
        for idioma in IDIOMAS:
            self.assertIn(f'`{idioma}`', bloque)
            self.assertIn(f'`idioma={idioma}`', leer(RAIZ / 'README.md'))

    def test_las_traducciones_estan_al_dia(self):
        huella = hashlib.sha256(b''.join(f.read_bytes() for f in FUENTES)).hexdigest()[:12]
        for idioma in IDIOMAS:
            with self.subTest(idioma):
                self.assertIn(f'fuente-sha256={huella} ', leer(I18N / f'{idioma}.md').splitlines()[0],
                              f'revisa la traducción y pon fuente-sha256={huella}')

    def test_mismos_textos_y_originales_literales(self):
        original = '\n'.join(leer(f) for f in FUENTES)
        referencia = {k: v[0] for k, v in filas(IDIOMAS[0]).items()}
        self.assertEqual(len(referencia), 20)
        for idioma in IDIOMAS:
            tabla = filas(idioma)
            self.assertEqual({k: v[0] for k, v in tabla.items()}, referencia)
            for clave, (es, traducido) in tabla.items():
                with self.subTest(idioma=idioma, clave=clave):
                    self.assertIn(es, original)
                    self.assertNotEqual(es, traducido)

    def test_los_contratos_de_maquina_no_se_traducen(self):
        for idioma in IDIOMAS:
            for literal in INTACTOS:
                with self.subTest(idioma=idioma, literal=literal):
                    self.assertIn(literal, leer(I18N / f'{idioma}.md'))

    def test_bloques_de_idioma_cerrados(self):
        for ruta in (SKILL, COMANDO):
            marcas = re.findall(r'^<!-- i18n:(inicio|fin) -->$', leer(ruta), re.M)
            self.assertEqual(marcas, ['inicio', 'fin'])


class TestEntradaManual(unittest.TestCase):
    def test_no_se_automatiza_con_menus_ni_atajos(self):
        # Timemator no tiene esa acción en los menús y Cmd+N crea una tarea.
        for ruta in (SKILL, COMANDO):
            bloques = ''.join(re.findall(r'```applescript\n(.*?)```', leer(ruta), re.S))
            with self.subTest(ruta.name):
                self.assertNotIn('New Time Entry', bloques)
                self.assertNotIn('keystroke "n" using {command down}', bloques)
                self.assertIn('`New Time Entry`', leer(ruta))


class TestLectura(unittest.TestCase):
    """Ejecuta los scripts tal como están documentados, con HOME en una carpeta temporal."""

    def ejecutar(self, numero, ficheros):
        script = re.findall(r'```python\n(.*?)```', leer(LECTURA), re.S)[numero - 1]
        with tempfile.TemporaryDirectory() as casa:
            carpeta = Path(casa) / DATOS
            carpeta.mkdir(parents=True)
            for nombre, datos in ficheros.items():
                (carpeta / nombre).write_text(json.dumps(datos), encoding='utf-8')
            r = subprocess.run([sys.executable, '-B', '-c', script], capture_output=True, encoding='utf-8',
                               env={**os.environ, 'HOME': casa, 'PYTHONIOENCODING': 'utf-8'})
        self.assertEqual(r.returncode, 0, r.stderr)
        return r.stdout.strip()

    @staticmethod
    def barra(dia, segundos, entradas=1):
        return {'date': datetime.combine(dia, time()).timestamp(), 'totalValue': segundos, 'timeEntryCount': entradas}

    def test_estado(self):
        parado = {'currentSession': {'timerIsRunning': False}, 'timer': {'taskName': 'Tarea', 'folderName': 'Proyecto'}}
        self.assertEqual(self.ejecutar(1, parado), '⏸ Sin timer activo. Último: Tarea (Proyecto)')
        inicio = (datetime.now() - timedelta(minutes=119, seconds=10)).timestamp()
        activo = {'currentSession': {'timerIsRunning': True, 'currentTaskName': 'Tarea', 'parentName': 'Proyecto',
                                     'currentSessionBeginTimestamp': inicio}}
        self.assertEqual(self.ejecutar(1, activo), '▶ Corriendo: Tarea (Proyecto) — 1h 59m')

    def test_hoy(self):
        hoy = {'weeklyTimeTrackedChart': {'bars': [self.barra(date.today(), 7140, 2)]}}
        self.assertEqual(self.ejecutar(2, hoy), '📊 Hoy: 1h 59m (2 entradas)')
        self.assertEqual(self.ejecutar(2, {'weeklyTimeTrackedChart': {'bars': []}}), '📊 Hoy: sin registros')

    def test_semana_y_mes(self):
        barras = {'bars': [self.barra(date.today() - timedelta(days=1), 3600), self.barra(date.today(), 3540)]}
        semana = self.ejecutar(3, {'weeklyTimeTrackedChart': barras})
        self.assertIn('Total semana: 1h 59m', semana)
        self.assertEqual(semana.count('◀ hoy'), 1)
        self.assertEqual(self.ejecutar(4, {'monthlyTimeTrackedChart': barras}),
                         '📆 Este mes: 1h 59m en 2 días (promedio 1.0h/día)')


class TestEnlaces(unittest.TestCase):
    def test_los_enlaces_relativos_existen(self):
        for ruta in RAIZ.rglob('*.md'):
            for destino in re.findall(r'\]\((?!https?:|#)([^)#?\s]+)', leer(ruta)):
                with self.subTest(fichero=ruta.name, destino=destino):
                    self.assertTrue((ruta.parent / destino).exists())


if __name__ == '__main__':
    unittest.main()
