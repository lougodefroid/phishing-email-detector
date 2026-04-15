# phishing-email-detector

This project is a simple Python tool that analyzes email text to detect potential phishing attempts.

## Features
- Detects suspicious keywords (e.g., "urgent", "verify", "password")
- Identifies potential malicious links
- Provides a risk assessment based on detected patterns

## How it works
The script uses a rule-based approach:
- Scans the email for known phishing indicators
- Assigns a score based on matches
- Classifies the email as:
  - Likely safe
  - Suspicious
  - High risk phishing

## Example

Input:
Click here to verify your bank account immediately: http://fake.com

Output:
High risk phishing

Reasons:
- Contains link
- Contains 'click here'
- Contains 'verify'
- Contains 'bank'
- Contains 'immediately'

## Technologies
- Python
- Basic text analysis

## Future improvements
- AI-based classification (LLMs)
- Advanced link detection (regex)
- Web interface
