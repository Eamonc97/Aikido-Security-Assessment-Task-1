"""Tiering: deciding who gets manual outreach vs. an automated sequence.

Design doc only. The MVP tiering rule is deliberately simple: all
C-suite contacts (CISO, CTO, CIO and equivalents) are Tier 1, regardless
of which agent surfaced them. Everything else is Tier 2. See
README.md#human-in-the-loop-by-design for the reasoning, and the
"Beyond the MVP" section for signals considered for later versions
(segment fit, headcount growth, funding rounds) - none of which are
part of this v1 rule.
"""

from dataclasses import dataclass
from enum import Enum

from src.enrichment.lusha_client import EnrichedContact


class Tier(Enum):
    """Outreach tier assigned to a contact."""

    TIER_1_MANUAL = "tier_1_manual"
    TIER_2_AUTOMATED = "tier_2_automated"


@dataclass
class TieringResult:
    """Tiering outcome for a single contact.

    Attributes:
        tier: The assigned tier.
        score: A relative ordering score within Tier 2, used to sequence
            outreach. Not used to move a contact between tiers in v1 -
            the C-suite rule is a hard gate, not a score threshold.
        rule_version: Identifier for the tiering rule version that
            produced this result, so tiering logic changes remain
            auditable over time (see docs/architecture.md, `tiering` table).
    """

    tier: Tier
    score: float
    rule_version: str


def tier_contact(contact: EnrichedContact) -> TieringResult:
    """Assign a tier to an enriched, non-suppressed contact.

    C-suite and equivalent titles (CISO, CTO, CIO) are always Tier 1,
    regardless of any other signal. All other contacts are Tier 2.

    Args:
        contact: An enriched contact that has already passed the
            suppression check.

    Returns:
        The assigned tier, score, and rule version.

    Raises:
        NotImplementedError: This is a design-doc stub.
    """
    raise NotImplementedError("Design doc only - see README.md#human-in-the-loop-by-design")
