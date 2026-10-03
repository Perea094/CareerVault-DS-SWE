import os
import sys
import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "002-cv", "scripts")))
from taxonomy import extract_technical_terms, normalize_alias, detect_unrecognized_entities

def test_real_world_jd_recall_fixture():
    # Realistic JD lines covering bare-term usage for every gated term
    jd_snippets = [
        ("Looking for a backend engineer experienced in Node.js and Express.", "express"),
        ("Deploy microservices to AWS, GCP, or Azure.", "azure"),
        ("Experience packaging applications with Helm and Docker.", "helm"),
        ("Process real-time event streams using Spark and Kafka.", "spark"),
        ("Scale distributed training jobs with Ray and PyTorch.", "ray"),
        ("Develop iOS applications using Swift and SwiftUI.", "swift"),
        ("Build web user interfaces using modern React and Vue.", "react"),
        ("Experience building RESTful microservices and GraphQL endpoints.", "rest"),
        ("Proficiency in core systems languages: Python, R, SQL, C, and Go.", "r"),
        ("Systems programming in C and C++.", "c"),
        ("Backend development in Go and Docker.", "go"),
    ]
    for text, expected in jd_snippets:
        terms = extract_technical_terms(text)
        assert expected in terms, f"Expected '{expected}' in '{text}', got {terms}"

def test_negative_context_gating():
    # Negative assertions ensuring common English words never match as tech skills
    negative_snippets = [
        ("We express interest in your profile.", "express"),
        ("We express interest in candidate; required: backend, API.", "express"),
        ("Data encrypted at rest.", "rest"),
        ("A ray of hope for the company.", "ray"),
        ("Spring semester begins in January 2026.", "spring"),
        ("Swift action was taken by leadership.", "swift"),
        ("Ideas that spark innovation.", "spark"),
        ("In a nutshell, we are a fast growing team.", "shell"),
        ("At the helm of the organization.", "helm"),
        ("Under azure skies on the coast.", "azure"),
        ("Strong R&D background.", "r"),
        ("A real go-getter attitude.", "go"),
        ("React to customer inquiries.", "react"),
        ("Take Vitamin C daily.", "c"),
        ("We use TF-IDF for text ranking.", "tensorflow"),
    ]
    for text, forbidden in negative_snippets:
        terms = extract_technical_terms(text)
        assert forbidden not in terms, f"Forbidden '{forbidden}' should NOT be in '{text}', got {terms}"

def test_rest_coexistence_with_at_rest():
    # Clause-scoped REST check: 'at rest' must not kill legitimate 'REST APIs' in same text
    text = "All database records are encrypted at rest, and exposed to clients via REST APIs."
    terms = extract_technical_terms(text)
    assert "rest" in terms

def test_bare_react_and_vue_detection():
    assert "react" in extract_technical_terms("Strong experience with React and Redux.")
    assert "react" in extract_technical_terms("Front-end development with React.js and TypeScript.")
    assert "vue" in extract_technical_terms("Built interactive UI using Vue and Vuex.")
    assert "vue" in extract_technical_terms("Frontend stack: Vue.js and Tailwind.")

def test_bare_node_vs_nodejs():
    assert "node.js" not in extract_technical_terms("Compute node and cluster node architecture.")
    assert "node.js" in extract_technical_terms("Built microservices with Node.js and Express.")
    assert "node.js" in extract_technical_terms("Fullstack developer using NodeJS and React.")

def test_special_character_lookaheads_and_latex_unescaping():
    # Punctuation lookaheads including LaTeX escaped entities (C\#, \&)
    text = r"Tech stack: C++, C\#, .NET, Node.js, React.js."
    terms = extract_technical_terms(text)
    assert "c++" in terms
    assert "c#" in terms
    assert ".net" in terms
    assert "node.js" in terms
    assert "react" in terms

def test_delimited_lists_for_short_languages():
    text = "Skills: Python, R, SQL, C, Go | Secondary: Swift, Kotlin | Systems: C/C++"
    terms = extract_technical_terms(text)
    assert "python" in terms
    assert "r" in terms
    assert "sql" in terms
    assert "c" in terms
    assert "go" in terms
    assert "swift" in terms
    assert "c++" in terms

def test_alias_normalization():
    assert normalize_alias("golang") == "go"
    assert normalize_alias("postgres") == "postgresql"
    assert normalize_alias("k8s") == "kubernetes"
    assert normalize_alias("scikit_learn") == "scikit-learn"
    assert normalize_alias("sklearn") == "scikit-learn"
    assert normalize_alias("tf") == "tf"

def test_broad_data_science_and_swe_coverage():
    # Ray appears in middle of list with Kafka and TensorRT
    text = (
        "Built pipelines with PySpark, Kafka, Ray, TensorRT, PyTorch, and CUDA. "
        "Deployed on Docker, Kubernetes, Helm, and Microsoft Azure. "
        "Stored in Redis, PostgreSQL, and Snowflake. Workflows in Airflow and DBT."
    )
    terms = extract_technical_terms(text)
    assert "pyspark" in terms
    assert "kafka" in terms
    assert "ray" in terms
    assert "tensorrt" in terms
    assert "pytorch" in terms
    assert "cuda" in terms
    assert "docker" in terms
    assert "kubernetes" in terms
    assert "helm" in terms
    assert "azure" in terms
    assert "redis" in terms
    assert "postgresql" in terms
    assert "snowflake" in terms
    assert "airflow" in terms
    assert "dbt" in terms

def test_detect_unrecognized_entities_with_proper_noun_allowlist():
    # Capitalized tools detected, while proper nouns, cities, and concepts are excluded
    text = (
        "In San Francisco, implemented Computer Vision caching using Redis "
        "and NovelCustomFramework with HighPerfLib to improve latency."
    )
    unrecognized = detect_unrecognized_entities(text)
    assert "NovelCustomFramework" in unrecognized
    assert "HighPerfLib" in unrecognized
    assert "Redis" not in unrecognized
    assert "San" not in unrecognized
    assert "Francisco" not in unrecognized
    assert "Computer" not in unrecognized
    assert "Vision" not in unrecognized
