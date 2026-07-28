"""Lusha enrichment client.

Design doc only. Lusha is the primary enrichment provider for this
system (see README.md#stack). This module would wrap Lusha's API for two
distinct use cases: contact-level enrichment (Agent 1) and company-level
enrichment (Agent 2, finding security/engineering leaders at a company).
"""

from dataclasses import dataclass

from src.scraper.linkedin_export import Connection


@dataclass
class EnrichedContact:
    """Lusha enrichment result for a single contact.

    Attributes:
        connection: The original Connection this enrichment applies to.
        company_size: Employee headcount band, if available.
        verified_title: Lusha-verified job title, may differ from the
            LinkedIn-listed title.
        direct_email: Business email, if available and permitted for
            storage under the applicable data processing agreement.
        direct_phone: Business phone number, if available.
    """

    connection: Connection
    company_size: str | None
    verified_title: str | None
    direct_email: str | None
    direct_phone: str | None


@dataclass
class CompanyLeader:
    """A security or engineering leader identified at a target company.

    Used by Agent 2 to identify the actual intro target at a connection's
    employer, distinct from the connection itself.
    """

    full_name: str
    job_title: str
    linkedin_url: str | None


def enrich_contact(connection: Connection) -> EnrichedContact:
    """Enrich a single contact via Lusha (Agent 1 path).

    Args:
        connection: A filtered, exported connection.

    Returns:
        Enrichment data for the contact.

    Raises:
        NotImplementedError: This is a design-doc stub.
    """
    raise NotImplementedError("Design doc only - see docs/agent-1-end-user.md")


def find_company_leaders(company: str, target_titles: list[str]) -> list[CompanyLeader]:
    """Find relevant security/engineering leaders at a company (Agent 2 path).

    Args:
        company: Company name to search within Lusha.
        target_titles: Job titles considered a good intro target (for
            example, CISO, Head of Security, VP Engineering).

    Returns:
        Matching leaders found at the company, ranked by Lusha's default
        relevance ordering.

    Raises:
        NotImplementedError: This is a design-doc stub.
    """
    raise NotImplementedError("Design doc only - see docs/agent-2-lob.md")
