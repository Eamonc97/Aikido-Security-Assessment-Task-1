"""HubSpot sync: suppression source data and activity/pipeline writes.

Design doc only. This module has two responsibilities: (1) provide the
raw suppression data (customers, open opportunities, partner contacts)
that src/scoring/suppression.py checks contacts against, and (2) write
outreach activity back to HubSpot so it is attributable in pipeline
reporting.
"""

from dataclasses import dataclass
from datetime import datetime


@dataclass
class SuppressionListSnapshot:
    """A pulled snapshot of HubSpot records used for suppression checks.

    Attributes:
        customer_domains: Domains of existing Aikido customers.
        open_opportunity_domains: Domains with an open opportunity.
        partner_contact_urls: LinkedIn URLs of active partner contacts.
        pulled_at: When this snapshot was retrieved from HubSpot.
    """

    customer_domains: set[str]
    open_opportunity_domains: set[str]
    partner_contact_urls: set[str]
    pulled_at: datetime


@dataclass
class ActivityRecord:
    """A single piece of outreach activity to sync to HubSpot.

    Attributes:
        linkedin_url: Dedup key for the contact this activity relates to.
        activity_type: For example, "sequence_sent", "reply_received",
            "intro_request_sent", "suppressed".
        occurred_at: When the activity occurred.
        detail: Free-text context (for example, which sequence step).
    """

    linkedin_url: str
    activity_type: str
    occurred_at: datetime
    detail: str


def pull_suppression_snapshot() -> SuppressionListSnapshot:
    """Pull current customers, open opportunities, and partner contacts from HubSpot.

    Returns:
        A snapshot used as the input to suppression checks for the
        current pipeline run.

    Raises:
        NotImplementedError: This is a design-doc stub.
    """
    raise NotImplementedError("Design doc only - see docs/compliance.md#suppression-list")


def sync_activity(record: ActivityRecord) -> None:
    """Write a single activity record to HubSpot.

    Args:
        record: The activity to log.

    Raises:
        NotImplementedError: This is a design-doc stub.
    """
    raise NotImplementedError("Design doc only - see README.md#what-gets-measured")
