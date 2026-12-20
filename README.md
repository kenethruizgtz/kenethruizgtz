<a href="https://kenethruizgtz.github.io"><img src="evals.svg" alt="Eval results across my agent projects — every square is a test case" width="100%"></a>

## Keneth Ruiz · AI engineer · Madrid

I build **LLM agents that are allowed to touch real operations** — insurance claims, supplier invoices, collections, returns, retention. The model talks; code decides anything that costs money or can't be undone; a human owns the exceptions. Every agent ships with an eval suite, and I publish all of it: **[kenethruizgtz.github.io](https://kenethruizgtz.github.io)** has every case and every transcript.

**Now** — Software engineer at Burlingame Studios (remote, San Francisco) · Founder of R2 Studio, AI agents for companies · MSc in Applied AI at UC3M · Lead professor at UFM<br>
**Stack** — Python (FastAPI, pytest, uv) · TypeScript (NestJS, Angular, Next.js) · C# / .NET 8 · PostgreSQL · DynamoDB · Redis · AWS · Docker · GitHub Actions · Claude API<br>
**Languages** — Spanish · English · French · from 🇬🇹 Guatemala, based in 🇪🇸 Madrid

### Selected work

<!-- work starts -->
| Agent | Before fixes → now | |
|---|---|---|
| [Insurance claims agent](https://kenethruizgtz.github.io/work/claims-agent/) | 44/50 → **50/50** | [code](https://github.com/kenethruizgtz/agente-siniestros-demo) |
| [AP digital worker](https://kenethruizgtz.github.io/work/ap-digital-worker/) | 21/30 → **30/30** | [code](https://github.com/kenethruizgtz/digital-worker-facturas) |
| [Collections agent ES/DE](https://kenethruizgtz.github.io/work/collections-agent/) | 15/20 → **20/20** | [code](https://github.com/kenethruizgtz/agente-cobros-demo) |
| [Telecom retention agent](https://kenethruizgtz.github.io/work/retention-agent/) | 23/30 → **30/30** | [code](https://github.com/kenethruizgtz/agente-retencion-demo) |
| [Instagram returns agent](https://kenethruizgtz.github.io/work/returns-agent/) | 4/20 → **20/20** | [code](https://github.com/kenethruizgtz/agente-devoluciones-demo) |
| [Rental leasing assistant](https://kenethruizgtz.github.io/work/rental-assistant/) | 24/25 → **25/25** | [code](https://github.com/kenethruizgtz/asistente-alquiler-demo) |
| [Freight check-call voice agent](https://kenethruizgtz.github.io/work/check-call-agent/) | 19/20 → **20/20** | [code](https://github.com/kenethruizgtz/check-calls-demo) |
| [Grounded outbound program](https://kenethruizgtz.github.io/work/outbound-program/) | 2/15 → **15/15** | [code](https://github.com/kenethruizgtz/outbound-sanitario-demo) |
<!-- work ends -->

Each repo has the agent, its eval suite (offline tests run in CI; the full suite calls the model), the results file the numbers above come from, and a README that explains what failed on the first run.

### How I build

1. **Policy lives in code.** If ignoring a rule once in a thousand conversations would cost money, leak data or be irreversible, it's a function with a test — not a sentence in the prompt.
2. **Evals before demos.** Scripted or LLM-simulated cases with pass conditions stricter than "sounds right". I read every failure before touching the prompt — [53 of my 58 eval failures were fixed outside the prompt](https://kenethruizgtz.github.io/notes/fix-the-test/).
3. **Personal data stays home.** Identifiers become placeholders before any model call; leaks are counted, not assumed.
4. **A human is one step away.** Handoff has rules and a summary. The agent knows when to stop.

### Latest notes

<!-- notes starts -->
- [53 of 58 eval failures were fixed outside the prompt](https://kenethruizgtz.github.io/notes/fix-the-test/) — 2026-12-20
- [The model never needs the DNI](https://kenethruizgtz.github.io/notes/pii-placeholders/) — 2026-12-20
- [Put the policy in code, not in the prompt](https://kenethruizgtz.github.io/notes/policy-in-code/) — 2026-12-20
<!-- notes ends -->

---

<sub>📫 keneth.r2studio@gmail.com · 💼 [LinkedIn](https://www.linkedin.com/in/keneth-ruiz-9b10241b0/) · 📄 [CV](https://kenethruizgtz.github.io/keneth-ruiz-cv.pdf) · 🌐 [kenethruizgtz.github.io](https://kenethruizgtz.github.io) · This README and the board above rebuild themselves from each project's results with a [GitHub Action](.github/workflows/build.yml).</sub>
