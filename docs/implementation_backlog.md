# TrustShield Implementation Backlog

## Scope and Goal
This backlog defines a delivery plan for a polished v1 portfolio release of TrustShield. The primary objective is a complete, production-style Financial Fraud module integrated into a unified Streamlit platform with explainability, monitoring, tests, and CI.

## Delivery Principles
- Complete one vertical slice before expanding to additional engines.
- Keep interfaces stable and consistent across engines.
- Prioritize reproducibility and documentation for interview discussion.
- Use small, reviewable commits with clear milestone tags.

## v1 Definition of Done
- A recruiter can run the app locally and evaluate an end-to-end fraud workflow.
- Fraud engine supports training, inference, risk banding, and explanation outputs.
- Monitoring page shows model metrics and basic drift signals.
- Automated tests run in CI on push and pull requests.
- README includes architecture, setup, results, screenshots, and limitations.

## Standard Risk Engine Contract
All engines must return a common structure:

```json
{
  "engine_name": "financial_fraud",
  "model_version": "v1.0.0",
  "risk_score": 0.91,
  "risk_band": "High",
  "prediction": 1,
  "confidence": 0.97,
  "top_factors": [
    {"feature": "amount", "impact": 0.31},
    {"feature": "distance_from_home", "impact": 0.22}
  ],
  "explanation": "High amount, unusual location, and prior declines increased risk.",
  "timestamp_utc": "2026-07-06T10:30:00Z"
}
```

## Sprint Plan (6 Weeks)

### Sprint 1: Platform Hardening (Week 1)
Outcome: Stable project foundation, contracts, and dev tooling.

Issues:
- TS-001: Create config layer for paths, seeds, thresholds, and model versioning.
- TS-002: Add logging utility and standard log format for training/inference.
- TS-003: Define risk engine response schema and validator utilities.
- TS-004: Add Make-style task aliases or script commands for run/test/train.
- TS-005: Set up tests folder structure with unit-test conventions.
- TS-006: Add lint/test GitHub Actions workflow.

Definition of done:
- Config values are loaded from a single source.
- Contract validation fails clearly on malformed outputs.
- CI runs tests and reports pass/fail status.

Suggested commits:
1. chore: add project config module and defaults
2. chore: add logging utilities and shared constants
3. feat: add risk engine schema and validation helpers
4. test: add initial unit test scaffold and fixtures
5. ci: add GitHub Actions workflow for lint and tests

### Sprint 2: Fraud Engine Baseline (Week 2)
Outcome: Repeatable fraud model baseline with persisted artifacts.

Issues:
- TS-007: Create fraud dataset loader abstraction (sample now, real later).
- TS-008: Build feature engineering pipeline for baseline features.
- TS-009: Train baseline classifier and persist model artifact.
- TS-010: Persist training metadata (metrics, feature list, model version).
- TS-011: Add evaluation report export to reports folder.

Definition of done:
- One command trains model and writes reproducible outputs.
- Metrics include precision, recall, PR-AUC, ROC-AUC.
- Artifact loading works for downstream inference.

Suggested commits:
1. feat: add fraud data loader abstraction and sample adapter
2. feat: add baseline feature engineering pipeline
3. feat: add baseline training pipeline and artifact persistence
4. feat: add metric report generation to reports directory
5. test: add baseline pipeline tests

### Sprint 3: Inference and Explainability (Week 3)
Outcome: Case-level inference with standardized risk outputs and explanations.

Issues:
- TS-012: Implement fraud inference service with risk contract output.
- TS-013: Add configurable thresholding and risk-band mapping.
- TS-014: Integrate SHAP for global and local explanations.
- TS-015: Add explanation text builder for analyst-readable narratives.
- TS-016: Add tests for contract integrity and explanation generation.

Definition of done:
- Inference output always validates against schema.
- Explanations include top factors and confidence.
- Unit tests cover happy path and edge cases.

Suggested commits:
1. feat: add fraud inference service and response contract mapping
2. feat: add threshold and risk-band strategy configuration
3. feat: add SHAP explanation service
4. feat: add narrative explanation builder
5. test: add inference and explanation test coverage

### Sprint 4: Dashboard UX for Fraud Investigations (Week 4)
Outcome: Analyst-focused Streamlit experience for fraud triage.

Issues:
- TS-017: Upgrade Financial Fraud page with filterable risk feed.
- TS-018: Add case detail panel with top factors and narrative explanation.
- TS-019: Add score distribution and risk-band visual summaries.
- TS-020: Add model metadata section (version, train date, metrics snapshot).
- TS-021: Add robust error handling for missing model/artifacts.

Definition of done:
- App runs without manual code edits.
- Analysts can inspect high-risk cases interactively.
- Missing artifacts show clear remediation guidance.

Suggested commits:
1. feat: redesign fraud dashboard with investigation workflow
2. feat: add case detail explanation panel
3. feat: add model metadata and risk distribution visuals
4. fix: add graceful handling for missing artifacts
5. test: add smoke checks for dashboard data functions

### Sprint 5: Monitoring and Quality Gates (Week 5)
Outcome: Observable model behavior over time.

Issues:
- TS-022: Add Model Monitoring page to app navigation.
- TS-023: Add confusion matrix, PR curve, and score distribution charts.
- TS-024: Add simple drift indicators for feature and score shifts.
- TS-025: Add prediction logging format for future monitoring datasets.
- TS-026: Add regression tests for key fraud metrics and outputs.

Definition of done:
- Monitoring page renders from stored reports/artifacts.
- Drift indicators clearly show baseline vs current window.
- Regression tests protect core output contract.

Suggested commits:
1. feat: add model monitoring page scaffold
2. feat: add monitoring visualizations and metric loaders
3. feat: add basic drift indicator utilities
4. feat: add prediction logging format and storage path
5. test: add regression checks for model outputs

### Sprint 6: Release Engineering and Portfolio Packaging (Week 6)
Outcome: Publicly presentable v1 release.

Issues:
- TS-027: Add Dockerfile for local containerized run.
- TS-028: Add README runbook with setup, architecture, and screenshots.
- TS-029: Add final technical report in reports folder.
- TS-030: Add release notes and tag v1.0.0.
- TS-031: Add About page summarizing project thesis and roadmap.

Definition of done:
- New contributor can run app with documented commands.
- Repository communicates business value and technical depth.
- Release tagged and ready for portfolio sharing.

Suggested commits:
1. build: add Dockerfile and container run instructions
2. docs: expand README with architecture, usage, and screenshots
3. docs: add technical report and model performance summary
4. feat: add About page for platform narrative
5. chore: release v1.0.0 notes and tag preparation

## Suggested Branch and Merge Strategy
- Main branch: protected and releasable state.
- Feature branches: one branch per issue ID.
- Pull request size target: 150 to 400 changed lines when possible.
- Merge style: squash merge with issue ID in title.

Pull request title format:
- TS-012: Implement fraud inference service and response contract

## Test Strategy by Layer
- Unit tests: risk mapping, schema validation, feature transforms, utility functions.
- Integration tests: train then infer workflow on sample dataset.
- App smoke tests: page-level data loading and fallback behavior.

## Minimal CI Pipeline
- Job 1: Install dependencies.
- Job 2: Run lint/static checks.
- Job 3: Run tests.
- Job 4: Upload test and coverage artifacts.

## Deferred to v1.1 and Beyond
- Fake Reviews full NLP pipeline.
- Misinformation full classifier integration.
- Agent Investigator narrative generation with LLM.
- Advanced drift tooling and alerting.
- Multi-model benchmarking with LightGBM and CatBoost.

## Immediate Next Actions
1. Open issues TS-001 through TS-006 and start Sprint 1.
2. Implement risk engine schema before adding new dashboard complexity.
3. Keep all new module outputs compliant with the standard contract.
