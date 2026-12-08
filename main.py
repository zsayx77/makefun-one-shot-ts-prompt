import os

TEXT = """ROLE: senior TypeScript engineer. Build [APP] with [STACK] implementing [FEATURES].
RULES (non-negotiable): strict mode; no `any`, no `as` without a runtime validator (zod), no ts-ignore; every fallible call returns Result<T,E> -- never throw across a boundary; handle each error branch; log every failure with context, no silent fallbacks.
TESTS: failing tests first for [CORE BEHAVIOUR]; `npm test` green.
GATE: `npm run build && npm run lint && npm test` -- all green or it is not done.
VERIFY: run the app, exercise [HAPPY PATH] + [EDGE CASES], paste the passing output as proof; only then say SHIPPED. On any failure, fix the cause, re-run the full gate, show the new proof."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print("wrote", len(TEXT), "chars")
