"""Tier 2 automated LinkedIn-first outreach sequence.

Design doc only. See docs/architecture.md#tier-2-reply-and-handoff-sequence
for the exact reply/handoff mechanics this module would implement. The
hard constraint: a reply at any step must be a gate on the next send, not
a best-effort check - this module must never send a scheduled message to
a contact who has already replied.
"""

from dataclasses import dataclass
from datetime import datetime
from enum import Enum

from src.scoring.tiering import TieringResult


class SequenceStep(Enum):
    """Steps in the Tier 2 outreach sequence."""

    MESSAGE_1_RECONNECTION = "message_1_reconnection"
    MESSAGE_2_SOFT_ASK = "message_2_soft_ask"
    FINAL_FOLLOW_UP = "final_follow_up"


class SequenceStatus(Enum):
    """Current status of a contact's sequence."""

    IN_PROGRESS = "in_progress"
    REPLIED = "replied"
    COMPLETE_NO_REPLY = "complete_no_reply"


@dataclass
class SequenceState:
    """Tracked state for a single contact's Tier 2 sequence.

    Attributes:
        last_step_sent: The most recent step sent, if any.
        status: Current sequence status.
        sent_at: Timestamps for each step sent so far.
    """

    last_step_sent: SequenceStep | None
    status: SequenceStatus
    sent_at: dict[SequenceStep, datetime]


def send_next_step(tiering: TieringResult, state: SequenceState) -> SequenceState:
    """Send the next step in the sequence, if the contact has not replied.

    Must check `state.status` before sending - a status of REPLIED is a
    hard stop, regardless of what step would otherwise be next.

    Args:
        tiering: The contact's tiering result. Only Tier 2 contacts are
            valid input to this function.
        state: The contact's current sequence state.

    Returns:
        Updated sequence state after attempting the send.

    Raises:
        NotImplementedError: This is a design-doc stub.
    """
    raise NotImplementedError("Design doc only - see docs/agent-1-end-user.md")


def record_reply(state: SequenceState) -> SequenceState:
    """Mark a contact as replied and exit them from automation.

    This is the single most important function in this module: it must
    run before any subsequent scheduled send can occur, and it triggers
    the Slack handoff notification (see src/notifications/slack_notify.py).

    Args:
        state: The contact's current sequence state.

    Returns:
        Updated state with status set to REPLIED.

    Raises:
        NotImplementedError: This is a design-doc stub.
    """
    raise NotImplementedError("Design doc only - see docs/architecture.md#tier-2-reply-and-handoff-sequence")
