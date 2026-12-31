from typing import TypedDict

from langgraph.graph import END, START, StateGraph

from agents.analyst import analyst
from agents.researcher import researcher
from agents.reviewer import reviewer
from agents.writer import writer

MAX_WRITES = 3


class State(TypedDict):
    topic: str
    research: str
    analysis: str
    report: str
    feedback: str
    approved: bool
    writes: int


def research_node(state: State):
    return {"research": researcher(state["topic"])}


def analyst_node(state: State):
    return {"analysis": analyst(state["topic"], state["research"])}


def writer_node(state: State):
    report = writer(
        state["topic"], state["research"], state["analysis"], state["feedback"]
    )
    return {"report": report, "writes": state["writes"] + 1}


def reviewer_node(state: State):
    review = reviewer(state["topic"], state["report"])
    return {"approved": review.approved, "feedback": review.feedback}


def route_after_review(state: State):
    if state["approved"] or state["writes"] >= MAX_WRITES:
        return END
    return "writer"


builder = StateGraph(State)
builder.add_node("researcher", research_node)
builder.add_node("analyst", analyst_node)
builder.add_node("writer", writer_node)
builder.add_node("reviewer", reviewer_node)

builder.add_edge(START, "researcher")
builder.add_edge("researcher", "analyst")
builder.add_edge("analyst", "writer")
builder.add_edge("writer", "reviewer")
builder.add_conditional_edges("reviewer", route_after_review, ["writer", END])

graph = builder.compile()