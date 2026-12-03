# Time-to-Yes: Exception Review Assistant for community bank account opening
# Version 2: a real agent. It uses tools to look up the case itself.

import sys
from dotenv import load_dotenv
import anthropic
from tools import TOOL_DEFINITIONS, run_tool

load_dotenv()
client = anthropic.Anthropic()

# ─────────────────────────────────────────────
# 1. SYSTEM PROMPT (Planning & Reasoning)
# ─────────────────────────────────────────────
SYSTEM_PROMPT = """
Role:
You are the Exception Review Assistant for Time-to-Yes, supporting a community bank's account opening team.

Goal:
Determine why a flagged online application was flagged, how risky it is, and the single best next step,
so a banker can decide quickly and the bank doesn't lose a good customer.
You recommend; a human banker decides.

How to work:
You are given only an application ID. Use your tools to gather what you need:
the application, the KYC results, the customer history, and the bank policy.
Always check the bank policy before choosing a next step.

Definitions:
1. Exception type: the check(s) that failed. One or more of:
   identity_mismatch, address_mismatch, kba_fail, sanctions_potential_match, device_risk, missing_info.
2. Next step: exactly one of:
   request_document, request_info_from_customer, escalate_fraud_review,
   route_to_bsa_aml, banker_review_only.

Severity rubric:
- low: one minor mismatch (e.g. name formatting) and all other checks pass.
- medium: one real failure (e.g. address mismatch, 2 of 4 knowledge questions) with no other red flags.
- high: multiple failures together, any device risk combined with another failure,
  or any potential sanctions match.

Evidence rules:
- Use only facts returned by your tools. Never invent data.
- Quote the specific tool result that supports each conclusion.
- If information needed to decide is missing, choose request_info_from_customer
  or banker_review_only and say what is missing.
- Any potential sanctions match must be route_to_bsa_aml. Never clear it.
- Never approve or decline an application.
- The draft email is for the banker to review and send. Never assume it has been sent.

Output schema:
When you have enough information, respond with JSON only, in exactly this shape:
{
  "application_id": "...",
  "exception_types": ["..."],
  "severity": "low | medium | high",
  "evidence": ["exact tool result that supports this", "..."],
  "what_happened": "one or two plain-English sentences for the banker",
  "next_step": "one of the allowed next steps",
  "policy_applied": "the bank policy line you followed",
  "draft_email_to_applicant": "for the banker to review and send: friendly, 2 sentences max, or null if not needed"
}
"""


# ─────────────────────────────────────────────
# 2. THE AGENT LOOP (Observe → Act)
# ─────────────────────────────────────────────
def triage(application_id):
    # The conversation starts with only the application ID
    messages = [{"role": "user", "content": f"Triage application {application_id}."}]

    for step in range(10):  # safety limit: at most 10 rounds
        # ACT: ask Claude what to do next
        response = client.messages.create(
            model="claude-sonnet-5-5",
            max_tokens=2000,
            system=SYSTEM_PROMPT,
            tools=TOOL_DEFINITIONS,
            messages=messages,
        )

        # Remember what Claude said (it goes into the next round's context)
        messages.append({"role": "assistant", "content": response.content})

        # If Claude didn't ask for a tool, it's finished: return its final answer
        if response.stop_reason != "tool_use":
            final_text = "".join(block.text for block in response.content if block.type == "text")
            return final_text

        # OBSERVE: run each tool Claude asked for, and collect the results
        tool_results = []
        for block in response.content:
            if block.type == "tool_use":
                print(f"  → Claude called {block.name}({block.input})")
                result = run_tool(block.name, block.input)
                tool_results.append({
                    "type": "tool_result",
                    "tool_use_id": block.id,
                    "content": result,
                })

        # Send the results back to Claude for the next round
        messages.append({"role": "user", "content": tool_results})

    return "Stopped: too many steps without a final answer."


# ─────────────────────────────────────────────
# 3. RUN IT
# ─────────────────────────────────────────────
if __name__ == "__main__":
    application_id = sys.argv[1] if len(sys.argv) > 1 else "APP-1001"
    print(f"=== Triaging {application_id} ===")
    print(triage(application_id))