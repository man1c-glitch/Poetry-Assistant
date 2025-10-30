"""Core poetry analysis logic for the Poetry Assistant."""
from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field
import statistics
from typing import Dict, Iterable, List, Sequence


DEFAULT_POSITIVE_WORDS = {
    "bright",
    "calm",
    "delight",
    "dream",
    "gentle",
    "glow",
    "grace",
    "hope",
    "joy",
    "kind",
    "lively",
    "love",
    "radiant",
    "serene",
    "warm",
}

DEFAULT_NEGATIVE_WORDS = {
    "ache",
    "bleak",
    "cold",
    "dark",
    "despair",
    "fear",
    "grim",
    "lonely",
    "loss",
    "pain",
    "scar",
    "sorrow",
    "storm",
    "tear",
    "void",
}

DEFAULT_CLICHES = {
    "broken heart",
    "love is blind",
    "time will tell",
    "roses are red",
    "at the end of the day",
    "only time",
}

SENSORY_LEXICON: Dict[str, Iterable[str]] = {
    "visual": {
        "bright",
        "shadow",
        "glow",
        "color",
        "gleam",
        "dawn",
        "hue",
        "shine",
        "glimmer",
        "gloom",
    },
    "auditory": {
        "whisper",
        "echo",
        "song",
        "ring",
        "chime",
        "roar",
        "hush",
        "melody",
        "thunder",
        "silence",
    },
    "tactile": {
        "warm",
        "cold",
        "soft",
        "rough",
        "silken",
        "breeze",
        "touch",
        "grain",
        "smooth",
        "chill",
    },
    "gustatory": {
        "sweet",
        "bitter",
        "salty",
        "taste",
        "savor",
        "flavor",
        "honey",
        "tang",
        "spice",
        "ripe",
    },
    "olfactory": {
        "scent",
        "aroma",
        "fragrance",
        "musk",
        "perfume",
        "pine",
        "earth",
        "smoke",
        "odor",
        "rose",
    },
}

STOPWORDS = {
    "the",
    "and",
    "a",
    "an",
    "in",
    "on",
    "of",
    "to",
    "for",
    "with",
    "by",
    "from",
    "that",
    "this",
    "is",
    "are",
    "be",
    "as",
    "at",
    "it",
    "was",
    "were",
    "but",
    "or",
}


@dataclass
class AnalysisResult:
    """Structured result of a poetry analysis."""

    original_text: str
    patterns: Dict[str, object]
    tone: Dict[str, object]
    originality: Dict[str, object]
    structure: Dict[str, object]
    imagery: Dict[str, object]
    significance: Dict[str, object]
    praise: List[str] = field(default_factory=list)
    suggestions: List[str] = field(default_factory=list)


class PoetryAnalyzer:
    """Analyze poetry with lightweight heuristics."""

    def __init__(
        self,
        *,
        positive_words: Iterable[str] | None = None,
        negative_words: Iterable[str] | None = None,
        cliches: Iterable[str] | None = None,
        sensory_lexicon: Dict[str, Iterable[str]] | None = None,
    ) -> None:
        self.positive_words = {w.lower() for w in (positive_words or DEFAULT_POSITIVE_WORDS)}
        self.negative_words = {w.lower() for w in (negative_words or DEFAULT_NEGATIVE_WORDS)}
        self.cliches = {phrase.lower() for phrase in (cliches or DEFAULT_CLICHES)}
        self.sensory_lexicon = {
            sense: {word.lower() for word in words}
            for sense, words in (sensory_lexicon or SENSORY_LEXICON).items()
        }

    def analyze(self, poem: str) -> AnalysisResult:
        """Analyze a poem and return detailed observations."""
        cleaned = poem.strip()
        lines = [line.rstrip() for line in cleaned.splitlines()]
        stripped_lines = [line.strip() for line in lines]
        words = [self._clean_word(word) for line in stripped_lines for word in line.split()]
        words = [word for word in words if word]
        word_counts = Counter(words)

        patterns = self._analyze_patterns(stripped_lines, word_counts)
        tone = self._analyze_tone(words, word_counts)
        originality = self._assess_originality(cleaned.lower(), words, word_counts)
        structure = self._analyze_structure(lines)
        imagery = self._analyze_imagery(words)
        significance = self._analyze_significance(words, word_counts)

        praise = self._compile_praise(patterns, tone, originality, structure, imagery)
        suggestions = self._compile_suggestions(patterns, tone, originality, structure, imagery)

        return AnalysisResult(
            original_text=poem,
            patterns=patterns,
            tone=tone,
            originality=originality,
            structure=structure,
            imagery=imagery,
            significance=significance,
            praise=praise,
            suggestions=suggestions,
        )

    @staticmethod
    def _clean_word(word: str) -> str:
        return "".join(ch for ch in word.lower() if ch.isalpha())

    def _analyze_patterns(self, lines: Sequence[str], word_counts: Counter) -> Dict[str, object]:
        repeated_words = {
            word: count for word, count in word_counts.items() if count > 1 and len(word) > 2
        }
        line_lengths = [len(line.split()) for line in lines if line]
        rhyme_scheme = self._infer_rhyme_scheme(lines)

        dominant_patterns: List[str] = []
        if repeated_words:
            dominant_patterns.append(
                f"repetition around {', '.join(list(repeated_words)[:3])}"
            )
        if rhyme_scheme.strip("-"):
            dominant_patterns.append(f"rhyme scheme {rhyme_scheme}")
        if not dominant_patterns:
            dominant_patterns.append("free-form flow")

        return {
            "repeated_words": repeated_words,
            "line_lengths": line_lengths,
            "rhyme_scheme": rhyme_scheme,
            "dominant_patterns": dominant_patterns,
        }

    def _infer_rhyme_scheme(self, lines: Sequence[str]) -> str:
        suffix_map: Dict[str, str] = {}
        scheme: List[str] = []
        next_letter_ord = ord("A")

        for line in lines:
            words = [self._clean_word(word) for word in line.split()]
            words = [word for word in words if word]
            if not words:
                scheme.append("-")
                continue
            suffix = words[-1][-3:] if len(words[-1]) >= 3 else words[-1]
            if suffix not in suffix_map:
                suffix_map[suffix] = chr(next_letter_ord) if next_letter_ord <= ord("Z") else "?"
                next_letter_ord += 1
            scheme.append(suffix_map[suffix])

        return "".join(scheme)

    def _analyze_tone(self, words: Sequence[str], word_counts: Counter) -> Dict[str, object]:
        positive_hits = sum(count for word, count in word_counts.items() if word in self.positive_words)
        negative_hits = sum(count for word, count in word_counts.items() if word in self.negative_words)
        total_hits = positive_hits + negative_hits
        tone_score = (positive_hits - negative_hits) / total_hits if total_hits else 0.0
        if tone_score > 0.15:
            dominant = "uplifting"
        elif tone_score < -0.15:
            dominant = "somber"
        else:
            dominant = "balanced"
        emotional_words = [word for word in words if word in self.positive_words | self.negative_words]

        return {
            "positive_hits": positive_hits,
            "negative_hits": negative_hits,
            "tone_score": round(tone_score, 3),
            "dominant_tone": dominant,
            "emotional_words": emotional_words,
        }

    def _assess_originality(
        self,
        poem_lower: str,
        words: Sequence[str],
        word_counts: Counter,
    ) -> Dict[str, object]:
        total_words = len(words)
        unique_words = len(set(words))
        type_token_ratio = unique_words / total_words if total_words else 0
        encountered_cliches = [phrase for phrase in self.cliches if phrase in poem_lower]
        rare_words = [word for word, count in word_counts.items() if count == 1 and len(word) > 6]

        originality_level: str
        if type_token_ratio >= 0.65 and not encountered_cliches:
            originality_level = "striking"
        elif type_token_ratio >= 0.45:
            originality_level = "fresh"
        else:
            originality_level = "familiar"

        return {
            "type_token_ratio": round(type_token_ratio, 3),
            "cliches": encountered_cliches,
            "rare_words": rare_words[:10],
            "originality_level": originality_level,
        }

    def _analyze_structure(self, raw_lines: Sequence[str]) -> Dict[str, object]:
        line_lengths = [len(line.split()) for line in raw_lines if line.strip()]
        num_lines = len([line for line in raw_lines if line.strip()])
        blank_lines = sum(1 for line in raw_lines if not line.strip())
        stanza_count = blank_lines + 1 if num_lines else 0
        average_length = statistics.fmean(line_lengths) if line_lengths else 0
        variation = statistics.pstdev(line_lengths) if len(line_lengths) > 1 else 0

        return {
            "line_count": num_lines,
            "stanza_count": stanza_count,
            "average_line_length": round(average_length, 2),
            "line_length_variation": round(variation, 2),
            "has_consistent_line_length": variation < max(2, 0.2 * average_length),
        }

    def _analyze_imagery(self, words: Sequence[str]) -> Dict[str, object]:
        imagery_counts: Dict[str, int] = {sense: 0 for sense in self.sensory_lexicon}
        for word in words:
            for sense, lexicon in self.sensory_lexicon.items():
                if word in lexicon:
                    imagery_counts[sense] += 1
        total_imagery = sum(imagery_counts.values())

        strongest_senses = [sense for sense, count in imagery_counts.items() if count == max(imagery_counts.values() or [0]) and count]

        return {
            "imagery_counts": imagery_counts,
            "total_imagery_references": total_imagery,
            "dominant_senses": strongest_senses,
        }

    def _analyze_significance(self, words: Sequence[str], word_counts: Counter) -> Dict[str, object]:
        meaningful_words = [word for word in words if len(word) > 4 and word not in STOPWORDS]
        if not meaningful_words:
            return {
                "key_terms": [],
                "observations": "The poem relies on very concise language; key motifs are subtle.",
            }

        freq_counter = Counter(meaningful_words)
        key_terms = [word for word, _ in freq_counter.most_common(5)]
        observations = (
            "Recurring motifs such as "
            + ", ".join(key_terms)
            + " anchor the poem's thematic significance."
        )

        return {
            "key_terms": key_terms,
            "observations": observations,
        }

    def _compile_praise(
        self,
        patterns: Dict[str, object],
        tone: Dict[str, object],
        originality: Dict[str, object],
        structure: Dict[str, object],
        imagery: Dict[str, object],
    ) -> List[str]:
        praise: List[str] = []

        if patterns["dominant_patterns"] and patterns["dominant_patterns"][0] != "free-form flow":
            praise.append(
                "Purposeful patterning lends the poem a memorable cadence."
            )
        if tone["dominant_tone"] == "balanced":
            praise.append("A nuanced emotional palette keeps the tone intriguing.")
        elif tone["dominant_tone"] == "uplifting":
            praise.append("Buoyant emotional notes give the poem an uplifting glow.")
        elif tone["dominant_tone"] == "somber":
            praise.append("A consistent somber tone deepens the poem's introspection.")

        if originality["originality_level"] in {"striking", "fresh"}:
            praise.append("Inventive diction keeps the imagery feeling original.")

        if imagery["dominant_senses"]:
            praise.append(
                "Rich sensory cues ({}).".format(
                    ", ".join(imagery["dominant_senses"])
                )
            )

        if structure["has_consistent_line_length"]:
            praise.append("The structure maintains a steady rhythm that supports the message.")
        elif structure["line_length_variation"] > 0:
            praise.append("Varied line lengths create dynamic pacing.")

        if not praise:
            praise.append("The poem presents an engaging voice that invites reflection.")

        return praise

    def _compile_suggestions(
        self,
        patterns: Dict[str, object],
        tone: Dict[str, object],
        originality: Dict[str, object],
        structure: Dict[str, object],
        imagery: Dict[str, object],
    ) -> List[str]:
        suggestions: List[str] = []

        if not patterns["repeated_words"] and not patterns["rhyme_scheme"].strip("-"):
            suggestions.append(
                "Consider introducing a deliberate pattern or refrain to reinforce key ideas."
            )
        elif len(patterns["repeated_words"]) > 5:
            suggestions.append(
                "Streamline some repetitions to sharpen the poem's impact."
            )

        if tone["dominant_tone"] == "balanced" and tone["positive_hits"] + tone["negative_hits"] < 3:
            suggestions.append(
                "Amplify emotional diction to intensify the tone."
            )

        if originality["cliches"]:
            suggestions.append(
                "Reimagine familiar phrases ({}).".format(
                    ", ".join(originality["cliches"])
                )
            )
        elif originality["originality_level"] == "familiar":
            suggestions.append(
                "Experiment with more unexpected word choices or imagery."
            )

        if not imagery["total_imagery_references"]:
            suggestions.append(
                "Layer in sensory details to make the scene more vivid."
            )

        if not suggestions:
            suggestions.append(
                "Polish punctuation and enjambment to guide the reader's breath."
            )

        return suggestions
