# Advent of Code 2026

Mine løsninger på [Advent of Code 2026](https://adventofcode.com/2026), skrevet i Python.
Målet er å lære underveis, ikke bare å få riktig svar.

## Struktur

```
aoc-26/
├── template.py        # mal for en ny dag
├── day01/
│   ├── solution.py
│   ├── example.txt    # eksempel fra oppgaveteksten
│   └── input.txt      # personlig puzzle-input (ikke i git)
├── day02/
│   ├── solution.py
│   ├── example1.txt … example6.txt
│   └── input.txt
├── day03/
│   ├── solution.py
│   ├── example1.txt … example17.txt
│   └── input.txt
├── day04/
│   ├── solution.py
│   ├── example.txt
│   └── input.txt
├── day05/
│   ├── solution.py
│   ├── example.txt
│   └── input.txt
└── day06/
    ├── solution.py
    ├── example.txt
    └── input.txt
```

| Dag | Tittel               |
|-----|----------------------|
| 01  | Dusty Shed           |
| 02  | Fulminating Farmland |
| 03  | Foggy Forest         |
| 04  | Perilous Pier        |
| 05  | Rhythmic Factory     |
| 06  | Obscured Airfield    |

## Kjøring

Krever Python 3 og ingen eksterne pakker.

```sh
python3 day01/solution.py            # kjører på input.txt
python3 day01/solution.py example    # kjører på example.txt
python3 day02/solution.py example1   # kjører på example1.txt
```

## Ny dag

```sh
mkdir dayXX
cp template.py dayXX/solution.py
```

Legg eksempelet fra oppgaven i `dayXX/example.txt` og din egen input i `dayXX/input.txt`.

## Om input-filer

`input.txt` er lagt i `.gitignore`. Skaperen av Advent of Code ber om at
puzzle-input ikke deles offentlig, så bare eksempelfilene ligger i repoet.
