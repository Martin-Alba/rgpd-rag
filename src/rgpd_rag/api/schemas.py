"""Request and response models of the HTTP API (what OpenAPI documents and the web UI reads)."""

from __future__ import annotations

from typing import Any

from pydantic import BaseModel, Field

from rgpd_rag.answering.pipeline import Response
from rgpd_rag.config import AgentMode, LLMProvider, RetrievalMode
from rgpd_rag.models import Article
from rgpd_rag.text import ALLOWED_TEXT


class AskRequest(BaseModel):
    question: str = Field(min_length=3, max_length=500, pattern=ALLOWED_TEXT)
    k: int | None = Field(default=None, ge=1, le=12, description="Context articles (TOP_K).")


class CitationOut(BaseModel):
    article_id: str
    cited_text: str
    start_block: int = Field(description="First cited paragraph (0-based).")
    end_block: int = Field(description="One past the last cited paragraph.")


class SegmentOut(BaseModel):
    text: str
    citations: list[CitationOut]


class AnswerOut(BaseModel):
    model: str
    segments: list[SegmentOut]
    refused: bool
    insufficient: bool = Field(description="The articles weren't enough: a warning, no answer.")
    missing: str = Field(description="What was missing, when `insufficient`.")
    invalid_citations: list[str] = Field(description="Citations dropped: not in the context.")


class SourceOut(BaseModel):
    id: str
    title: str
    context: str
    url: str
    paragraphs: list[str]

    @classmethod
    def of(cls, a: Article) -> SourceOut:
        return cls(id=a.id, title=a.title, context=a.context, url=a.url, paragraphs=a.paragraphs)


class AgentStepOut(BaseModel):
    tool: str
    args: dict[str, Any]
    result: str


class AgentOut(BaseModel):
    rule: str = Field(description="Paragraph tag with the rule it found; empty if none.")
    steps: list[AgentStepOut]


class Usage(BaseModel):
    input_tokens: int
    output_tokens: int


class AskResponse(BaseModel):
    answer: AnswerOut
    sources: list[SourceOut] = Field(description="Articles the answer was written from.")
    initial: list[str] = Field(description="Ids the first search returned.")
    agent: AgentOut | None = Field(description="The agent's research, if it ran.")
    timings_ms: dict[str, float]
    usage: Usage

    @classmethod
    def of(cls, response: Response) -> AskResponse:
        answer, research = response.answer, response.research
        return cls(
            answer=AnswerOut(
                model=answer.model,
                segments=[
                    SegmentOut(
                        text=s.text,
                        citations=[
                            CitationOut(
                                article_id=c.article_id,
                                cited_text=c.cited_text,
                                start_block=c.start_block,
                                end_block=c.end_block,
                            )
                            for c in s.citations
                        ],
                    )
                    for s in answer.segments
                ],
                refused=answer.refused,
                insufficient=answer.insufficient,
                missing=answer.missing,
                invalid_citations=answer.invalid_citations,
            ),
            sources=[SourceOut.of(a) for a in response.articles],
            initial=[a.id for a in response.initial],
            agent=(
                AgentOut(
                    rule=research.rule,
                    steps=[
                        AgentStepOut(tool=s.tool, args=s.args, result=s.result)
                        for s in research.steps
                    ],
                )
                if research
                else None
            ),
            timings_ms=response.timings_ms,
            usage=Usage(
                input_tokens=answer.input_tokens + (research.input_tokens if research else 0),
                output_tokens=answer.output_tokens + (research.output_tokens if research else 0),
            ),
        )


class SearchArticle(BaseModel):
    id: str
    title: str
    context: str


class SearchResponse(BaseModel):
    mode: RetrievalMode = Field(description="The mode actually used.")
    articles: list[SearchArticle]
    referenced: list[str] = Field(description="Ids named in the question, put first.")
    dense: list[str]
    keyword: list[str]
    timings_ms: dict[str, float]


class HealthResponse(BaseModel):
    ok: bool
    embedding_model: str | None
    llm_provider: LLMProvider
    llm_model: str
    retrieval_mode: RetrievalMode
    context_check: bool
    agent: AgentMode
    error: str | None = None


class ErrorResponse(BaseModel):
    detail: str
