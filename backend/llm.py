"""Minimal placeholder LLM / retrieval logic.

For portfolio purposes we do not call any external LLM providers here. Instead,
we provide a trivial implementation that can be replaced with OpenAI, Vertex
AI, or another LLM backend in a real deployment.
"""

from typing import List


def retrieve_relevant_chunks(query: str) -> List[str]:
    # In a full implementation this would perform vector search over a
    # documentation index. Here we simply return a static placeholder.
    return [
        "This is a placeholder documentation chunk explaining how to use the system.",
        "In production, this would be replaced with retrieved passages from a vector database.",
    ]


def generate_answer(query: str, context_chunks: List[str]) -> str:
    joined = " \n".join(context_chunks)
    return (
        "[Demo Answer] You asked: '" + query + "'.\n\n" 
        "In a production deployment, this response would be synthesized by an LLM " 
        "using retrieved documentation passages. For now, here are the context snippets: \n" 
        + joined
    )
