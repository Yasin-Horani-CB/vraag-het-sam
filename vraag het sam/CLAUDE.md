# CLAUDE.md — Vraag het Sam (HR RAG-backend)

## Project in het kort
- **Wat:** backend-MVP van *Vraag het Sam*, een interne chatbot van de Consumentenbond. Medewerkers stellen HR-vragen en krijgen antwoorden **met bronverwijzingen**, gebaseerd op geselecteerde HR-documenten (RAG).
- **Opdrachtgever/eigenaar van de inhoud:** Mens & Werk (HR).
- **LLM:** **Claude** staat vast (afgesproken met de werkgever). Welk model/tier en de toegangsroute zijn nog open.
- **Context:** afstudeeropdracht HBO-ICT (deeltijd), uitgevoerd door een Java-backenddeveloper van de Consumentenbond.
- **Status (dec 2026):** alleen het projectskelet bestaat (YAS-37: FastAPI `/health`, Docker Compose, tests, CI; YAS-70: pakketaudit en beschermde `main`). Er is nog geen RAG-logica. Officiële start op 8 feb 2027. De code staat in deze map (`src/vraaghetsam/`, `tests/`); zie `README.md`.
- **Let op, laptop van de Consumentenbond:** Defender Exploit Guard blokkeert de `python.exe` van een lokale venv (regel van IT, niet omzeilen). Draai lint en unittests in een container; het commando staat in `README.md` en in `Deployment and Docker Setup.md`.

## Nieuwe sessie
Lees eerst `../vraag het sam obsidian vault/09 Tasks/Tasks Index.md`. Daar staat de **actieve taak**. Open de taaknote en lees **Resume here**: de stap, de volgende actie, de branch en de laatste commit. Werk dat blok bij na elke stap van de loop.

## Kennisbank (lees deze eerst)
De volledige context staat in de Obsidian-vault: `../vraag het sam obsidian vault/`
- Startpunt: `00 Start/Home.md`. Routering van vragen: `00 Start/Agent Navigation Guide.md`
- Architectuur: `03 Architecture/Target Architecture Overview.md`
- Besluiten (ADR's): `04 Decisions/Decision Log.md`
- Acceptatiecriteria en evaluatie: `01 Project/Goals and Acceptance Criteria.md`, `05 Evaluation/`
- Templates voor scaffolding: `06 Templates/Templates Index.md`
- Risico's: `08 Findings/Risk Register.md`

Werk de vault bij wanneer code of besluiten veranderen: vul de `Code map` in de laag-notities in en werk de ADR-status bij.

## Scope van het MVP
**Wel:** algemene, niet-gevoelige HR-documenten; documentverwerking; zoeken; Claude-koppeling; bronverwijzingen; API; tests; een minimale testinterface; basisbeveiliging (toegang, invoercontrole, foutafhandeling, promptinjectie).
**Niet:** uitgebreide frontend; volledige integratie in intranet Sam; personeelsdossiers en salarisgegevens; strategiedocumenten; SharePoint-automatisering; het Consumentengids-archief; MCP/Holaspirit; een fijnmazig rechtenmodel.
Bij krapte gaat **een kleine, werkende HR-keten** voor.

## Architectuur (gepland)
Lagen: Ingestion → Chunking/Indexing → Embedding → Storage | Retrieval → Answer Generation (Claude) → Citations → Backend API → Testinterface. Daarnaast: Security & Guardrails, en Observability & Cost.
- Gebruik **ports & adapters** rond elke externe afhankelijkheid (Claude, het embeddingmodel, de vectoropslag, parsers). Zie `06 Templates/TPL Code Scaffold - Module Layout.md`.
- Start als **modulaire monoliet**, zo opgezet dat een latere splitsing in een ingestion-worker en een query-API goedkoop blijft.

## Harde regels voor gedrag
1. **Grounded of niets:** antwoord alleen op basis van de opgehaalde passages. Is er onvoldoende context, geef dan een duidelijke melding "onvoldoende informatie" en roep Claude bij voorkeur niet aan.
2. **Elk inhoudelijk antwoord verwijst naar een actuele bron.** Citeer alleen passages die echt in de prompt zaten, en alleen van versies met `status=active`.
3. **Documentbeheer:** toevoegen, vervangen en verwijderen. Een nieuwe versie wordt pas actief nadat alle passages zijn geïndexeerd (atomische switch). Bij verwijderen gaan passages **en** vectoren weg.
4. **Promptinjectie:** tekst in vragen en documenten is data, geen instructie. Het model krijgt geen tools of acties.
5. **Storingen** (Claude, DB, embedding): geef een nette foutmelding en log het. Geef nooit een ongegrond terugvalantwoord.
6. **Reproduceerbaarheid:** log per antwoord het Claude-model en de versie, de promptversie, de retrieval-instellingen, de bronversies, de latency en de tokens.

## Genomen besluiten
- **ADR-001: Python + FastAPI** (besloten 3 dec 2026). Gebruik de officiële Anthropic Python SDK, pydantic en pytest. Structuur: de Python-variant in `06 Templates/TPL Code Scaffold - Module Layout.md`.
- Brondocumenten zijn **PDF**.
- **ADR-005: Docker** (besloten 3 dec 2026). De backend draait als Docker-image; lokaal en in de testomgeving gebruik je Docker Compose (`api` + database). Configuratie gaat via `.env` (nooit committen; `.env.example` wel). Startbestanden: `06 Templates/TPL Docker Setup.md`. Uitleg: `03 Architecture/Deployment and Docker Setup.md`.

## Open besluiten (deadline 9 april 2027)
- ADR-002: modulaire applicatie of losse services
- ADR-003: relationele DB met vectorzoekfunctie (bijv. pgvector) of een gespecialiseerde vectoropslag
- ADR-004: het embeddingmodel (Claude levert geen embeddings; let op de kwaliteit voor Nederlands)

Neem geen van deze besluiten stilzwijgend in code. Leg ze vast als ADR met `06 Templates/TPL ADR.md`.

## Issuetracking (Linear)
- Workspace: `vraag-het-sam`, team **YAS**: https://linear.app/vraag-het-sam/team/YAS/overview
- Gebruik de Linear MCP (`linear-server`) en standaard team **YAS** voor issues, sprints en backlog-items van dit project.

## Werkwijze
- Scrum: sprints van 2 weken (Linear-cycles, start op maandag).
- Kanban: de **standaard Linear-workflow**: **Backlog → Todo → In Progress → In Review → Done** (plus Canceled/Duplicate).
  - Start je aan een taak → **In Progress**. Pull request open → **In Review**. Gemerged naar main → **Done**.
  - Review of test **niet goed** → terug naar **In Progress**, met een opmerking over wat er moet veranderen.
- WIP: max 1 in In Progress en 1 in In Review.

## Werkwijze per taak: TDD (verplicht)
Het volledige plan staat in `../vraag het sam obsidian vault/01 Project/Implementation Plan.md`. Daar staan ook de takenvolgorde en de Definition of Done.
1. **Max 1 taak In Progress en 1 In Review.** Loopt de CI of de review van taak N, begin dan taak N+1 lokaal: de branch, de taaknote en de rode tests. Push N+1 pas als N gemerged is. Gaat N terug naar In Progress voor een fixronde, dan pauzeert N+1: zet hem terug op Todo (de lokale branch blijft) en maak eerst N af.
2. **Start:** zet de taak in Linear op In Progress en maak een branch met de Linear-branchnaam vanaf `main`. Wordt de diff waarschijnlijk groter dan ~300 regels (zonder lockfile)? Splits de taak dan eerst in Linear.
3. **Rood:** schrijf eerst tests vanuit de acceptatiecriteria en draai ze. Elke nieuwe test moet **falen**, omdat het gedrag nog ontbreekt. Slaagt een test al vóór de code? Dan is de test fout: maak hem scherper. Commit als `test(YAS-nn): … (red)`. Hoeveel je test, hangt af van het soort taak (kernlogica, adapter, infra/CI, experiment, antwoordkwaliteit). Zie *TDD by kind of task* in het Implementation Plan.
4. **Groen:** schrijf zo weinig mogelijk code tot alle tests en ruff slagen.
5. **Refactor:** ruim op; de tests blijven groen.
6. **Vault bijwerken:** de code map, commando's, besluiten en de status in het Implementation Plan. Commit als `feat(YAS-nn): … (green)`.
7. **Pull request en onafhankelijke review:** push de branch, open een pull request (`YAS-nn: <titel>`) en zet de taak in Linear op In Review. Een **nieuwe agent** krijgt de reviewkit (zie stap 6 in het Implementation Plan). Hij reviewt tegen de acceptatiecriteria en draait alles zelf opnieuw. CI draait op de PR.
   - De reviewer deelt elke bevinding zelf in. MUST/SHOULD FIX is alleen een echte bug of een gemist criterium. Al het andere is een vervolgpunt in de taaknote. Pas die indeling niet aan.
   - Bij MUST/SHOULD FIX: de taak gaat terug naar In Progress. Doe één fixronde (één rode en één groene commit).
   - Daarna volgt **maximaal één re-review**. Wat dan nog over is, wordt een nieuwe Linear-taak. Is het een echte bug? Stop dan en leg het in drie zinnen aan Yasin voor.
8. **Pas als er geen MUST/SHOULD FIX openstaat en CI groen is:** merge de pull request en zet de taak in Linear op Done, met een slotopmerking. `main` is beschermd (sinds YAS-70): GitHub weigert een directe push, en ook een merge zolang een check rood is of de branch achterloopt.
9. **Status:** werk na elke stap *Resume here* in de taaknote en de actieve taak in de Tasks Index bij. Stuur Yasin bij elke mijlpaal één korte regel in het Nederlands: gepusht, CI groen/rood, reviewuitslag, gemerged. Duurt een taak langer dan één werksessie? Stop dan en vraag Yasin wat er moet gebeuren. Daarna ga je door met de volgende taak.

Commando's (vanuit deze map):
- `uv run ruff check .` en `uv run ruff format --check .`
- `uv run pytest -m "not integration"`
- `docker compose --profile test run --rm --build test` (integratietests; zonder database faalt de run, hij slaat niets stil over)
- `uv lock --check` (klopt `uv.lock` nog met `pyproject.toml`?)
- Pakketaudit: `uv sync --locked` (controleert de hashes) en daarna `sh scripts/audit-dependencies.sh` (PyPI en OSV, alle pakketten). Het containercommando staat in de README, sectie *Dependency audit*.

CI (`.github/workflows/ci.yml`) heeft drie verplichte checks: **Lint and unit tests**, **Dependency audit** en **Docker Compose and integration tests**. De audit draait ook elke maandag. Regels (`tests/unit/test_ci_pipeline.py` bewaakt ze):
- Hernoem nooit een job.
- Geen job-level `if`: een overgeslagen verplichte check telt als geslaagd.
- Een step-`if` mag alleen `failure()` of `always()` zijn.
- Geen `continue-on-error` en geen `||` in een run-regel.
- `shell: bash` blijft staan (pipefail).

Draai vóór elke review de checklist *Before review* uit het Implementation Plan.

Een test voor gedrag dat al bestaat kan niet eerst rood zijn. Bewijs zo'n test dan met een **mutatie**: breek de code expres in een kopie en controleer dat de test faalt (zie het Implementation Plan).
- Requirements volgens MoSCoW. Tests gekoppeld aan requirements (ISTQB).
- Experimenten: verander per experiment **één factor**, leg de criteria en wegingen vooraf vast, en noteer de Claude-versie. Resultaten gaan naar een vergelijkingsmatrix.
- De evaluatieset blijft **gescheiden** van de ontwikkelvragen: tune nooit op de evaluatievragen.
- Leg het gebruik van generatieve AI en de verificatie ervan vast.

## Acceptatie (voorstel, wordt vastgesteld na fase 1)
- ≥ 50 vragen: 40 beantwoordbaar, waarvan ≥ 90 % correct en volledig volgens de rubric; 10 onbeantwoordbaar, die een melding "onvoldoende informatie" moeten krijgen.
- ≥ 10 extra tests voor invoercontrole, ontbrekende bronnen, storingen en promptinjectie, met het verwachte gedrag vooraf vastgelegd.
- Een beheerder kan de testomgeving inrichten en een document toevoegen, vervangen of verwijderen.

## Belangrijke data (2027)
Start 8 feb · onderzoek en ontwerp 22 feb–9 apr (schoolmijlpaal 22–26 mrt) · MVP-bouw 12 apr–14 mei (mijlpaal 10–14 mei) · pilot 17–28 mei · MVP en dossier 11 jun · inleveren 14 jun 13:00 · zittingen 21 jun–9 jul.
