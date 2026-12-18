# ARA 1634 · Identificador Geológico de Rocas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

> Entran cuatro propiedades, sale un veredicto de bandeja de muestras.

## Qué hace

Guía la identificación de rocas por propiedades medibles — dureza Mohs, densidad, tamaño de grano y contenido de sílice — puntuando cuán félsica o máfica es la muestra, su resistencia al rayado y clase de grano, las primeras pistas que un geólogo revisa en el campo.

Interfaz: rock specimen tray · acento `#4ade80` · Python · trilingüe EN/PT/ES (inglés por defecto, selector + preferencia guardada).

## Demo (determinista, sin conexión)

Entrada: `hardness_mohs=6.5`, `density_g_cm3=2.7`, `grain_mm=1.2`, `silica_pct=72`

| | |
|---|---|
| Puntuación félsica | 84.3 |
| Índice máfico (%) | 28 |
| Resistencia al rayado (Mohs²) | 42.25 |
| Exceso de densidad vs granito (g/cm³) | 0.05 |
| Clase de grano (0–10) | 5.4545 |

## Captura

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Cómo ejecutar

```sh
./bin/ara1634 demo
./bin/ara1634 identify exemplo/entrada.json
./bin/ara1634 grafico assets/grafico.svg
./bin/ara1634 serve   # http://127.0.0.1:16340
./bin/ara1634 --version
```

## API

- `GET /api/health` → `{"ok":true,"agente":"ara1634","porta":16340}`
- `GET /api/demo`
- `POST /api/identify` with a JSON body like `exemplo/entrada.json`

## Pruebas

`make check` ejecuta la suite completa (incluidas comprobaciones trilingües), regenera el gráfico y lo compara, y ejecuta la demo y el comando principal en el ejemplo.

## Privacidad

Local y privado: el servidor escucha solo en `127.0.0.1:16340`, sin red externa, sin CDN, sin telemetría, cero dependencias (solo biblioteca estándar).

## Límites honestos

Herramienta educativa con las simplificaciones declaradas en la interfaz. No sustituye a un profesor, manual de laboratorio ni juicio profesional. Las puntuaciones son una heurística de enseñanza, no una identificación de laboratorio: nombrar de verdad exige textura, mineralogía y contexto, idealmente con confirmación de un geólogo.

## Licencia

MIT © 2026 allyxzs
