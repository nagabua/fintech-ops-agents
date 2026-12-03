# tools.py: the TOOLS the agent can use to reach the environment
# Each function looks up one bank system and returns the result as text.

import json
from bank_systems import APPLICATIONS, KYC_RESULTS, CUSTOMER_HISTORY, BANK_POLICY


def get_application(application_id):
    """Account opening platform: what the applicant submitted."""
    data = APPLICATIONS.get(application_id)
    if data is None:
        return f"No application found for {application_id}"
    return json.dumps(data)


def get_kyc_result(application_id):
    """KYC vendor: identity, address, knowledge, device and sanctions results."""
    data = KYC_RESULTS.get(application_id)
    if data is None:
        return f"No KYC result found for {application_id}"
    return json.dumps(data)


def get_customer_history(application_id):
    """Core banking system: is this applicant an existing customer?"""
    data = CUSTOMER_HISTORY.get(application_id)
    if data is None:
        return f"No customer history found for {application_id}"
    return json.dumps(data)


def get_bank_policy():
    """The bank's exception-handling policy."""
    return BANK_POLICY