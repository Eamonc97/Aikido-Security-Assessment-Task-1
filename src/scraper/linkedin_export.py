"""Filter and export 1st-degree LinkedIn connections.

Design doc only. This module would be responsible for the first stage of
both agents' pipelines: turning the raw 1st-degree connection list into a
filtered, deduplicated export ready for enrichment.

Intended source: LinkedIn Sales Navigator export (my own network only).
No connection outside 1st-degree is ever read or stored - see
docs/compliance.md.
"""

from dataclasses import dataclass


@dataclass
class Connection:
    """A single 1st-degree LinkedIn connection.

    Attributes:
        first_name: Connection's first name.
        last_name: Connection's last name.
        company: Current employer, as listed on LinkedIn.
        job_title: Current job title, as listed on LinkedIn.
        linkedin_url: Public profile URL. Used as the dedup key across
            Agent 1 and Agent 2 outputs.
        country: Connection's listed country.
        city: Connection's listed city.
        industry: Connection's employer industry category, used by
            Agent 2's filter.
    """

    first_name: str
    last_name: str
    company: str
    job_title: str
    linkedin_url: str
    country: str
    city: str
    industry: str


def filter_by_technical_title(connections: list[Connection], dach_only: bool = True) -> list[Connection]:
    """Filter connections for Agent 1 (End User Network Agent).

    Selects connections whose job title matches a technical/security
    buyer profile (CISO, CTO, CIO, Security Engineer, DevOps, DevSecOps,
    SOC, IT leadership, and close variants), optionally restricted to the
    DACH region.

    Args:
        connections: Full 1st-degree connection list.
        dach_only: If True, also restrict to Germany, Austria, and
            Switzerland based on the `country` field.

    Returns:
        The subset of connections matching Agent 1's filter criteria.

    Raises:
        NotImplementedError: This is a design-doc stub.
    """
    raise NotImplementedError("Design doc only - see docs/agent-1-end-user.md")


def filter_by_tech_industry(connections: list[Connection]) -> list[Connection]:
    """Filter connections for Agent 2 (Line of Business Agent).

    Selects connections at companies in tech-industry categories
    (Software Development, Computer and Network Security, IT Services and
    IT Consulting, Technology Information and Internet, Data
    Infrastructure and Analytics, IT System Custom Software Development,
    Computer Games, Artificial Intelligence), independent of job title.

    Args:
        connections: Full 1st-degree connection list.

    Returns:
        The subset of connections matching Agent 2's filter criteria.

    Raises:
        NotImplementedError: This is a design-doc stub.
    """
    raise NotImplementedError("Design doc only - see docs/agent-2-lob.md")


def dedup_against(connections: list[Connection], already_owned: list[Connection]) -> list[Connection]:
    """Remove connections already owned by another agent.

    Dedup key is `linkedin_url`. Used to exclude Agent 1's contacts from
    Agent 2's output, so each contact has exactly one outreach owner.

    Args:
        connections: Candidate connections for the current agent.
        already_owned: Connections already claimed by another agent.

    Returns:
        Connections from `connections` whose `linkedin_url` does not
        appear in `already_owned`.

    Raises:
        NotImplementedError: This is a design-doc stub.
    """
    raise NotImplementedError("Design doc only - see docs/agent-2-lob.md")
