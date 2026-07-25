# google-cybersecurity-portfolio

Outputs from the course Google Cybersecurity

[Google Drive Link](https://drive.google.com/drive/folders/1GlY7J9_rkMYId1tAXOV0tPn2pfzMAcEe?usp=sharing)

# Contents

## Portfolio Activities

1. Analyze a vulnerable system for a small business
- Problem: A critical e-commerce database server storing customer data remained publicly exposed to the internet without proper access controls.
- Action: Executed a quantitative risk assessment per NIST SP 800-30 Rev. 1, identifying threat actors, mapping potential exploitation events, and calculating risk scores based on Likelihood and Severity.
- Result: Delivered a report to higher-ups, establishing that public database access posed a critical risk and requiring immediate remediation strategies.  

2. Apply filters to SQL queries
- Problem: Potential security breaches involving anomalous login attempts and unauthorized after-hours system access required targeted log investigation.
- Action: Built simple SQL queries using boolean logic (AND, OR, NOT), wildcards (LIKE '%'), and array filters (IN) across `employees` and `log_in_attempts` tables to isolate off-hours, out-of-country, and failed authentication events.
- Result: Uncovered suspicious authentication patterns and verified access across internal departments.  

3. Conduct a security audit
- Problem: Rapid global expansion placed a retail IT infrastructure under operational stress, creating compliance vulnerabilities regarding PCI DSS and GDPR.
- Action: Performed an internal security audit analyzing technical controls against regulatory requirements, identifying missing firewalls, absent IDS systems, unencrypted PCI cardholder data, and unclassified customer PII/SPII.
- Result: Produced concrete findings and prioritization based on audit findings.

4. Document an incident with an incident handler's journal
- Problem: Non-existent incident tracking across past security events.
- Action: Completed a standardized Incident Handler's Journal using the 5 W's framework (Who, What, When, Where, Why), recording technical indicators, affected assets, and exploited vulnerabilities.
- Result: Established a centralized incident baseline to accelerate future security decisions.

5. Update a file through a Python algorithm
- Problem: Manual updates to employee resource access allow-lists increases the risk of human error.
- Action: Wrote a modular Python script using file context managers (`with open`), string parsing (`.split(), `.join()`), and list-iteration logic to dynamically parse access records and update allowed IP addresses.
- Result: Automated access control updates, enforcing access for restricted data while minimizing manual administrative errors.  

6. Use Linux commands to manage file permissions
- Problem: Inconsistent directory and file permissions on research workstations exposed sensitive data to unauthorized internal users.
- Action: Conducted system audits using `ls -la` to inspect hidden and non-hidden file permissions, identifying authorization drift and reconfiguring read/write/execute rights across `user`, `group`, and `other` user types using `chmod`.
- Result: Re-established the principle of least privilege across the workstation environment, eliminating internal data leakage.

7. Use the NIST cybersecurity framework to respond to a security incident
- Problem: An unconfigured edge firewall permitted an ICMP flood attack to overwhelm internal network bandwidth, disrupting critical services for two hours.
- Action: Applied the NIST Cybersecurity Framework to execute immediate mitigation (blocking malicious ICMP packets, enforcing firewall rate-limiting, and validating source IPs) while deploying network monitoring and IDS/IPS rules for long-term detection.
- Result: Created an immediate plan based on the framework, prioritizing critical network services before restoring non-critical network services.


## Activities

* Analysis of network hardening
* Analyze network attacks
* Analyze network layer communication
* Apply OS hardening techniques
* Apply the PASTA threat model framework
* Classify the assets connected to a home network
* Determine appropriate data handling practices
* Explore cybersecurity organizations
* Identify the attack vectors of a USB drive
* Improve authentication, authorization, and accounting for a small business
* Investigate a suspicious file hash
* Research network protocol analyzers
* Review a final report
* Score risks based on their likelihood and severity
* Use a playbook to respond to a phishing incident


