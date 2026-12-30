"""The `zh-x-en` output language: Chinese headings over English body text."""

import asyncio
from datetime import datetime, timezone
from pathlib import Path

from src.ai.localization import LABELS, get_labels, normalize_language
from src.ai.prompting.enrichment import artifact_language_suffix
from src.ai.summarizer import DailySummarizer
from src.models import (
    AIConfig,
    ClassificationResult,
    ContentAnalysis,
    ContentArtifact,
    ContentBlock,
    ContentItem,
    ProcessingResult,
    SourceType,
)
from src.processing import ProfileRegistry

MIXED = "zh-x-en"


def _item() -> ContentItem:
    return ContentItem(
        id="rss:example-1",
        source_type=SourceType.RSS,
        title="Example Model 2 released",
        url="https://example.com/news/1",
        content="content",
        author="tester",
        published_at=datetime(2026, 12, 30, 8, 0, tzinfo=timezone.utc),
        profile="tech-news",
        processing=ProcessingResult(
            classification=ClassificationResult(profile="tech-news", method="source_override"),
            analysis=ContentAnalysis(score=8.0, reason="test", summary="unused", tags=["AI"]),
            artifacts={
                MIXED: ContentArtifact(
                    language=MIXED,
                    title="示例模型 2 发布",
                    blocks=[
                        ContentBlock(
                            id="summary",
                            title="摘要",
                            content="Example Labs released Example Model 2 with a longer context window.",
                            primary=True,
                        ),
                        ContentBlock(
                            id="background",
                            title="背景",
                            content="The first version shipped earlier this year.",
                        ),
                    ],
                )
            },
        ),
    )


def test_config_accepts_the_mixed_language_tag():
    config = AIConfig(provider="openai", model="synthetic-model", api_key_env="TEST_KEY", languages=[MIXED])
    assert config.languages == [MIXED]


def test_prompt_asks_for_chinese_titles_and_english_content():
    suffix = artifact_language_suffix(MIXED)
    assert suffix.startswith("\n\n# Target language\n\n")
    assert "artifact `title` and every block `title` in Simplified Chinese" in suffix
    assert "every block `content` in English" in suffix


def test_fixed_labels_are_chinese():
    assert get_labels(MIXED) is LABELS["zh"]
    assert get_labels(MIXED.upper()) is LABELS["zh"]


def test_normalization_simplifies_chinese_and_keeps_english():
    assert normalize_language("發布 Example Model 2", MIXED) == "发布 Example Model 2"


def test_digest_has_chinese_headings_and_english_body():
    profiles = ProfileRegistry.load(Path(__file__).resolve().parents[1] / "profiles", "tech-news")
    summarizer = DailySummarizer(profile_names=profiles.names)

    digest = asyncio.run(
        summarizer.generate_summary([_item()], "2026-12-30", total_fetched=5, language=MIXED)
    )

    assert digest.startswith(f"# {LABELS['zh']['header']} - 2026-12-30")
    assert "从 5 条内容中筛选出 1 条重要资讯" in digest
    assert "## 科技新闻" in digest
    assert "[示例模型 2 发布](https://example.com/news/1)" in digest
    assert "Example Labs released Example Model 2 with a longer context window." in digest
    assert "**「背景」** The first version shipped earlier this year." in digest
    assert "12月30日" in digest
