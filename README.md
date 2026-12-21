## Hi, I'm Keneth 👋

AI engineer in Madrid, originally from Guatemala. I build AI agents for customer service and back-office work: insurance claims, supplier invoices, returns, collections, phone calls to truck drivers. The model handles the conversation. Anything that costs money or can't be undone is decided by code with tests, and every test conversation is published on **[kenethruizgtz.github.io](https://kenethruizgtz.github.io)**.

**Now:** software engineer at Burlingame Studios (remote, San Francisco), founder of R2 Studio, MSc in Applied AI at UC3M, and I teach a product development course at UFM.<br>
**Stack:** Python (FastAPI, pytest, uv), TypeScript (NestJS, Angular, Next.js), C# and .NET 8, PostgreSQL, DynamoDB, Redis, AWS, Docker, GitHub Actions, Claude API.<br>
**Languages:** Spanish, English, French.

### Projects

Eight agents for made-up companies, built the way I'd build them for a client. Click a card for the case study, or "code" for the repo. You can also [search all 210 test conversations](https://kenethruizgtz.github.io/tests/) or [try the discount rule from the retention agent](https://kenethruizgtz.github.io/#try) in your browser.

<!-- work starts -->
<table>
<tr><td width="50%" valign="top"><a href="https://kenethruizgtz.github.io/work/claims-agent/"><img src="https://kenethruizgtz.github.io/cards/claims-agent.png" alt="Insurance claims demo" width="100%"></a><br><b><a href="https://kenethruizgtz.github.io/work/claims-agent/">Insurance claims</a></b><br>First run 44/50, now <b>50/50</b> · <a href="https://github.com/kenethruizgtz/agente-siniestros-demo">code</a></td><td width="50%" valign="top"><a href="https://kenethruizgtz.github.io/work/ap-digital-worker/"><img src="https://kenethruizgtz.github.io/cards/ap-digital-worker.png" alt="Supplier invoices demo" width="100%"></a><br><b><a href="https://kenethruizgtz.github.io/work/ap-digital-worker/">Supplier invoices</a></b><br>First run 21/30, now <b>30/30</b> · <a href="https://github.com/kenethruizgtz/digital-worker-facturas">code</a></td></tr>
<tr><td width="50%" valign="top"><a href="https://kenethruizgtz.github.io/work/collections-agent/"><img src="https://kenethruizgtz.github.io/cards/collections-agent.png" alt="Collections demo" width="100%"></a><br><b><a href="https://kenethruizgtz.github.io/work/collections-agent/">Collections</a></b><br>First run 15/20, now <b>20/20</b> · <a href="https://github.com/kenethruizgtz/agente-cobros-demo">code</a></td><td width="50%" valign="top"><a href="https://kenethruizgtz.github.io/work/retention-agent/"><img src="https://kenethruizgtz.github.io/cards/retention-agent.png" alt="Telecom retention demo" width="100%"></a><br><b><a href="https://kenethruizgtz.github.io/work/retention-agent/">Telecom retention</a></b><br>First run 23/30, now <b>30/30</b> · <a href="https://github.com/kenethruizgtz/agente-retencion-demo">code</a></td></tr>
<tr><td width="50%" valign="top"><a href="https://kenethruizgtz.github.io/work/returns-agent/"><img src="https://kenethruizgtz.github.io/cards/returns-agent.png" alt="Fashion returns demo" width="100%"></a><br><b><a href="https://kenethruizgtz.github.io/work/returns-agent/">Fashion returns</a></b><br>First run 4/20, now <b>20/20</b> · <a href="https://github.com/kenethruizgtz/agente-devoluciones-demo">code</a></td><td width="50%" valign="top"><a href="https://kenethruizgtz.github.io/work/rental-assistant/"><img src="https://kenethruizgtz.github.io/cards/rental-assistant.png" alt="Flat rentals demo" width="100%"></a><br><b><a href="https://kenethruizgtz.github.io/work/rental-assistant/">Flat rentals</a></b><br>First run 24/25, now <b>25/25</b> · <a href="https://github.com/kenethruizgtz/asistente-alquiler-demo">code</a></td></tr>
<tr><td width="50%" valign="top"><a href="https://kenethruizgtz.github.io/work/check-call-agent/"><img src="https://kenethruizgtz.github.io/cards/check-call-agent.png" alt="Freight check calls demo" width="100%"></a><br><b><a href="https://kenethruizgtz.github.io/work/check-call-agent/">Freight check calls</a></b><br>First run 19/20, now <b>20/20</b> · <a href="https://github.com/kenethruizgtz/check-calls-demo">code</a></td><td width="50%" valign="top"><a href="https://kenethruizgtz.github.io/work/outbound-program/"><img src="https://kenethruizgtz.github.io/cards/outbound-program.png" alt="Outbound sales demo" width="100%"></a><br><b><a href="https://kenethruizgtz.github.io/work/outbound-program/">Outbound sales</a></b><br>First run 2/15, now <b>15/15</b> · <a href="https://github.com/kenethruizgtz/outbound-sanitario-demo">code</a></td></tr>
</table>
<!-- work ends -->

Every repo has the agent, its tests (the offline ones run in CI, the full suite calls the model), the results file these numbers come from, and a README that says what broke on the first run.

<a href="https://kenethruizgtz.github.io/#tests"><img src="evals.svg" alt="Test results for all eight agents. Every square is one test case." width="100%"></a>

### How I build them

- **Decisions go in code.** If ignoring a rule once in a thousand conversations would cost money, leak data or do something permanent, it's a function with a test, not a line in the prompt.
- **I read every failure.** The tests are scripted or played by a second model, and the pass conditions are strict. [53 of my 58 first-run failures were fixed outside the prompt](https://kenethruizgtz.github.io/notes/fix-the-test/).
- **Personal data stays out of the model.** IDs and account numbers become placeholders before any call, and the tests count leaks.
- **A person is always reachable.** Handoff has its own rules and comes with a summary of the chat.

### Notes

<!-- notes starts -->
- [53 of 58 eval failures were fixed outside the prompt](https://kenethruizgtz.github.io/notes/fix-the-test/), 2026-12-20
- [The model never needs the DNI](https://kenethruizgtz.github.io/notes/pii-placeholders/), 2026-12-20
- [Put the policy in code, not in the prompt](https://kenethruizgtz.github.io/notes/policy-in-code/), 2026-12-20
<!-- notes ends -->

---

<sub>📫 keneth.r2studio@gmail.com · [LinkedIn](https://www.linkedin.com/in/keneth-ruiz-9b10241b0/) · [CV (PDF)](https://kenethruizgtz.github.io/keneth-ruiz-cv.pdf) · [kenethruizgtz.github.io](https://kenethruizgtz.github.io) · The project grid and the test board rebuild themselves from each repo's results with a [GitHub Action](.github/workflows/build.yml).</sub>
