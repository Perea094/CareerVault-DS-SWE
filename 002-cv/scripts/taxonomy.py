#!/usr/bin/env python3
"""
Shared Technical Taxonomy & Entity Extractor.
Adapted from Resume-Matcher concepts (Saurabh Rai, Apache 2.0).

Prominent Notice under Apache License 2.0 §4(b):
Modified 2026-10-03 by CareerVault: Implements domain-curated technical taxonomy
(106 terms across DS, ML, SWE, DevOps), clause-scoped context lookaheads for polysemic words,
LaTeX character unescaping, and proper-noun allowlisted entity detection.
"""

import re
import sys
from pathlib import Path
from typing import Set, Dict

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

# Canonical taxonomy mapping: alias -> canonical_name
TECH_ALIASES: Dict[str, str] = {
    "golang": "go",
    "postgres": "postgresql",
    "k8s": "kubernetes",
    "sklearn": "scikit-learn",
    "scikit_learn": "scikit-learn",
    "nodejs": "node.js",
    "reactjs": "react",
    "react.js": "react",
    "vuejs": "vue",
    "vue.js": "vue",
    "angularjs": "angular",
    "tensorflow2": "tensorflow",
    "fast-api": "fastapi",
    "pyspark": "pyspark",
}

# Curated set of exactly 106 canonical technical terms:
# Languages: 20 | Frameworks & Web: 14 | ML & AI: 30 | Data Systems: 21 | Cloud & DevOps: 21
CANONICAL_TERMS: Set[str] = {
    # Programming Languages (20)
    "python", "go", "java", "c++", "c#", "rust", "c", "r", "sql", "scala", "kotlin",
    "typescript", "javascript", "bash", "shell", "ruby", "php", "swift", "dart", "matlab",
    # Frameworks & Libraries (14)
    "react", "vue", "angular", "node.js", "express", "fastapi", "flask", "django",
    "spring", "spring boot", ".net", "asp.net", "next.js", "svelte",
    # Machine Learning & AI (30)
    "pytorch", "tensorflow", "keras", "scikit-learn", "pandas", "numpy", "scipy",
    "opencv", "yolo", "cuda", "cudnn", "tensorrt", "onnx", "onnx runtime", "hugging face",
    "transformers", "langchain", "llamaindex", "faiss", "chromadb", "qdrant", "weaviate",
    "ray", "deepspeed", "peft", "lora", "vllm", "xgboost", "lightgbm", "catboost",
    # Data Systems & Engineering (21)
    "postgresql", "mysql", "redis", "mongodb", "elasticsearch", "cassandra", "dynamodb",
    "sqlite", "kafka", "rabbitmq", "spark", "pyspark", "flink", "hadoop", "airflow",
    "dbt", "snowflake", "bigquery", "redshift", "clickhouse", "duckdb",
    # Cloud, Containers & DevOps (21)
    "docker", "kubernetes", "helm", "terraform", "ansible", "aws", "gcp", "azure",
    "linux", "git", "github actions", "gitlab ci", "jenkins", "prometheus", "grafana",
    "nginx", "envoy", "graphql", "rest", "grpc", "protobuf"
}

# Polysemic terms requiring strict clause-scoped context gating
GATED_TERMS: Set[str] = {
    "c", "r", "go", "react", "vue", "express", "rest", "ray", "spring", "swift",
    "spark", "shell", "helm", "azure", "c++", "c#", ".net", "node.js", "next.js"
}

ENGLISH_STOPWORDS: Set[str] = {
    "and", "the", "a", "an", "this", "our", "new", "for", "with", "using", "via",
    "in", "to", "of", "by", "on", "at", "we", "is", "are", "from", "implemented"
}

PROPER_NOUN_ALLOWLIST: Set[str] = {
    "computer", "vision", "transfer", "learning", "deep", "machine", "data", "science",
    "engineering", "systems", "software", "artificial", "intelligence", "university",
    "college", "school", "san", "francisco", "boston", "new", "york", "austin", "london",
    "berlin", "june", "july", "august", "september", "october", "november", "december",
    "january", "february", "march", "april", "may"
}


def normalize_alias(term: str) -> str:
    """Normalizes tech alias to canonical identifier."""
    t = term.strip().lower()
    return TECH_ALIASES.get(t, t)


def unescape_latex_entities(text: str) -> str:
    """Unescapes common LaTeX special character sequences (e.g., C\\# -> C#, \\& -> &)."""
    return re.sub(r'\\([#&%_\$])', r'\1', text)


def extract_technical_terms(text: str) -> Set[str]:
    """
    Extracts canonical technical terms from text using clause-scoped patterns
    and curated vocabulary lookup, preventing false positives on common English words.
    """
    if not text:
        return set()

    clean_text = unescape_latex_entities(text)
    found_terms: Set[str] = set()

    # 1. Punctuation-sensitive matches
    if re.search(r"(?<![\w#+])C\+\+(?![\w#+])", clean_text, re.IGNORECASE):
        found_terms.add("c++")
    if re.search(r"(?<![\w#+])C#(?![\w#+])", clean_text, re.IGNORECASE):
        found_terms.add("c#")
    if re.search(r"(?<!\w)\.NET(?!\w)", clean_text, re.IGNORECASE):
        found_terms.add(".net")
    if re.search(r"(?<!\w)(?:Node\.js|NodeJS)(?!\w)", clean_text, re.IGNORECASE):
        found_terms.add("node.js")
    if re.search(r"(?<!\w)(?:Next\.js|NextJS)(?!\w)", clean_text, re.IGNORECASE):
        found_terms.add("next.js")

    # 2. Context-gated polysemic English words (clause-scoped)
    # React: matches React, ReactJS, React.js, React Native, rejects 'react to / with'
    if re.search(r"\b(?:React\.js|ReactJS|React\s+Native)\b", clean_text, re.IGNORECASE) or re.search(r"\bReact\b(?!\s+(?:to|with|against)\b)", clean_text):
        found_terms.add("react")

    # Vue: matches Vue, VueJS, Vue.js
    if re.search(r"\b(?:Vue\.js|VueJS)\b", clean_text, re.IGNORECASE) or re.search(r"\bVue\b", clean_text):
        found_terms.add("vue")

    # Express: matches Express.js or Express not immediately followed by non-technical nouns
    for m in re.finditer(r"\bExpress(?:\.js|JS)?\b", clean_text, re.IGNORECASE):
        if re.search(r"\bExpress(?:\.js|JS)\b", m.group(0), re.IGNORECASE):
            found_terms.add("express")
            break
        suffix = clean_text[m.end():min(len(clean_text), m.end() + 20)].lower()
        if not re.search(r"^\s*(?:interest|concern|gratitude|delivery|mail|lane|train|bus)\b", suffix):
            found_terms.add("express")
            break

    # REST: matches REST/RESTful, clause-checked so 'at rest' does not veto other REST occurrences
    for m in re.finditer(r"\bREST(?:ful)?\b", clean_text):
        start = m.start()
        prefix = clean_text[max(0, start - 3):start].lower()
        suffix = clean_text[m.end():min(len(clean_text), m.end() + 3)].lower()
        if prefix != "at " and suffix != " of":
            found_terms.add("rest")
            break

    # Ray: capitalized Ray not preceded by X- and not followed by 'of', when in list or cluster context
    for m in re.finditer(r"(?<![xX]-)\bRay\b(?!\s+of\b)", clean_text):
        start, end = m.start(), m.end()
        prefix = clean_text[max(0, start - 15):start]
        suffix = clean_text[end:min(len(clean_text), end + 15)]
        if re.search(r"[,|/:]\s*$", prefix) or re.search(r"^\s*[,|/]", suffix):
            found_terms.add("ray")
            break
        if re.search(r"\b(?:and|or|with|using|in)\s*$", prefix, re.IGNORECASE):
            found_terms.add("ray")
            break
        if re.search(r"^\s+(?:framework|cluster|core)\b", suffix, re.IGNORECASE):
            found_terms.add("ray")
            break

    # Spring: Spring Boot/MVC/framework or Spring not followed by academic term/year
    if re.search(r"\bSpring\s+(?:Boot|MVC|framework|Data)\b", clean_text, re.IGNORECASE) or re.search(r"\bSpring\b(?!\s+(?:semester|term|break|summer|20\d\d)\b)", clean_text):
        found_terms.add("spring")

    # Swift: Swift not followed by non-technical nouns
    if re.search(r"\bSwift(?:UI)?\b(?!\s+(?:action|response|manner|resolution|pace|recovery|progress|delivery)\b)", clean_text):
        found_terms.add("swift")

    # Spark: Spark not followed by innovation/interest/debate
    if re.search(r"\b(?:Apache\s+)?Spark\b(?!\s+(?:interest|innovation|debate|creativity|discussions?|ideas?)\b)", clean_text, re.IGNORECASE):
        found_terms.add("spark")

    # Shell: shell script/scripting or bash/unix/linux shell
    if re.search(r"\b(?:shell\s+script(?:ing|s)?|(?:bash|unix|linux)\s+shell)\b", clean_text, re.IGNORECASE):
        found_terms.add("shell")

    # Helm: Helm not preceded by at/take/under the
    for m in re.finditer(r"\bHelm\b", clean_text):
        start = m.start()
        prefix = clean_text[max(0, start - 15):start].lower()
        if not re.search(r"\b(?:at|take|under)\s+(?:the\s+)?$", prefix):
            found_terms.add("helm")
            break

    # Azure: Azure not followed by non-technical words
    if re.search(r"\b(?:Microsoft\s+)?Azure\b(?!\s+(?:skies|sky|blue|waters?|coast)\b)", clean_text, re.IGNORECASE):
        found_terms.add("azure")

    # Short language identifiers: Go, R, C
    # Go: Golang, slash-adjacent, or Go in lists/conjunctions (rejects Go-getter, Go to)
    if re.search(r"\bGolang\b", clean_text, re.IGNORECASE) or re.search(r"(?:/Go\b|\bGo/)", clean_text):
        found_terms.add("go")
    else:
        for m in re.finditer(r"\bGo\b", clean_text):
            start, end = m.start(), m.end()
            suffix = clean_text[end:min(len(clean_text), end + 15)].lower()
            if re.search(r"^\s*-\s*\w+", suffix) or re.search(r"^\s+to\b", suffix):
                continue
            prefix = clean_text[max(0, start - 15):start]
            if re.search(r"[,|/:]\s*$", prefix) or re.search(r"^\s*[,|/]", suffix):
                found_terms.add("go")
                break
            if re.search(r"\b(?:and|or|with|using|in)\s*$", prefix, re.IGNORECASE) or re.search(r"^\s+(?:and|or)\s+\w+", suffix, re.IGNORECASE):
                found_terms.add("go")
                break
            if re.search(r"\b(?:languages?|skills?|tools?)\s*:\s*.*$", prefix, re.IGNORECASE):
                found_terms.add("go")
                break

    # R: R programming/script/studio or delimited R (rejects R&D, R & D)
    if re.search(r"\bR\s+(?:programming|language|script|studio)\b", clean_text, re.IGNORECASE) or re.search(r"(?:/R\b|\bR/)", clean_text):
        found_terms.add("r")
    else:
        for m in re.finditer(r"\bR\b", clean_text):
            start, end = m.start(), m.end()
            suffix = clean_text[end:min(len(clean_text), end + 15)]
            if re.search(r"^\s*&\s*[Dd]\b", suffix):
                continue
            prefix = clean_text[max(0, start - 15):start]
            if re.search(r"[,|/:]\s*$", prefix) or re.search(r"^\s*[,|/]", suffix):
                found_terms.add("r")
                break
            if re.search(r"\b(?:and|or|with|using|in)\s*$", prefix, re.IGNORECASE) or re.search(r"^\s+(?:and|or)\s+\w+", suffix, re.IGNORECASE):
                found_terms.add("r")
                break
            if re.search(r"\b(?:languages?|skills?|tools?)\s*:\s*.*$", prefix, re.IGNORECASE):
                found_terms.add("r")
                break

    # C: C programming/language, C/C++, or delimited C (rejects Vitamin C)
    if re.search(r"\bC\s+(?:programming|language)\b", clean_text, re.IGNORECASE) or re.search(r"\bC/C\+\+|\bC\+\+/C\b", clean_text):
        found_terms.add("c")
    else:
        for m in re.finditer(r"\bC\b", clean_text):
            start, end = m.start(), m.end()
            prefix = clean_text[max(0, start - 15):start]
            suffix = clean_text[end:min(len(clean_text), end + 15)].lower()
            if re.search(r"^\s+(?:team|grade|schedule|vitamin)\b", suffix):
                continue
            if re.search(r"[,|/:]\s*$", prefix) or re.search(r"^\s*[,|/]", suffix):
                found_terms.add("c")
                break
            if re.search(r"\b(?:and|or|with|using|in)\s*$", prefix, re.IGNORECASE) or re.search(r"^\s+(?:and|or)\s+\w+", suffix, re.IGNORECASE):
                found_terms.add("c")
                break
            if re.search(r"\b(?:languages?|skills?|tools?)\s*:\s*.*$", prefix, re.IGNORECASE):
                found_terms.add("c")
                break

    # 3. Standard terms lookup (ungated)
    text_lower = clean_text.lower()
    for term in CANONICAL_TERMS:
        if term in GATED_TERMS:
            continue
        if re.search(rf"\b{re.escape(term)}\b", text_lower):
            found_terms.add(term)

    # 4. Aliases
    for alias, canon in TECH_ALIASES.items():
        if alias in ("go", "r", "c"):
            continue
        if re.search(rf"\b{re.escape(alias)}\b", text_lower):
            found_terms.add(canon)

    return found_terms


def detect_unrecognized_entities(text: str) -> Set[str]:
    """
    Scans for capitalized tool/framework tokens inside technical preposition clauses
    ('using X and Y', 'with X', 'via X') that are not present in canonical taxonomy,
    filtering common English stopwords and proper nouns.
    """
    if not text:
        return set()

    clean_text = unescape_latex_entities(text)
    unrecognized: Set[str] = set()
    known_canonicals = {t.lower() for t in CANONICAL_TERMS}
    known_aliases = {a.lower() for a in TECH_ALIASES}

    # Extract clauses after technical prepositions up to clause boundaries
    matches = re.findall(
        r"\b(?:using|with|via|in)\s+([\w\s,]+?)(?=\s+\b(?:using|with|via|in|for|to|on|at|by)\b|[.;\n]|$)",
        clean_text,
        re.IGNORECASE
    )

    for clause in matches:
        words = re.findall(r"\b[A-Z][A-Za-z0-9_]+\b", clause)
        for word in words:
            w_low = word.lower()
            if (
                w_low not in known_canonicals
                and w_low not in known_aliases
                and w_low not in ENGLISH_STOPWORDS
                and w_low not in PROPER_NOUN_ALLOWLIST
            ):
                if len(word) > 2:
                    unrecognized.add(word)

    return unrecognized
