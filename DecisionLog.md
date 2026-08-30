# Decision Log — Travelers' Inn Revenue Optimization Project

## Q1 — Clarifying Questions
Before commencing development on the `hotel.db` pipeline, several operational and data-level ambiguities required clarification with project stakeholders:
*   **What defines a revenue-leaking event?** Stakeholders confirmed that both explicit cancellations and "no-shows" constitute a total loss of nightly room yield.
*   **What is the minimum actionable timeline for hotel operations?** The front-desk and revenue management teams specified a strict 48-hour operational SLA buffer to successfully re-market or overbook an endangered room.
*   **Are structural changes permissible?** Stakeholders explicitly ruled out physical expansions (adding rooms) or changes to staffing caps, narrowing our focus strictly to algorithmic and software-driven revenue optimization.

## Q2 — Defining the Problem Statement
The Travelers' Inn faces significant top-line revenue leakage caused by unpredictable room cancellations and guest no-shows, leaving highly perishable room inventory un-filled. 

**Problem Statement:** 
To protect and optimize nightly room yields, this project develops an integrated machine learning classification pipeline driven directly by the `hotel.db` relational database. The system must accurately flag high-risk reservation drop-offs at least 48 hours in advance, transforming status forecasting into an actionable, supervised binary classification task that empowers revenue managers to safely deploy dynamic pricing, target spot-discounts, and execute calculated overbooking rules.

## Q3 — Key Decisions During the Solution Development

### 1. Problem Definition Decisions
*   **Focus on Cancellation/No-Show Prediction:** Directly addresses the primary revenue leakage vector flagged by stakeholders, rather than optimizing non-financial metrics like customer review sentiments.
*   **Dynamic Pricing Optimization via Risk Thresholds:** Shifted from forecasting exact pricing numbers (regression) to predicting risk bands (classification). This allows managers to dynamically adjust rates or trigger overbooking rules based on risk confidence.
*   **Scope Exclusion:** Confined project boundaries purely to algorithmic and software efficiency constraints by explicitly excluding physical hotel expansion or aggressive hiring models.

### 2. Technical & Architectural Decisions
*   **Supervised Binary Classification Framing:** Consolidated room statuses into a binary target (`cancellation/no_show` vs. `checked_in`). This streamlined ML training and simplified downstream alerting compared to a noisy multi-class approach.
*   **Random Forest Classifier with Balanced Class Weights:** Selected over Gradient Boosted Trees (XGBoost/LightGBM) and Baseline Logistic Regression. It handles tabular features exceptionally well, outputs clear feature importances for business audits, and inherently compensates for dataset target imbalances.
*   **48-Hour Operational SLA Window:** Standardised the prediction window to a 48+ hour buffer, maximizing operational feasibility for the front-desk team and eliminating un-actionable short-notice tasks.

### 3. Data & Schema Decisions
*   **Direct SQLite Extraction:** Extracted data directly from `hotel.db` tables (`bookings`, `reviews`) using a programmatic pipeline with explicit file-existence assertions. This avoids the security risks and data degradation of converting tables into loose CSVs.
*   **Stratified Train/Test Splitting:** Implemented stratified partitioning instead of a basic randomized split to ensure that validation splits perfectly mirror the naturally imbalanced distribution of successful check-ins vs. cancellations.
*   **Categorical Text Harmonization:** Enforced strict string normalization and casing clean-ups. This collapsed a sparse, noisy encoding matrix down from 77 duplicate dimensions, eliminating "unknown category" errors during model evaluation.
*   **Custom Feature Engineering:** Engineered tailored operational features, such as `is_short_notice_booking`, to isolate booking behaviors relative to the critical 48-hour business timeline.

## Q4 — Use of the AI Assistant
The AI assistant served as an iterative pair-programmer and database architect throughout the lifecycle of the project:
*   **SQL Pipeline Prototyping:** Assisted in drafting automated SQLite query extractions and constructing clean table relationships between `bookings` and `reviews`.
*   **Feature Dimension Debugging:** Helped diagnose and resolve an inflation issue where un-normalized categorical text expanded the `OneHotEncoder` matrix to 77 duplicate dimensions, providing the preprocessing code needed to collapse the feature space.
*   **ML Architecture Brainstorming:** Evaluated trade-offs between regression and classification models, confirming the validity of using a class-weighted Random Forest for highly imbalanced operational datasets.

## Q5 — Next Steps
If granted an additional development sprint, the next technical and operational milestones include:
*   **Database Query Optimization:** Implement explicit column indexing on highly queried foreign keys and date columns within `hotel.db` to maintain rapid data extraction as transaction volumes scale.
*   **Real-Time API & PMS Integration:** Wrap the trained Random Forest model in a lightweight REST API (e.g., FastAPI) to push real-time cancellation risk scores directly back into the hotel's Property Management System (PMS) dashboard.
*   **Automated Retraining & Backup Routines:** Establish automated pipelines to periodically retrain the classification model on fresh checkout data, coupled with scheduled database backup routines to preserve historical training states securely.
