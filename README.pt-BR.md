# ARA 1634 · Identificador Geológico de Rochas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

> Quatro propriedades entram, um veredito de bandeja de amostras sai.

## O que faz

Guia a identificação de rochas por propriedades mensuráveis — dureza Mohs, densidade, tamanho de grão e teor de sílica — pontuando o quanto a amostra é félsica ou máfica, sua resistência a risco e classe de grão, as primeiras pistas que um geólogo confere em campo.

Interface: rock specimen tray · acento `#4ade80` · Python · trilíngue EN/PT/ES (inglês padrão, seletor + preferência salva).

## Demo (determinística, offline)

Entrada: `hardness_mohs=6.5`, `density_g_cm3=2.7`, `grain_mm=1.2`, `silica_pct=72`

| | |
|---|---|
| Pontuação félsica | 84.3 |
| Índice máfico (%) | 28 |
| Resistência a risco (Mohs²) | 42.25 |
| Excesso de densidade vs granito (g/cm³) | 0.05 |
| Classe de grão (0–10) | 5.4545 |

## Print

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Como rodar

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

## Testes

`make check` roda a suíte completa (incluindo checagens trilíngues), regenera o gráfico e faz diff, e roda a demo e o comando principal no exemplo.

## Privacidade

Local e privado: o servidor escuta só em `127.0.0.1:16340`, sem rede externa, sem CDN, sem telemetria, zero dependências (só biblioteca padrão).

## Limites honestos

Ferramenta educacional com as simplificações declaradas na interface. Não substitui professor, manual de laboratório nem julgamento profissional. As pontuações são uma heurística de ensino, não uma identificação de laboratório: nomear de verdade exige textura, mineralogia e contexto, idealmente com confirmação de um geólogo.

## Licença

MIT © 2026 allyxzs
