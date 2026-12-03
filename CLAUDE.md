# CLAUDE.md: repository root (Vraag het Sam)

Deze repo heeft drie delen:
- `vraag het sam/`: de code (Python, FastAPI, Docker). De projectregels staan in **`vraag het sam/CLAUDE.md`**. Lees die altijd eerst.
- `vraag het sam obsidian vault/`: de kennisbank en het proces. Begin bij `00 Start/Home.md`.
- `.github/workflows/ci.yml`: CI. `main` is beschermd; elke wijziging gaat via een pull request met groene checks.

## Nieuwe sessie? Begin hier
1. Lees `vraag het sam/CLAUDE.md`.
2. Open `vraag het sam obsidian vault/09 Tasks/Tasks Index.md`. Daar staat de **actieve taak**.
3. Open de taaknote van die taak en lees **Resume here**: de stap, de volgende actie, de branch en de laatste commit.
4. Controleer dat het nog klopt (`git log --oneline -3`, de taak in Linear) en ga verder volgens het Implementation Plan.

## Nooit committen (de repo is publiek)
- `info/`: persoonlijke documenten
- `pdfs/` en andere HR-documenten
- `.env`, API-sleutels en tokens
