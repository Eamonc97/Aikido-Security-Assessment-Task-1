"""Agent 2 intro-request drafting.

Design doc only. This module produces a draft only - it never sends
anything. Every intro request is reviewed and sent manually. See
docs/agent-2-lob.md#5-draft-the-intro-request.
"""

from dataclasses import dataclass

from src.enrichment.lusha_client import CompanyLeader, EnrichedContact


@dataclass
class IntroDraft:
    """A drafted intro request, pending manual review.

    Attributes:
        contact: The 1st-degree connection being asked to make the intro.
        target: The security/engineering leader the intro is being
            requested to.
        draft_text: Draft message text. Always a starting point for
            manual personalisation, never sent as-is.
        relationship_score: Proxy relationship signal used to order
            drafts for review (see docs/agent-2-lob.md#4-score-by-proxy-relationship-signals).
    """

    contact: EnrichedContact
    target: CompanyLeader
    draft_text: str
    relationship_score: float


def draft_intro_request(contact: EnrichedContact, target: CompanyLeader) -> IntroDraft:
    """Draft a personalised intro request for a contact and target.

    Args:
        contact: The connection being asked to make the introduction.
        target: The security/engineering leader identified as the intro
            target at the contact's company.

    Returns:
        A draft intro request, with status implicitly "pending review" -
        this function has no side effects and sends nothing.

    Raises:
        NotImplementedError: This is a design-doc stub.
    """
    raise NotImplementedError("Design doc only - see docs/agent-2-lob.md")
