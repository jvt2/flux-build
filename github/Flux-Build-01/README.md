# Flux Build 01 | Intelligence Under Constraints
48 hours • 8 GB total RAM • four CPU cores • no GPU or swap

A customer reports two charges. Build a local AI agent that checks the evidence, decides what to do and explains its decision in the customer's language. All money and records are fictional.

## First five minutes
1. Extract the ZIP. Open a terminal in the folder containing server.py.
2. Run python3 server.py (Windows: py -3 server.py). Python 3.10+ and no packages required.
3. Visit http://127.0.0.1:8048/cases/D000 and compare the referenced payment with the other records. Why is a refund premature?
4. In another terminal run python3 starter.py. Replace decide() with your agent. The starter runs in dry-run mode. Restart the server to clear decisions.

## Practice policy
Use practice.json with 500 customers, 5,000 transactions and 100 disputes in English, Spanish and Portuguese. Amounts are integer minor units. Minute is a relative time. Match the reference within that customer by order, currency, amount and merchant.
- Missing reference? Ask for one before taking action.
- Unknown or contradictory status? Escalate for review.
- Two posted payments for one order? Simulate refunding only the later charge.
- Pending authorization, prior refund or separate orders? Explain the evidence without refunding.
Return a short customer message and record evidence IDs, tool results and action. Never use real payment services.

## API on 127.0.0.1:8048
GET /cases lists complaints. GET /cases/D001 includes history and any decision.
POST /resolve/D001 accepts JSON with action (ask, explain, escalate or refund), a nonempty reason and, for refunds, a posted transaction ID in transaction. Identical retries return the saved decision. Changes return 409. The mock validates structure and ownership. Your agent must enforce policy.
Example for D000: {"action":"explain","reason":"El segundo movimiento está pendiente."}
examples.json contains 20 public expected decisions. Use them for testing only. The other 80 are practice cases. Judges use separate unseen data.

## Team checklist
- Agree on roles and create your own repository.
- Select an open-source model and document its license. All AI components must run locally, including embeddings. No remote inference. Maximum 8B active parameters. Model weights are not included.
- Run the mock, implement tools and test all 20 examples without reading answers at inference time.
- Test the whole system inside the memory limit, including OS and services. Record peak RAM and latency.
- Prepare repo access, reproducible setup, architecture diagram, limitations and a three-minute demo. Keep credentials out of the repo.
