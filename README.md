# Incident Investigator

An LLM agent that finds the root cause of cloud service failures, cites the evidence behind each diagnosis, and says "not enough evidence" when it cannot support one.

**Status:** in development. No benchmark results yet; they will be published here with the code that produced them.

## Problem

When a service breaks, an engineer searches logs, metrics, configurations and runbooks to find the cause. LLM agents can do this search, but they often stop at a symptom, cite evidence that does not support the claim, or trust log text that an attacker can influence.

## Design

1. **Investigate.** The agent queries logs, metrics, Kubernetes state and configurations through MCP tools.
2. **Retrieve.** Relevant runbooks are retrieved for the symptoms seen so far.
3. **Verify.** Every cited piece of evidence is checked against the raw tool output it claims to come from.
4. **Answer or abstain.** A diagnosis is returned only when its evidence passes verification.

The first building block, the evidence verifier, is in `src/incident_investigator/verifier.py`.

## Evaluation plan

- **Benchmark:** [Cloud-OpsBench](https://github.com/LLM4Ops/Cloud-OpsBench) (754 fault cases, 57 fault types, saved snapshots, no live cluster).
- **Baseline:** a ReAct agent with the same model and token budget.
- **Measures:** diagnosis accuracy, run-to-run consistency, abstention, token cost and latency.
- **Stress tests:** poisoned log lines and incidents with key evidence withheld.
- **Leakage check:** runbooks must not contain benchmark answers.

## Roadmap

- [x] Evidence model and verifier with tests
- [ ] Reproduce the ReAct baseline on a pinned benchmark version
- [ ] Agent loop with verification and abstention
- [ ] Runbook retrieval with leakage check
- [ ] Poisoned-log and withheld-evidence tests
- [ ] API, traces, incident-replay demo and CI regression gate

## Run the tests

```
python -m unittest discover -s tests
```

## Related work

[Cloud-OpsBench](https://arxiv.org/abs/2603.00468), [SREGym](https://github.com/SREGym/SREGym), [OpenSRE](https://github.com/Tracer-Cloud/opensre), and [When AIOps Become "AI Oops"](https://arxiv.org/abs/2508.06394) on telemetry manipulation.
