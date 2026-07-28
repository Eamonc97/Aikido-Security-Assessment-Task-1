"""Slack notifications for reply handoff.

Design doc only. This is the mechanism by which automation hands a
conversation back to me the moment a real person replies - see
docs/architecture.md#tier-2-reply-and-handoff-sequence. Used by both
Agent 1 (Tier 2 sequence replies) and Agent 2 (intro request replies).
"""

from dataclasses import dataclass


@dataclass
class HandoffNotification:
    """A Slack notification for a reply requiring manual takeover.

    Attributes:
        contact_name: Full name of the contact who replied.
        linkedin_url: Dedup key / link to the contact's profile.
        thread_link: Link to the LinkedIn conversation thread.
        source_agent: Which agent's pipeline the contact came from
            ("agent_1_end_user" or "agent_2_lob"), so I know the context
            before opening the thread.
    """

    contact_name: str
    linkedin_url: str
    thread_link: str
    source_agent: str


def send_handoff_notification(notification: HandoffNotification) -> None:
    """Send a Slack notification for a contact requiring manual takeover.

    Args:
        notification: The handoff details to notify on.

    Raises:
        NotImplementedError: This is a design-doc stub.
    """
    raise NotImplementedError("Design doc only - see docs/architecture.md#tier-2-reply-and-handoff-sequence")
