import argparse
import json
from pathlib import Path

def investigate(data):
    case = data.get('case_status', 'unknown').lower()
    assessment = data.get('assessment_status', 'unknown').lower()
    steps = [str(s).lower() for s in data.get('steps', [])]
    workflow = data.get('workflow_status', 'unknown').lower()
    error = data.get('error', 'unknown').lower()
    findings = []
    if not data.get('identifier_verified', False):
        findings.append('Verify the record reference in the approved incident system before continuing.')
    if case == 'not found':
        findings.append('Check record reference and whether this activity is independent of a case.')
    if assessment == 'in progress' and steps and all(s in ('complete', 'completed', 'canceled', 'cancelled') for s in steps):
        findings.append('Possible assessment/status inconsistency. Escalate to the application team with sanitized evidence.')
    if workflow == 'failed' and error == 'no retries left':
        findings.append('Workflow retry exhaustion. Ask an authorized workflow operator to assess recovery; do not retry automatically.')
    if error == 'graphql':
        findings.append('Check error logs and service health around the incident window; an outage is not established by one error.')
    if workflow == 'healthy':
        findings.append('No workflow failure indicated. Confirm current behavior with reporter before closure.')
    if not findings:
        findings.append('Insufficient evidence; inspect assessment status and workflow history using approved read-only tools.')
    return findings

def main():
    p = argparse.ArgumentParser(description='Offline synthetic L2 training assistant. Never enter patient or employer data.')
    p.add_argument('command', choices=['demo','analyze','checklist','templates'])
    p.add_argument('--file', type=Path, help='Synthetic JSON only')
    a = p.parse_args()
    if a.command == 'checklist':
        print('1. Confirm assignment and scope.\n2. Verify reference in approved system.\n3. Check record relationships and status.\n4. Review workflow and error logs.\n5. Escalate or seek authorized recovery.\n6. Confirm with reporter and document outcome.')
    elif a.command == 'templates':
        print('Synthetic SQL (adapt only after schema review):\nSELECT status FROM demo_assessment WHERE assessment_id = :assessment_id;\nSELECT status FROM demo_step WHERE assessment_id = :assessment_id;\n\nIllustrative Splunk template:\nindex=DEMO_INDEX earliest=-2h level=ERROR | stats count by error_type\n\nIncident update: Investigation in progress. Evidence reviewed: [sanitized summary]. Next action: [owner/action]. Resolution not yet confirmed.')
    else:
        if a.command == 'demo':
            data = dict(identifier_verified=True,case_status='in progress',assessment_status='in progress',steps=['complete','canceled'],workflow_status='failed',error='no retries left')
        else:
            if not a.file: p.error('--file required for analyze')
            data = json.loads(a.file.read_text())
        allowed = {'identifier_verified','case_status','assessment_status','steps','workflow_status','error'}
        if not isinstance(data, dict) or set(data)-allowed: p.error('Only synthetic status fields are accepted')
        for finding in investigate(data): print('- '+finding)
        print('Draft: Investigation ongoing; findings are preliminary. Awaiting validation and authorized next action.')

if __name__ == '__main__': main()
