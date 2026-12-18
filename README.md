# ARA 1634 · Geology Rock Identifier

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

> Four properties in, a specimen-tray verdict out.

## What it does

Guides rock identification from measurable properties — Mohs hardness, density, grain size and silica content — scoring how felsic or mafic the specimen is, its scratch resistance and grain class, the first clues a geologist checks in the field.

Interface: rock specimen tray · accent `#4ade80` · Python · trilingual EN/PT/ES (English default, selector + saved preference).

## Demo (deterministic, offline)

Input: `hardness_mohs=6.5`, `density_g_cm3=2.7`, `grain_mm=1.2`, `silica_pct=72`

| | |
|---|---|
| Felsic score | 84.3 |
| Mafic index (%) | 28 |
| Scratch resistance (Mohs²) | 42.25 |
| Density excess vs granite (g/cm³) | 0.05 |
| Grain-class score (0–10) | 5.4545 |

## Screenshot

![print](assets/print.png)

## Chart

![grafico](assets/grafico.svg)

## Run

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

## Tests

`make check` runs the full test suite (including trilingual checks), regenerates the chart and diffs it, and runs the demo and the main command on the example.

## Privacy

Local and private: the server binds only to `127.0.0.1:16340`, no external network, no CDN, no telemetry, zero dependencies (standard library only).

## Honest limits

Educational tool with the simplifications stated in the interface. It does not replace a teacher, laboratory manual or professional judgement. Scores are a teaching heuristic, not a lab identification: real naming needs texture, mineralogy and context, ideally confirmed by a geologist.

## License

MIT © 2026 allyxzs
