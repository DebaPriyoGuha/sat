# Free Digital SAT Practice

Free, offline Digital SAT practice: **10 full-length adaptive model tests** in the Bluebook style plus topic practice for Reading and Writing and Math, with step-by-step explanations and Bangla meanings (বাংলা অর্থ).

**Website:** https://debapriyoguha.github.io/sat/

| Use online | Download |
|---|---|
| [sat/practice](https://debapriyoguha.github.io/sat/practice/) | [sat-practice.zip](https://github.com/DebaPriyoGuha/sat/releases/latest/download/sat-practice.zip) |

Unzip and open `index.html` in Chrome or Edge (Windows: double-click the Open file). Works offline; progress saves in your browser. The app tells you when a newer version is available.

## What is inside

| Section | Content |
|---|---|
| Model tests | 10 full tests (Reading and Writing, break, Math), adaptive Module 2, official-style directions, timer, spoken announcements; no question repeats across tests |
| Reading and Writing | 800+ questions in all four domains, with why each option is right or wrong and word meanings |
| Math | 800+ questions in all four domains, multiple choice and student-produced response, with concept, traps and Bangla explanation |

## Repository layout

| Folder | Content |
|---|---|
| `/` | Website (landing page, rules, scores, FAQ) |
| `practice/` | The app (what the ZIP download contains) |
| `src/practice/` | Content sources, build and test scripts: `python3 build_sat.py`, then `node test_sat.js` |

## Notes

All questions are original practice material, not official SAT questions. SAT is a trademark registered by the College Board, which is not affiliated with this project.

## License

[MIT](LICENSE)
