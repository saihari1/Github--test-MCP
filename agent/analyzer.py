import json
import os
import re

import requests

from dotenv import load_dotenv

load_dotenv()

OLLAMA_URL = os.getenv("OLLAMA_URL")


def load_prompt(incident_data):

    with open("agent/prompts/incident_prompt.txt", "r") as file:

        template = file.read()

    return template.format(
        log_line=incident_data["log"],
        cpu_percent=incident_data["metrics"]["cpu_percent"],
        memory_percent=incident_data["metrics"]["memory_percent"],
        findings=incident_data["findings"],
        severity=incident_data["severity"],
    )


def extract_json(text):

    match = re.search(r"\{.*\}", text, re.DOTALL)

    if match:
        return match.group(0)

    return None


def analyze_log(incident_data):

    prompt = load_prompt(incident_data)

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "llama3",
            "prompt": prompt,
            "stream": False,
        },
    )

    raw_output = response.json()["response"]

    json_text = extract_json(raw_output)

    if not json_text:

        return {
            "severity": "unknown",
            "issue": "No JSON detected",
            "root_cause": raw_output,
            "impact": "Unknown",
            "recommended_actions": [],
        }

    try:

        return json.loads(json_text)

    except Exception as e:

        return {
            "severity": "unknown",
            "issue": "JSON parsing failed",
            "root_cause": str(e),
            "impact": "Unknown",
            "recommended_actions": [],
        }
