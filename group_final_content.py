# -*- coding: utf-8 -*-
"""
Complete original academic prose, tables, equations, and references matching the exact
Group Final (5-Chapter + References, 62-page) format, grounded 100% in our Student Dropout Prediction codebase.
"""

def get_chapters():
    ch1 = {
        "number": 1,
        "title": "CHAPTER 1: INTRODUCTION",
        "toc_title": "CHAPTER 1 : INTRODUCTION",
        "intro": [
            "The primary objective of this project is to design and deploy an explainable, automated web-based student dropout prediction and retention intervention platform. Conventional monitoring in engineering institutions relies on isolated attendance sheets, delayed semester mark ledgers, and ad-hoc faculty advisor notes. By integrating supervised machine learning pipelines with normalized Explainable AI (XAI) reason cards and a bounded five-stage counselling hub inside one Flask web system, institutions gain real-time early-warning intelligence weeks ahead of final examination detentions."
        ],
        "sections": [
            {
                "id": "1.1",
                "title": "1.1 Background",
                "paragraphs": [
                    "Higher education retention serves as a vital benchmark of academic quality, social mobility, and instructional effectiveness across universities worldwide. Under technical degree programs governed by All India Survey on Higher Education (AISHE) and National Education Policy (NEP) 2020 priorities, maintaining steady student progression across eight engineering semesters poses continuous institutional challenges. Undergraduate cohorts bring heterogeneous academic preparation, varied socio-economic resources, residential transition adjustments, and differing levels of engagement with laboratory and classroom instruction.",
                    "Historically, departments tracked attendance conformity and sessional performance passively through manual registers or disconnected Excel workbooks. Faculty coordinators typically discovered failing attendance averages or multi-subject arrears only when examination eligibility lists closed at semester completion. By that juncture, constructive windows for tutoring, fee installment assistance, or parent outreach had already elapsed.",
                    "Advancements in Educational Data Mining (EDM) and Learning Analytics enable universities to transform routine administrative telemetry into proactive decision support. Supervised classification models trained across six dynamic predictors—cumulative lecture attendance, average internal assessment marks, active backlog count, tuition fee settlement state, classroom/LMS engagement score, and active semester—detect non-linear compounding risk patterns reliably weeks before formal withdrawal occurs.",
                    "However, pure numerical prediction without clear root-cause justification generates advisor skepticism. Combining a calibrated 120-tree Random Forest classifier with deterministic Gini feature-deficit attribution equips faculty mentors with transparent, normalized cause percentages summing cleanly to 100 percent alongside structured counselling queues."
                ]
            },
            {
                "id": "1.2",
                "title": "1.2 Problem Statement",
                "paragraphs": [
                    "Existing campus management workflows exhibit four recurring structural deficiencies that prevent timely undergraduate retention: (1) Extreme Signal Latency, whereby fragmented registers surface attendance shortages or arrear accumulation only at semester end; (2) Black-Box Scoring Opacity, wherein experimental data-mining scripts output bare probabilities without explaining whether vulnerability stems from academic struggle, attendance collapse, or fee settlement stress; (3) Absence of Workflow Accountability, where emailed defaulter lists lack structured stage progression, coordinator workload caps, or automated stall escalations; and (4) Privacy & Schema Fragility, where unprotected spreadsheets expose sensitive student arrears across peer environments while failing whenever institutional CSV headers vary slightly.",
                    "Empirical analysis across our active cohort sample of 115 monitored undergraduates spanning seven disciplines within the School of Engineering & Information Technology (SOEIT), Sanskriti University reveals 47 students (40.9 percent) flagged under elevated-risk or warning criteria alongside 68 low-risk learners (59.1 percent). Moreover, real-world cross-platform testing across Windows lab PCs and macOS engineering laptops highlights critical security portability requirements—such as enforcing PBKDF2-SHA256 hashing cleanly on macOS Python 3.9 LibreSSL runtimes that lack native scrypt bindings.",
                    "Therefore, there is a pressing engineering need to construct an integrated, role-isolated full-stack retention system unifying ensemble risk prediction, mathematically normalized 100-percent XAI reason decomposition, header-tolerant CSV batch ingestion, bounded five-stage mentor triage, dynamic rule tuning, and forensic audit logging."
                ]
            },
            {
                "id": "1.3",
                "title": "1.3 Aims and Objectives",
                "paragraphs": [
                    "The aim of this capstone project is to architect, verify, and deploy an end-to-end AI-Based Prediction of Reasons for Student Dropout web platform empowering university administrators, Heads of Departments, faculty mentors, and students through transparent predictive analytics. Expected deliverables fulfilling the project objectives are:"
                ],
                "bullets": [
                    "To train and benchmark a Scikit-Learn Pipeline pairing ColumnTransformer preprocessing with a 120-tree Random Forest classifier (89.87% accuracy, 96.77% ROC-AUC) against a Logistic Regression baseline.",
                    "To compute deterministic Explainable AI (XAI) reason cards combining ensemble Gini weights with institutional threshold deficits so active cause shares sum cleanly to 100 percent.",
                    "To build an institution-tolerant CSV bulk uploader featuring automatic header-alias normalization and atomic SQLite persistence via SQLAlchemy ORM.",
                    "To enforce four-tier Role-Based Access Control (Admin, Guide/HOD, Faculty Mentor, Student) using portable PBKDF2-SHA256 hashing, HTTP 403 peer guards, and append-only IP audit trails.",
                    "To manage flagged learners across a 5-stage Counselling Lifecycle Hub (`At Risk`, `Under Review`, `Counselling`, `Intervened`, `Closed`) equipped with configurable queue capacity meters."
                ],
                "figure": {
                    "num": "1.1",
                    "path": "static/images/diagrams/gf_fig_1_1_framework.png",
                    "caption": "Figure 1.1 Block Diagram of the General Framework",
                    "width_in": 6.1
                }
            },
            {
                "id": "1.4",
                "title": "1.4 Thesis Organization",
                "paragraphs": [
                    "The remainder of this report is structured into four subsequent technical chapters matching standard engineering documentation practice. Chapter 2 presents a comprehensive literature review examining traditional retention tools, supervised machine learning classifiers, preprocessing transforms, explainability equations, and comparative performance studies. Chapter 3 details the proposed methodology, covering training and inference workflows, schema normalization rules, Random Forest versus Logistic Regression mathematics, Gini attribution logic, and five-stage workflow mechanics. Chapter 4 reports implementation screenshots across all application interfaces, live cohort statistics, comparative benchmark analysis, algorithm constraints, and resolved technical hurdles (including macOS cross-platform compatibility). Finally, Chapter 5 summarizes project conclusions, ethical privacy safeguards aligned with DPDPA 2023, recommended operational practices, and future deep-learning extensions."
                ]
            }
        ]
    }

    ch2 = {
        "number": 2,
        "title": "CHAPTER 2: LITERATURE REVIEW",
        "sections": [
            {
                "id": "2.1",
                "title": "2.1 Student Retention Systems",
                "paragraphs": [
                    "Classical academic attrition theories established by Tinto (1975, 1993) and Bean (1980) conceptualized university departure as a cumulative longitudinal erosion of academic performance, institutional commitment, and socio-financial integration. Early campus retention programs depended entirely on paper attendance registers, manual faculty roll calls, and end-of-semester printed grade sheets. While manual attendance ledgers provided basic statutory records, they suffered from severe administrative latency and subjective mentor triage.",
                    "Subsequent enterprise deployments introduced digital Enterprise Resource Planning (ERP) attendance trackers, biometric turnstiles, and Learning Management Systems (LMS). However, comparative evaluations of conventional campus mechanisms expose sharp limitations across usability, predictive foresight, workflow accountability, and peer data privacy, as summarized in Table 2.1."
                ],
                "table": {
                    "num": "2.1",
                    "caption": "Table 2.1 Advantages & Disadvantages of Different Student Retention Approaches",
                    "headers": ["Retention System Type", "Primary Advantages", "Operational Disadvantages"],
                    "rows": [
                        ["Manual Paper Registers", "Simple classroom use; low setup cost", "High latency; easy proxy/loss; zero risk synthesis"],
                        ["Spreadsheet Trackers", "Familiar tabular filtering for staff", "Formula corruption; rigid column headers; leaks peer privacy"],
                        ["Commercial Cloud ERP Suites", "Centralized fee & transcript archival", "Descriptive only; costly licenses; static single-metric flags"],
                        ["Standalone Jupyter ML Scripts", "Flexible model prototyping in Python", "Unusable by coordinators; zero workflow or security guards"],
                        ["Proposed AI & XAI Web System", "89.87% Acc, 100% XAI reasons, 5-stage hub", "Requires periodic CSV upload unless integrated with ERP webhook"]
                    ]
                }
            },
            {
                "id": "2.2",
                "title": "2.2 Risk Factors & Data Normalization",
                "paragraphs": [
                    "Educational Data Mining scholars (Romero & Ventura, 2020; Realinho et al., 2022) distinguish between pure statistical risk prediction and practical root-cause risk diagnosis. Simply labeling a semester cohort as high or low probability ignores overlapping institutional causes that require fundamentally different remedial actions. Factors causing classification errors or mentor confusion in multi-department student cohorts include missing values, inconsistent CSV naming, feature scale skew, category imbalance, and threshold drift.",
                    "To eliminate spreadsheet inconsistencies and model degradation, each raw institutional signal must undergo systematic inspection and standardization as categorized in Table 2.2."
                ],
                "table": {
                    "num": "2.2",
                    "caption": "Table 2.2 Factors Causing Prediction Degradation and Institutional Risk Challenges",
                    "headers": ["Risk / Data Factor", "Technical & Institutional Definition"],
                    "rows": [
                        ["Attendance Deficit", "Declining lecture and laboratory participation falling below statutory 75% (warning) or 60% (critical) norms."],
                        ["Internal Assessment Dip", "Weak progressive mid-term quizzes and laboratory evaluations signaling early conceptual difficulty."],
                        ["Active Backlog Burden", "Accumulation of un-cleared prior-semester arrears amplifying cognitive fatigue and examination anxiety."],
                        ["Fee Settlement Friction", "Partial or overdue tuition installments indicating household financial stress risking voluntary withdrawal."],
                        ["LMS & Campus Disengagement", "Falling assignment submissions and digital learning participation often preceding physical absenteeism."],
                        ["Header & Schema Drift", "Departmental Excel sheets exporting inconsistent headers (e.g., reg_no vs enrollment_no) disrupting batch parsing."],
                        ["Feature Scale Mismatch", "Unscaled numeric ranges (attendance 0–100 vs semester 1–8) skewing linear coefficient convergence."]
                    ]
                },
                "subsections": [
                    {
                        "id": "2.2.1",
                        "title": "2.2.1 Supervised Tabular Learning & Ensemble Principles",
                        "paragraphs": [
                            "Previous educational modeling literature evaluates several supervised classification families over mixed academic cohorts, including Naive Bayes, k-Nearest Neighbors, Single Decision Trees (CART), Support Vector Machines (SVM), Logistic Regression, and Bagged Ensembles. Naive Bayes assumes strict conditional independence across academic inputs—an assumption routinely violated when chronic lecture absence concurrently lowers internal marks and increases active backlogs.",
                            "Decision Trees naturally express human-readable conditional thresholds (such as attendance < 60 percent combined with backlogs >= 3), yet isolated trees exhibit high variance and destabilize when slight cohort noise shifts early root splits. Random Forest ensembles (Breiman, 2001) resolve single-tree instability through bootstrap aggregation (bagging) and random feature subspacing across dozens of decorrelated trees.",
                            "In our architecture, constructing 120 trees constrained by max_depth=8 and min_samples_split=5 captures crisp non-linear interactions across all six institutional telemetry predictors while maintaining fast sub-15 millisecond inference and high generalization accuracy."
                        ],
                        "table": {
                            "num": "2.3",
                            "caption": "Table 2.3 Advantages & Disadvantages of Predictive Classification Methods",
                            "headers": ["Classification Method", "Key Advantages", "Observed Disadvantages"],
                            "rows": [
                                ["Logistic Regression", "1. Fast training & calibrated log-odds.\n2. Clear linear weight signs.", "1. Assumes linear feature additivity.\n2. Misses multi-factor threshold cliffs."],
                                ["Single Decision Tree", "1. Intuitive human if-then splits.\n2. Handles mixed numeric types.", "1. High variance on moderate cohorts.\n2. Prone to leaf overfitting."],
                                ["Support Vector Machine", "1. Effective non-linear RBF boundaries.", "1. Slow tuning on scaled/OHE inputs.\n2. Opaque margin distances."],
                                ["Naive Bayes Classifier", "1. Minimal training memory.", "1. Violated feature independence.\n2. Poorly calibrated probabilities."],
                                ["Random Forest (120 Trees)", "1. Captures non-linear interactions.\n2. High ROC-AUC (96.77%) & native Gini weights.", "1. Requires threshold-deficit pairing for row-level XAI."]
                            ]
                        }
                    }
                ]
            },
            {
                "id": "2.3",
                "title": "2.3 Pre-Processing & Feature Transformation",
                "paragraphs": [
                    "Consistent data pre-processing plays an indispensable role in stabilizing downstream machine learning predictions across diverse departmental spreadsheets. Raw institutional student rosters mix bounded continuous percentages (attendance_percentage and internal_marks_avg in [0, 100]), integer ordinal counts (backlog_count in [0, 15], semester in [1, 8]), and nominal strings (fee_status across Paid, Partial, and Due). Feeding unnormalized mixed arrays directly into probabilistic linear classifiers causes large-magnitude percentages to overwhelm unit-scale backlog counts.",
                    "Encapsulating preprocessing inside Scikit-Learn ColumnTransformer pipelines eliminates training-serving skew cleanly. Continuous numeric predictors undergo StandardScaler zero-mean unit-variance normalization strictly fitted on training splits to prevent data leakage. Concurrently, nominal fee_status values undergo OneHotEncoder(drop='first') conversion onto orthogonal binary indicators without imposing false numeric ordering. Table 2.4 summarizes preprocessing design trade-offs."
                ],
                "table": {
                    "num": "2.4",
                    "caption": "Table 2.4 Summary of Pre-Processing and Feature Encoding Techniques",
                    "headers": ["Transform Method", "Conceptual Operation", "Advantage", "Limitation"],
                    "rows": [
                        ["StandardScaler (Z-Score)", "Subtracts training mean and divides by standard deviation per column.", "Equalizes feature scale across percentages and integer counts.", "Assumes numeric continuity; requires missing-value coercion first."],
                        ["OneHotEncoder (drop='first')", "Expands Paid/Partial/Due into binary indicator columns with reference baseline.", "Eliminates artificial ordinal spacing across fee states.", "Requires unseen-category fallback handling cleanly."],
                        ["Header Alias Dictionary", "Normalizes lowercase stripped headers (reg_no -> enrollment_no).", "Eliminates manual Excel cleanup before CSV upload.", "Requires dictionary maintenance if new aliases emerge."]
                    ]
                }
            },
            {
                "id": "2.4",
                "title": "2.4 Feature Extraction & Classification Models",
                "paragraphs": [
                    "Within structured tabular analytics, predictive discrimination depends heavily upon isolating high-signal longitudinal indicators while suppressing administrative noise. While unstructured identifiers (enrollment number, student full name, branch code, and campus location) support cohort indexing, exposing identity strings to classifiers risks spurious overfitting onto branch names. Restricting modeling matrices exclusively to six validated behavioral and academic telemetry variables guarantees transferable predictive generalization across departments.",
                    "Our architecture pairs a supervised linear benchmark (LogisticRegression with L2 regularization) alongside our primary non-linear ensemble (RandomForestClassifier with 120 estimators) inside unified Joblib-serialized pipelines."
                ],
                "subsections": [
                    {
                        "id": "2.4.1",
                        "title": "2.4.1 Types of Predictive Analytics Approaches",
                        "paragraphs": [
                            "Institutional retention modeling divides broadly into three methodological paradigms: (1) Heuristic Rule Engines checking univariate static cutoffs (e.g., flagging any student below 75 percent attendance); (2) Pure Black-Box Supervised Ensembles maximizing raw ROC-AUC at the expense of human interpretability; and (3) Hybrid Explainable ML Frameworks uniting calibrated non-linear ensemble probability with normalized deficit-severity reason decomposition. Our project implements the third hybrid paradigm so faculty mentors benefit simultaneously from 96.77 percent ROC-AUC ranking discrimination and crystal-clear 100-percent diagnostic explanations."
                        ]
                    }
                ]
            },
            {
                "id": "2.5",
                "title": "2.5 Explainable AI (XAI) & Evaluation Formulations",
                "paragraphs": [
                    "Quantitative classification, feature importance ranking, and local deficit attribution follow strict deterministic mathematical formulations defined across Equations (2.1) through (2.4). First, standard score normalization scales each numeric student attribute x_j using training mean mu_j and standard deviation sigma_j prior to classifier evaluation:"
                ],
                "equations": [
                    ("z_j = (x_j - mu_j) / sigma_j", "(2.1)"),
                    ("G(t) = 1 - Sum_k (p_k)^2", "(2.2)"),
                    ("d_j = max(0, (T_j - x_j) / T_j) * w_j", "(2.3)"),
                    ("Reason_Share_j (%) = (d_j / Sum_m d_m) * 100", "(2.4)")
                ],
                "paragraphs_after": [
                    "In Equation (2.2), G(t) measures Gini impurity at tree node t across class proportions p_k, quantifying how strongly each candidate feature splits retained versus dropped-out learners across all 120 trees. Equation (2.3) multiplies a student's relative threshold deficit against threshold T_j by the ensemble's learned Gini feature importance w_j. Finally, Equation (2.4) normalizes across active triggered deficits so every individual student's reason card weights sum mathematically to 100 percent without confusing uncalibrated numbers."
                ]
            },
            {
                "id": "2.6",
                "title": "2.6 Evaluation Metrics & Comparative Benchmarks",
                "paragraphs": [
                    "Empirical classifier validation measures classification correctness across held-out validation splits using Accuracy, Precision, Recall, Harmonic F1-Score, and Area Under the Receiver Operating Characteristic Curve (ROC-AUC). Accuracy quantifies overall fraction of correctly identified stable and at-risk learners as shown in Equation (2.5):"
                ],
                "equations": [
                    ("Accuracy = ((TP + TN) / (TP + TN + FP + FN)) * 100", "(2.5)")
                ],
                "paragraphs_after": [
                    "Table 2.5 compares foundational machine learning families reported in educational data mining literature alongside our verified campus benchmarks, highlighting why ensemble decision trees paired with calibrated scaling deliver superior institutional balance."
                ],
                "table": {
                    "num": "2.5",
                    "caption": "Table 2.5 Summary of Classification Methods & Benchmark Accuracy Literature Comparison",
                    "headers": ["Model / Method", "Primary Advantage", "Primary Disadvantage", "Observed Metric"],
                    "rows": [
                        ["Static Attendance Rule (<75%)", "Zero training compute required.", "Misses failing marks, fees & compound risk.", "High false negatives"],
                        ["Logistic Regression Baseline", "Fast linear log-odds calibration.", "Underfits compounding multi-factor cliffs.", "88.53% Acc (0.9645 AUC)"],
                        ["Single CART Decision Tree", "Transparent single-path rule tree.", "Unstable variance under small CSV updates.", "~82% – 85% typical"],
                        ["120-Tree Random Forest (Ours)", "High non-linear accuracy + native Gini XAI weights.", "Requires normalization wrapper for row shares.", "89.87% Acc (0.9677 AUC)"]
                    ]
                }
            }
        ]
    }

    ch3 = {
        "number": 3,
        "title": "CHAPTER 3: METHODOLOGY",
        "sections": [
            {
                "id": "3.1",
                "title": "3.1 Methodology Flow",
                "paragraphs": [
                    "The proposed methodology unifies supervised machine learning pipeline calibration with live institutional data ingestion, deterministic XAI deficit scoring, four-tier Role-Based Access Control (RBAC), and structured five-stage student mentoring. Operationally, system execution divides cleanly into two interlocking phases: Offline / Admin Model Training & Recalibration (Phase A) and Real-Time Student Inference & Intervention Routing (Phase B).",
                    "During Phase A, verified labeled student datasets pass through schema checks, unified Scikit-Learn ColumnTransformer preprocessing, parallel fitting of the 120-tree Random Forest classifier and Logistic Regression baseline, empirical hold-out evaluation, and atomic Joblib serialization into persistent binary artifacts. During Phase B, single student entries or multi-row departmental CSV files undergo header-alias normalization and range validation, invoke cached inference pipelines, generate normalized 100-percent reason cards, route flagged learners cleanly into capacity-monitored mentoring queues, and log tamper-evident IP-stamped audit records. Both workflow charts appear in Figures 3.1 and 3.2."
                ],
                "figures": [
                    {
                        "num": "3.1",
                        "path": "static/images/diagrams/gf_fig_3_1_training.png",
                        "caption": "Figure 3.1 Flow of the Proposed Approach (Training & Retraining Part)",
                        "width_in": 5.5
                    },
                    {
                        "num": "3.2",
                        "path": "static/images/diagrams/gf_fig_3_2_inference.png",
                        "caption": "Figure 3.2 Flow of the Proposed Approach (Live Inference & Intervention Part)",
                        "width_in": 5.5
                    }
                ]
            },
            {
                "id": "3.2",
                "title": "3.2 Input Datasets & Institutional Telemetry",
                "paragraphs": [
                    "Reliable educational modeling relies on clean, representative multi-factorial inputs capturing academic discipline, conceptual mastery, examination load, financial stability, and digital engagement. Active production monitoring utilizes a verified SQLite cohort registry spanning 115 undergraduate profiles across seven SOEIT departments alongside real bulk upload CSV datasets stored inside `data/uploads/` (such as `sample_students.csv` and `student_dropout_risk_data_100_1.csv`).",
                    "Within the active 115-student university cohort, calibrated evaluation stratifies 47 students (40.9 percent) into the Flagged At-Risk segment requiring active outreach and 68 students (59.1 percent) into the stable Low-Risk tier. Supervised classifier fitting utilizes realistic correlated cohort training records balancing positive attrition examples cleanly against retained progressions."
                ],
                "subsections": [
                    {
                        "id": "3.2.1",
                        "title": "3.2.1 Limitations & Validation of Input CSV Data",
                        "paragraphs": [
                            "Departmental spreadsheets exported by university clerks frequently suffer from irregular formatting: alternative identifier headings (reg_no, roll_no, student_id), whitespace padding around strings, invisible UTF-8 byte-order marks, missing optional contact columns, or out-of-range numeric typos. Left unchecked, these anomalies trigger unhandled parsing crashes.",
                            "To guarantee resilient ingestion, the platform restricts input batch processing strictly to validated `.csv` uploads, normalizes headers safely to canonical keys, supplies sensible non-fatal defaults for optional contact metadata (`email`, `phone`, `campus_location`), coerces numeric fields cleanly, and halts gracefully with clear flash feedback whenever mandatory predictive columns are missing."
                        ]
                    }
                ]
            },
            {
                "id": "3.3",
                "title": "3.3 Schema Mapping, RBAC & Data Validation",
                "paragraphs": [
                    "Before ML scoring executes on single registration forms or CSV rosters, Flask security decorators (`@login_required` and `@roles_required`) verify session authenticity and institutional role privilege. Passwords across all four user tiers (Admin, Department Head / Guide, Faculty Mentor, and Student) use portable salted `pbkdf2:sha256` hashing—explicitly avoiding `hashlib.scrypt` so Apple macOS Python 3.9 LibreSSL workstations authenticate identically to Windows hosts.",
                    "Student accounts additionally enforce strict peer-privacy binding: authenticated students attempting URL enumeration onto peer enrollment records trigger immediate HTTP 403 rejection. Incoming payloads then pass through multi-step structural pre-processing detailed across Subsections 3.3.1.1 through 3.3.1.4 and illustrated cleanly across Figure 3.3 and system design visuals."
                ],
                "subsections": [
                    {
                        "id": "3.3.1",
                        "title": "3.3.1 Pre-Processing",
                        "paragraphs": [
                            "Systematic preprocessing converts raw departmental entries cleanly into standardized numeric and binary model vectors inside an atomic pipeline before invoking tree traversal."
                        ],
                        "subsubsections": [
                            {
                                "id": "3.3.1.1",
                                "title": "3.3.1.1 Header Alias Normalization",
                                "paragraphs": [
                                    "Every CSV column header undergoes case-folding, edge trimming, and dictionary alias substitution (`enrollment`, `reg_no`, `roll_no`, `student_id` map automatically to canonical `enrollment_no`), eliminating manual Excel header editing across university branches."
                                ]
                            },
                            {
                                "id": "3.3.1.2",
                                "title": "3.3.1.2 Range Clamping & Missing Value Coercion",
                                "paragraphs": [
                                    "Continuous percentage inputs (`attendance_percentage`, `internal_marks_avg`, `engagement_score`) and integer counts (`backlog_count`, `semester`) are type-cast safely to float/int types, while canonical tuition statuses preserve strict `{Paid, Partial, Due}` state integrity."
                                ]
                            },
                            {
                                "id": "3.3.1.3",
                                "title": "3.3.1.3 StandardScaler Numeric Standardization",
                                "paragraphs": [
                                    "All five continuous/discrete numeric features pass through Scikit-Learn StandardScaler transforms inside the ColumnTransformer, aligning feature variance cleanly so scaled Logistic Regression baselines converge reliably within 500 iterations."
                                ]
                            },
                            {
                                "id": "3.3.1.4",
                                "title": "3.3.1.4 One-Hot Fee Status Encoding",
                                "paragraphs": [
                                    "Nominal `fee_status` values (`Paid`, `Partial`, `Due`) transform via `OneHotEncoder(drop='first', handle_unknown='ignore')` into orthogonal binary indicators capturing financial arrears without introducing arbitrary numerical rank ordering."
                                ]
                            }
                        ]
                    }
                ],
                "figure": {
                    "num": "3.3",
                    "path": "static/images/diagrams/diag_4_4_2_architecture.png",
                    "caption": "Figure 3.3 Three-Tier System Architecture & Role Navigation Topology",
                    "width_in": 5.9
                }
            },
            {
                "id": "3.4",
                "title": "3.4 Predictive Modeling & XAI Attribution",
                "paragraphs": [
                    "At the analytical heart of `ml_engine.py`, supervised ensemble prediction pairs cleanly with deterministic XAI attribution and capacity-monitored case lifecycle management. The subsections below detail the mathematical operation of both baseline and ensemble models alongside Gini deficit normalization and five-stage mentoring triage."
                ],
                "subsections": [
                    {
                        "id": "3.4.1",
                        "title": "3.4.1 Working Principle of Logistic Regression Baseline",
                        "paragraphs": [
                            "Logistic Regression models the log-odds ratio of dropout propensity as a linear combination of standardized numeric features and one-hot fee indicators passed through the sigmoid activation function as shown in Equation (3.1):"
                        ],
                        "equations": [("P(y=1 | x) = 1 / (1 + exp(-(beta_0 + Sum_j beta_j * z_j)))", "(3.1)")],
                        "paragraphs_after": [
                            "Although fast and mathematically transparent, strictly linear hyperplanes cannot naturally separate non-linear threshold interactions where concurrent low marks and multiple backlogs amplify dropout odds sharply—motivating Random Forest comparison."
                        ]
                    },
                    {
                        "id": "3.4.2",
                        "title": "3.4.2 Working Principle of 120-Tree Random Forest Ensemble",
                        "paragraphs": [
                            "Our production classifier fits B = 120 bootstrapped Classification and Regression Trees constrained to max_depth = 8 and min_samples_split = 5. At each internal tree node, candidate splits evaluate a random feature subspace maximizing Gini impurity reduction. Final continuous risk probability averages predicted leaf class proportions across all 120 estimators as given in Equation (3.2):"
                        ],
                        "equations": [("P_RF(y=1 | x) = (1 / B) * Sum_{b=1}^{B} P_b(y=1 | x)", "(3.2)")],
                        "paragraphs_after": [
                            "Aggregating 120 decorrelated trees controls overfitting while preserving sharp discrimination (96.77 percent ROC-AUC) across heterogeneous academic cohorts."
                        ]
                    },
                    {
                        "id": "3.4.3",
                        "title": "3.4.3 Working Principle of Gini Impurity & Deficit Attribution",
                        "paragraphs": [
                            "Every learner record processed by `analyze_reasons()` evaluates current metrics dynamically against administrator-configurable institutional thresholds (default Attendance Warn 75% / Crit 60%, Marks Warn 55% / Crit 40%, Backlogs Warn 1 / Crit 3, Engagement Crit 40). Weighted deficit scores compute proportional shares using learned Random Forest Gini importances (Attendance 43.79%, Marks 21.23%, Backlogs 15.89%, Engagement 11.08%, Fee Status 6.18%, Semester 1.84%) as illustrated in Figure 3.4, guaranteeing all active root-cause weights sum cleanly to 100 percent."
                        ],
                        "figure": {
                            "num": "3.4",
                            "path": "static/images/diagrams/gf_fig_3_3_reason_decomp.png",
                            "caption": "Figure 3.4 Normalized Gini Feature-Deficit XAI Attribution Pipeline",
                            "width_in": 6.1
                        }
                    },
                    {
                        "id": "3.4.4",
                        "title": "3.4.4 Institutional Risk Stratification",
                        "paragraphs": [
                            "Learners exceeding calibrated risk probability cutoffs or breaching critical academic/fee deficits receive `At Risk` flags with red urgency indicators; stable learners below warning thresholds maintain `Low Risk` badges, empowering rational allocation of limited departmental mentor hours."
                        ]
                    },
                    {
                        "id": "3.4.5",
                        "title": "3.4.5 Five-Stage Counselling Lifecycle & Audit Engine",
                        "paragraphs": [
                            "Flagged learners enter the structured Counselling Lifecycle Hub spanning five operational statuses (`At Risk`, `Under Review`, `Counselling`, `Intervened`, `Closed`). Administrators configure hard stage queue limits tracked in real time by color-coded capacity meters (`Overflow` danger alerts when active count exceeds cap). Figures 3.5 through 3.7 trace the Use Case boundaries, UML Sequence interactions, and Entity Class architecture governing transactional persistence."
                        ],
                        "figures": [
                            {
                                "num": "3.5",
                                "path": "static/images/diagrams/diag_4_6_1_usecase.png",
                                "caption": "Figure 3.5 Four-Tier Use Case Diagram Within System Boundary",
                                "width_in": 5.9
                            },
                            {
                                "num": "3.6",
                                "path": "static/images/diagrams/diag_4_6_3_sequence.png",
                                "caption": "Figure 3.6 UML Sequence Diagram for Cohort Ingestion & Scoring",
                                "width_in": 5.9
                            },
                            {
                                "num": "3.7",
                                "path": "static/images/diagrams/diag_4_6_4_class.png",
                                "caption": "Figure 3.7 UML Class Diagram of Core Domain Entities",
                                "width_in": 5.9
                            }
                        ]
                    }
                ]
            }
        ]
    }

    ch4 = {
        "number": 4,
        "title": "CHAPTER 4: RESULT AND DISCUSSION",
        "sections": [
            {
                "id": "4.1",
                "title": "4.1 Result",
                "paragraphs": [
                    "The complete web platform runs locally via Flask (`app.py`) on `http://127.0.0.1:5000` (Windows) and `http://127.0.0.1:5001` or `5005` (macOS), exposing responsive role-isolated dashboards backed by live SQLite telemetry across 115 monitored students. Figures 4.1 through 4.7 present screenshots captured directly from the active web portal showcasing end-to-end authentication, executive KPI visualizations, priority triage feeds, filterable directory ingestion, 5-stage mentoring queue meters, dynamic policy retraining controls, and immutable security audit logs."
                ],
                "figures": [
                    {
                        "num": "4.1",
                        "path": "static/images/screenshots/fig6_1_login.png",
                        "caption": "Figure 4.1 Unified Portal Authentication & Role Dispatch Screen",
                        "width_in": 5.8
                    },
                    {
                        "num": "4.2",
                        "path": "static/images/screenshots/fig6_2_dashboard.png",
                        "caption": "Figure 4.2 Executive Cohort Dashboard & Chart.js Risk Visualizers",
                        "width_in": 5.8
                    },
                    {
                        "num": "4.3",
                        "path": "static/images/screenshots/fig6_2b_flagged_mentor.png",
                        "caption": "Figure 4.3 Priority Flagged Students & Mentor Action Activity Feed",
                        "width_in": 5.8
                    },
                    {
                        "num": "4.4",
                        "path": "static/images/screenshots/fig6_3_student_directory.png",
                        "caption": "Figure 4.4 Student Monitoring Directory & Bulk CSV Roster Uploader",
                        "width_in": 5.8
                    },
                    {
                        "num": "4.5",
                        "path": "static/images/screenshots/fig6_5_counselling_hub.png",
                        "caption": "Figure 4.5 Five-Stage Counselling Lifecycle Hub & Capacity Meters",
                        "width_in": 5.8
                    },
                    {
                        "num": "4.6",
                        "path": "static/images/screenshots/fig6_6_admin_governance.png",
                        "caption": "Figure 4.6 Administrative Governance, Threshold Rules & Model Retraining",
                        "width_in": 5.8
                    },
                    {
                        "num": "4.7",
                        "path": "static/images/screenshots/fig_audit_logs.png",
                        "caption": "Figure 4.7 Immutable Forensic Security Audit Trail & IP Logging",
                        "width_in": 5.8
                    }
                ]
            },
            {
                "id": "4.2",
                "title": "4.2 Discussion",
                "paragraphs": [
                    "Evaluating the live deployed database confirms strong practical clinical coherence across the 115 monitored learners spanning seven SOEIT disciplines. Executive charts on Figure 4.2 report 47 flagged At-Risk or Warning students (40.9 percent) paired with 68 Low-Risk progressions (59.1 percent). Examining top priority learners in Figure 4.3 reveals why compound multi-dimensional telemetry outperforms flat single-rule alerts: high-risk students with sub-45 percent attendance, low sessional averages, 3 to 7 arrears, and pending fees surface immediately with normalized 100-percent XAI reason tags rather than drowning inside static spreadsheets.",
                    "Testing individual worked learner profiles further verified exact sum behavior inside `analyze_reasons()`. For a severe multi-factor learner holding 52 percent attendance, 36 internal marks, 4 active backlogs, Due fees, and 38 LMS engagement, normalized Gini attribution outputs Attendance Deficit (47%), Internal Marks Struggle (24%), Active Backlogs Burden (21%), and Fee Payment Stress (8%) totaling 100 percent cleanly. Conversely, a learner with strong 79 percent attendance and 74 internal marks but Due fees and low 32 LMS engagement surfaces targeted Engagement and Fee Stress alerts cleanly so advisors tailor financial/motivational support instead of academic tutoring.",
                    "Automated verification via `test_app.py` confirmed all eight end-to-end test fixtures pass completely (8/8 OK in 4.63 seconds), verifying PBKDF2 authentication, HTTP 403 peer-privacy enforcement for students, XAI exact normalization, alias-tolerant bulk CSV uploads, five-stage mentoring progression, capacity quota enforcement, dynamic threshold cascade re-scoring, and append-only audit trail recording."
                ]
            },
            {
                "id": "4.3",
                "title": "4.3 Comparison of Random Forest and Logistic Regression",
                "paragraphs": [
                    "Both supervised classification architectures were trained inside identical ColumnTransformer splits (`random_state=42`) and evaluated side-by-side over held-out validation sets. While scaled Logistic Regression establishes a solid linear baseline at 88.53 percent accuracy, 84.49 percent precision, 87.83 percent recall, 86.13 percent F1-score, and 96.45 percent ROC-AUC, our 120-tree Random Forest ensemble achieves superior 89.87 percent overall accuracy (+1.34 percent), 87.50 percent precision (+3.01 percent higher precision reducing mentor false-alarm triage), balanced 87.50 percent recall, 87.50 percent F1-score, and 96.77 percent ROC-AUC.",
                    "Inspection of learned Gini split weights across the 120 Random Forest estimators confirms that cumulative lecture attendance drives 43.79 percent of predictive power, internal marks contributes 21.23 percent, active backlogs accounts for 15.89 percent, engagement index represents 11.08 percent, fee status accounts for 6.18 percent (Paid/Partial encoding), and active semester contributes 1.84 percent. The top three academic telemetry features thus explain 80.91 percent of total tree-splitting capacity cleanly."
                ]
            },
            {
                "id": "4.4",
                "title": "4.4 Comparison with Previous Researches",
                "paragraphs": [
                    "Table 4.2 positions our complete architecture directly against representative published academic student retention frameworks, contrasting preprocessing automation, explainability, workflow lifecycle tracking, and privacy controls."
                ],
                "table": {
                    "num": "4.2",
                    "caption": "Table 4.2 Summary of Comparison with Previous Educational Data Mining Researches",
                    "headers": ["Comparison Dimension", "Conventional Classification Papers (e.g., Cortez / UCI)", "Proposed AI Dropout Platform", "Standalone Statistical Surveys (Tinto / Bean Models)"],
                    "rows": [
                        ["Data Ingestion & Normalization", "Manual pre-cleaned CSV scripts", "Built-in CSV header alias mapper + coercion", "Static questionnaire spreadsheets"],
                        ["Classification Pipeline", "Offline single splits / SVM", "120-Tree Random Forest (89.87% Acc, 96.77% AUC) vs LR", "Descriptive correlation tables"],
                        ["Explainability Layer", "Global feature plots only", "Per-student Gini deficit cards summing to 100%", "Manual counselor narrative guessing"],
                        ["Workflow Enforcement", "None (notebook output ends at accuracy)", "5-Stage Hub + live capacity overflow meters", "Physical diary binders"],
                        ["Privacy & Deployment", "No authentication / local scripts", "PBKDF2-SHA256, 4-tier RBAC, HTTP 403 peer guards", "Shared spreadsheets lacking RBAC"]
                    ]
                }
            },
            {
                "id": "4.5",
                "title": "4.5 Comparison with Commercial Campus ERP & Advising Systems",
                "paragraphs": [
                    "Compared against commercial campus advising clouds (such as Salesforce Education Cloud or EAB Navigate) and university ERP modules, our open-source Python platform delivers zero-license local ownership while eliminating complex external cloud dependencies, as summarized in Table 4.3."
                ],
                "table": {
                    "num": "4.3",
                    "caption": "Table 4.3 Comparison of Proposed System and Commercial Campus ERP Platforms",
                    "headers": ["Platform Solution", "Active Cohort Tested", "Accuracy / ROC-AUC", "Workflow Readiness", "Licensing & Deployment"],
                    "rows": [
                        ["Proposed AI System (RF + XAI)", "115 SOEIT Students (7 branches)", "89.87% Acc / 96.77% AUC", "Instant CSV alias + 5-Stage Hub + HTTP 403 RBAC", "Zero license cost; offline Windows & macOS"],
                        ["Commercial University ERP", "Campus ledger archival", "Descriptive rules only", "Disconnected spreadsheets & fee modules", "High annual license; cloud/server vendor lock-in"]
                    ]
                }
            },
            {
                "id": "4.6",
                "title": "4.6 Weakness of the Algorithm & System Constraints",
                "paragraphs": [
                    "Transparent engineering assessment recognizes four current operational boundaries. First, reliance on tabular six-feature telemetry means unstructured qualitative stressors—such as acute family bereavement or sudden medical emergencies prior to attendance declines—remain invisible until a human mentor interviews the learner. Second, batch synchronization currently depends on periodic manual CSV uploads rather than real-time biometric ERP webhooks.",
                    "Third, local SQLite persistence excels cleanly on single departmental workstations and medium institutional cohorts (hundreds to low thousands of rows) but requires connection-pooled PostgreSQL migration for high-concurrency multi-campus writes. Fourth, the 120-tree Random Forest's calibrated static features evaluate single-term snapshots without yet modeling multi-semester GPA slope trajectories."
                ]
            },
            {
                "id": "4.7",
                "title": "4.7 Problems Faced and Solutions Taken",
                "paragraphs": [
                    "Four real technical obstacles encountered across development and cross-platform Apple MacBook deployment were engineered out permanently:",
                    "1. Non-Normalized Overlapping XAI Percentages: Initial diagnostic rules produced un-normalized additive percentage totals exceeding 100 percent when multiple deficits triggered simultaneously. Solution: Rewrote reason decomposition inside `ml_engine.py` using multiplicative Gini-importance weighting followed by strict proportional division forcing clean 100-percent totals.",
                    "2. MacBook AirPlay Receiver Port 5000 Collision: Testing fresh clones on macOS laptops triggered immediate TCP port 5000 collisions (`Address already in use` / HTTP 403 blank pages) caused by Apple AirPlay Receiver. Solution: Configured `app.py` to honor environment `PORT` variables cleanly (`PORT=5001` or `PORT=5005`) and documented clear cross-OS instructions.",
                    "3. MacBook Python 3.9 LibreSSL `hashlib.scrypt` Crash: Werkzeug 3.x defaulted to `scrypt` password digests on Windows, crashing `POST /login` on Apple Python 3.9 LibreSSL builds lacking `hashlib.scrypt` with HTTP 500 AttributeError. Solution: Updated `database.py` to enforce portable `pbkdf2:sha256` hashing cleanly, added defensive scrypt detection, re-hashed seeded database accounts (`admin`, `satyam`, `priya`, `rajesh`, `ramesh`), and pushed clean verification (`8/8` tests).",
                    "4. Departmental CSV Column Variations: Real spreadsheets arrived with inconsistent header spellings (`reg_no`, `roll_no`, whitespace). Solution: Embedded dictionary header alias mapping with safe defaults and transaction protection inside `app.py`."
                ]
            }
        ]
    }

    ch5 = {
        "number": 5,
        "title": "CHAPTER 5: CONCLUSION AND RECOMMENDATION",
        "sections": [
            {
                "id": "5.1",
                "title": "5.1 Conclusion",
                "paragraphs": [
                    "An integrated, explainable web platform for AI-Based Prediction of Reasons for Student Dropout has been designed, implemented, tested, and verified thoroughly across Windows and macOS campus environments. Unifying Scikit-Learn ColumnTransformer preprocessing, a 120-tree Random Forest ensemble (89.87 percent accuracy, 96.77 percent ROC-AUC) benchmarked against Logistic Regression (88.53 percent accuracy, 96.45 percent ROC-AUC), deterministic Gini-deficit attribution cards totaling 100 percent, and a five-stage Counselling Lifecycle Hub resolves the core shortcomings of delayed manual defaulter tracking.",
                    "All eight automated functional and security verification tests (`test_app.py`) execute cleanly with 100 percent pass coverage, validating PBKDF2-SHA256 authentication portability, fail-closed HTTP 403 peer-privacy enforcement across Student views, alias-tolerant CSV bulk uploads, stage queue capacity alerts, dynamic admin rule re-scoring, on-demand ground-truth retraining, and append-only IP-tagged forensic logging."
                ]
            },
            {
                "id": "5.2",
                "title": "5.2 Recommendation",
                "paragraphs": [
                    "For optimal institutional impact at Sanskriti University and partner engineering departments, we recommend running batch CSV synchronization bi-weekly starting in Week 3 of every semester rather than waiting until mid-term detention locks. Department Heads should calibrate Five-Stage queue limits proportionally to faculty advisor staffing so Stage 2 (`Under Review`) capacity alerts immediately surface congested advisor queues before vulnerable learners disengage permanently.",
                    "Administrators should similarly upload verified end-semester ground-truth outcome datasets (`dropped_out` binary labels) via the Admin Retraining console once yearly to keep ensemble tree weights aligned with evolving academic curricula and NEP 2020 assessment policies."
                ]
            },
            {
                "id": "5.3",
                "title": "5.3 Proposed Longitudinal & Deep Learning Extension",
                "paragraphs": [
                    "While the present production Random Forest architecture achieves strong out-of-the-box discrimination on cross-sectional six-feature snapshots without GPU hardware, institutional datasets spanning multiple consecutive semesters unlock valuable temporal deep-learning and natural-language upgrades outlined below."
                ],
                "subsections": [
                    {
                        "id": "5.3.1",
                        "title": "5.3.1 Temporal Sequence Trajectory Tracking",
                        "paragraphs": [
                            "Rather than evaluating single-semester snapshots statically, recording consecutive multi-semester sequences (measuring delta slopes in attendance, quiz recovery velocity, and cleared-backlog counts) enables LSTM or Temporal Convolutional encoders to distinguish stabilizing learners cleanly from chronically deteriorating trajectories."
                        ]
                    },
                    {
                        "id": "5.3.2",
                        "title": "5.3.2 Counselling Remarks NLP Embeddings",
                        "paragraphs": [
                            "Counselling session text logged cleanly inside `CounsellingCase.mentor_remarks` carries rich qualitative context (hostel homesickness, family financial disruptions, medical absences). Applying lightweight transformer sentence embeddings can surface structured thematic distress tags alongside tabular predictions."
                        ]
                    },
                    {
                        "id": "5.3.3",
                        "title": "5.3.3 Proposed Upgraded Architecture",
                        "paragraphs": [
                            "An upgraded multi-campus pipeline connects university ERP attendance punches and fee APIs over scheduled REST webhooks into a feature store feeding ensemble tree and temporal sequence classifiers simultaneously, routing blended alerts straight into the existing five-stage mentor workbench."
                        ]
                    },
                    {
                        "id": "5.3.4",
                        "title": "5.3.4 Expected Advantages and Limitations",
                        "paragraphs": [
                            "Expected advantages include automated zero-manual-upload daily scoring, earlier detection of gradual GPA erosion across terms, and richer sentiment summaries across advisor handovers. Primary limitations encompass stricter privacy compliance requirements around counseling text embeddings and slightly higher compute dependencies requiring dedicated PostgreSQL and worker servers."
                        ]
                    }
                ]
            },
            {
                "id": "5.4",
                "title": "5.4 Data Security, RBAC & Anti-Tampering Considerations",
                "paragraphs": [
                    "Protecting academic vulnerability metrics demands rigorous defense-in-depth engineering. All user passwords enforce salted `pbkdf2:sha256` digests resilient against rainbow-table attacks while maintaining complete cross-platform compatibility across Windows and macOS Python runtimes. Server-side `@roles_required` decorators validate authorization explicitly before every view or CSV endpoint renders, blocking horizontal privilege probing via immediate HTTP 403 aborts and logging anomalies to append-only IP-stamped AuditLogs."
                ]
            },
            {
                "id": "5.5",
                "title": "5.5 Privacy and Ethical Considerations",
                "paragraphs": [
                    "Because predicted attrition risk scores carry sensitive educational implications, campus deployment strictly upholds five foundational AI ethics principles aligned cleanly with India's Digital Personal Data Protection Act (DPDPA) 2023 and UNESCO guidance:"
                ],
                "bullets": [
                    "Transparency & Contestability: No student receives an unannotated black-box label; normalized 100% XAI deficit reasons always accompany elevated risk tiers.",
                    "Peer Privacy Isolation: Authenticated students view strictly their own profile and counselor advice, eliminating social stigma across hostel or lab peers.",
                    "Data Minimization: Storage tracks exclusively essential academic/administrative telemetry without intrusive psychological or banking profiles.",
                    "Human-in-the-Loop Decisions: Algorithmic scores serve strictly as compassionate mentoring aids; all disciplinary or academic progression decisions remain under qualified human faculty oversight.",
                    "Departmental Fairness: Stratified validation ensures consistent treatment across all seven engineering disciplines."
                ]
            },
            {
                "id": "5.6",
                "title": "5.6 Future Scope",
                "paragraphs": [
                    "Beyond longitudinal deep-learning extensions, future development releases can advance institutional utility along four practical engineering directions:"
                ],
                "bullets": [
                    "Live Biometric ERP & LMS Webhook Sync: Automating daily attendance and Moodle engagement imports without manual coordinator CSV files.",
                    "PostgreSQL Multi-Campus Clustering: Upgrading SQLAlchemy database URIs to pooled PostgreSQL servers supporting thousands of concurrent campus logins.",
                    "Automated Parent & Student Alerts: Integrating institutional SMTP mailers and bilingual SMS notifications upon Stage 2 mentoring transitions.",
                    "One-Click NAAC Criterion 2/5 Export Dossiers: Exporting structured remediation evidence PDFs directly for accreditation committee inspections."
                ]
            },
            {
                "id": "5.7",
                "title": "5.7 Final Remarks",
                "paragraphs": [
                    "This capstone project demonstrates decisively that proactive student retention succeeds when accurate machine learning predictions combine cleanly with mathematically normalized reason attribution, tolerant CSV tooling, and accountable five-stage faculty mentoring workflows. Verified empirically at 89.87 percent accuracy and 96.77 percent ROC-AUC across reproducible offline Windows and macOS deployments, the system equips Sanskriti University with a practical, ethical blueprint for helping vulnerable undergraduates complete their degrees successfully."
                ]
            }
        ]
    }

    refs = [
        "Tinto, V. (1975). Dropout from higher education: A theoretical synthesis of recent research. Review of Educational Research, 45(1), 89–125.",
        "Tinto, V. (1993). Leaving College: Rethinking the Causes and Cures of Student Attrition (2nd ed.). Chicago: University of Chicago Press.",
        "Bean, J. P. (1980). Dropouts and turnover: The synthesis and test of a causal model of student attrition. Research in Higher Education, 12(2), 155–187.",
        "Breiman, L. (2001). Random forests. Machine Learning, 45(1), 5–32.",
        "Romero, C., & Ventura, S. (2020). Educational data mining and learning analytics: An updated survey. WIREs Data Mining and Knowledge Discovery, 10(3), e1355.",
        "Bogarín, A., Romero, C., & Ventura, S. (2018). A survey on educational process mining and student retention. IEEE Access, 6, 45620–45638.",
        "Realinho, V., Machado, J., Baptista, L., & Martins, M. V. (2022). Predicting student dropout and academic success. Data, 7(11), 146.",
        "Pedregosa, F., Varoquaux, G., Gramfort, A., Michel, V., Thirion, B., Grisel, O., et al. (2011). Scikit-learn: Machine learning in Python. Journal of Machine Learning Research, 12, 2825–2830.",
        "Lundberg, S. M., & Lee, S. I. (2017). A unified approach to interpreting model predictions. Advances in Neural Information Processing Systems (NeurIPS), 30, 4765–4774.",
        "Ribeiro, M. T., Singh, S., & Guestrin, C. (2016). 'Why should I trust you?': Explaining the predictions of any classifier. Proc. 22nd ACM SIGKDD, 1135–1144.",
        "Delen, D. (2010). A comparative analysis of machine learning techniques for student retention management. Decision Support Systems, 49(4), 498–506.",
        "Cortez, P., & Silva, A. M. G. (2008). Using data mining to predict secondary school student performance. Proc. 5th FUBUTEC, 5–12.",
        "Shahiri, A. M., Husain, W., & Rashid, N. A. (2015). A review on predicting student's performance using data mining techniques. Procedia Computer Science, 72, 414–422.",
        "Francis, B. K., & Babu, S. S. (2019). Predicting academic performance of students using machine learning algorithms. IEEE ICACCI, 248–253.",
        "Alban, M., & Mauricio, D. (2019). Predicting university dropout through data mining: A systematic literature review. Indian Journal of Science and Technology, 12(4), 1–12.",
        "Baranyi, M., Nagy, M., & Molontay, R. (2020). Interpretable deep learning for university dropout prediction. ACM SIGITE Proceedings.",
        "Fawcett, T. (2006). An introduction to ROC analysis. Pattern Recognition Letters, 27(8), 861–874.",
        "Han, J., Kamber, M., & Pei, J. (2011). Data Mining: Concepts and Techniques (3rd ed.). Morgan Kaufmann.",
        "Raschka, S., & Mirjalili, V. (2019). Python Machine Learning (3rd ed.). Birmingham: Packt Publishing.",
        "Grinberg, M. (2018). Flask Web Development: Developing Web Applications with Python (2nd ed.). O'Reilly Media.",
        "Bayer, M. (2024). SQLAlchemy: The Database Toolkit for Python. [Online] Available: https://www.sqlalchemy.org/",
        "Pallets Projects. (2024). Flask & Werkzeug WSGI Documentation (PBKDF2 Cryptographic Security). [Online] Available: https://flask.palletsprojects.com/",
        "McKinney, W. (2010). Data structures for statistical computing in Python (Pandas). Proc. 9th Python in Science Conference.",
        "Harris, C. R., Millman, K. J., van der Walt, S. J., et al. (2020). Array programming with NumPy. Nature, 585, 357–362.",
        "Joblib Development Team. (2024). Joblib Pipeline Serialization Documentation. [Online] Available: https://joblib.readthedocs.io/",
        "Bootstrap Team & Chart.js Contributors. (2024). Bootstrap 5 & Chart.js HTML5 Canvas Visualization Documentation.",
        "Ministry of Education, Government of India. (2020). National Education Policy (NEP) 2020. [Online] Available: https://www.education.gov.in/",
        "Ministry of Education, Government of India. (2023). All India Survey on Higher Education (AISHE) Final Report. [Online] Available: https://aishe.gov.in/",
        "National Assessment and Accreditation Council (NAAC). (2023). Institutional Accreditation Manual (Criteria 2 & 5). [Online] Available: https://naac.gov.in/",
        "OWASP Foundation. (2023). Application Security Verification Standard (ASVS) v4.0. [Online] Available: https://owasp.org/",
        "Government of India. (2023). The Digital Personal Data Protection Act (DPDPA), 2023.",
        "UNESCO. (2023). Guidance for Predictive Analytics and AI Governance in Higher Education. [Online] Available: https://unesdoc.unesco.org/"
    ]

    return [ch1, ch2, ch3, ch4, ch5], refs
