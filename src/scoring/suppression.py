"""Suppression list checks against HubSpot.

Design doc only. This runs before scoring and tiering for every contact,
in both agents' pipelines - a suppressed contact is excluded before any
outreach candidate is generated. See docs/compliance.md#suppression-list.
"""

from dataclasses import dataclass
from enum import Enum

from src.enrichment.lusha_client import EnrichedContact


class SuppressionReason(Enum):
    """Why a contact was suppressed from outreach."""

    EXISTING_CUSTOMER = "existing_customer"
    OPEN_OPPORTUNITY = "open_opportunity"
    ACTIVE_PARTNER_CONTACT = "active_partner_contact"


@dataclass
class SuppressionResult:
    """Result of a suppression check for a single contact.

    Attributes:
        is_suppressed: Whether the contact should be excluded.
        reason: Why the contact was suppressed, if applicable. Always
            populated when `is_suppressed` is True, so exclusions remain
            auditable (see docs/architecture.md, `suppression_checks` table).
    """

    is_suppressed: bool
    reason: SuppressionReason | None


def check_suppression(contact: EnrichedContact) -> SuppressionResult:
    """Check a contact against the HubSpot suppression list.

    Cross-checks against existing Aikido customers, open opportunities,
    and active partner contacts pulled from HubSpot.

    Args:
        contact: An enriched contact, prior to scoring or tiering.

    Returns:
        Whether the contact is suppressed, and why.

    Raises:
        NotImplementedError: This is a design-doc stub.
    """
    raise NotImplementedError("Design doc only - see docs/compliance.md#suppression-list")
