# Module: INFORMATION SECURITY (553/23/M07)

## Learning Outcome 01: ANALYSE CYBERSECURITY THREATS

This learning outcome introduces the field of digital forensics, which is the practice of collecting and analyzing data from computer systems to find evidence of a cybercrime. It covers the entire incident response lifecycle, from preparing for a breach to documenting the findings.

---

### 1.1 Conduct incident response

#### Content:
*   **Identify the phases of digital forensics:** Understanding the structured process professionals follow.
*   **Outline the basics of information security:** Core principles that guide security practices.
*   **Outline the procedure for preparing a system security plan:** Proactive steps to protect systems.

**Information Security Basics (The CIA Triad):**
A foundational model that guides security policies.

*   **Confidentiality:** Keeping data secret. Ensuring that information is not disclosed to unauthorized individuals, entities, or processes.
    *   **Example:** Using encryption to protect the contents of an email.
*   **Integrity:** Keeping data accurate and trustworthy. Maintaining the consistency, accuracy, and trustworthiness of data over its entire lifecycle.
    *   **Example:** Using file hashing (e.g., SHA-256) to verify that a downloaded file has not been altered.
*   **Availability:** Ensuring data and services are accessible when needed.
    *   **Example:** Using redundant servers (failover) to ensure a website remains online even if one server fails.

**Incident Response (IR):**
The systematic approach an organization takes to manage and mitigate the aftermath of a security breach or cyberattack.

**The Incident Response Lifecycle (Phases of Digital Forensics):**

This is a cyclical process. The lessons learned from one incident feed into the preparation for the next.

**Diagram: Incident Response Lifecycle**
```
      +----------------------+
      |      Preparation     |<---+
      +-----------+----------+    |
                  |               |
      +-----------v----------+    |
      |    Identification    |    |
      | (Detection & Analysis)|   |
      +-----------+----------+    |
                  |               |
      +-----------v----------+    |
      |      Containment     |    |
      +-----------+----------+    |
                  |               |
      +-----------v----------+    |
      |      Eradication     |    |
      +-----------+----------+    |
                  |               |
      +-----------v----------+    |
      |        Recovery      |    |
      +-----------+----------+    |
                  |               |
      +-----------v----------+    |
      | Post-Incident Activity| --+
      |   (Lessons Learned)   |
      +----------------------+
```

1.  **Preparation:** This is the proactive phase. It involves creating plans, assembling a team, and having the right tools in place *before* an incident happens.
    *   **Example:** Creating an Incident Response Plan document, training the IT staff on their roles, and purchasing forensic software licenses.
2.  **Identification (Detection & Analysis):** An incident is detected and confirmed. This could come from an automated alert (like an Intrusion Detection System) or a user report.
    *   **Example:** A SIEM system flags an unusually high number of failed login attempts from a single IP address, indicating a possible brute-force attack.
3.  **Containment:** The goal is to limit the damage and prevent the attacker from causing more harm.
    *   **Example:** Disconnecting an infected computer from the network to prevent malware from spreading.
4.  **Eradication:** The root cause of the incident is removed from the network.
    *   **Example:** Removing the malware, disabling a compromised user account, and patching the vulnerability that the attacker exploited.
5.  **Recovery:** Systems are carefully restored to normal operation. This includes restoring data from backups and monitoring the systems to ensure the threat is truly gone.
    *   **Example:** Restoring a database from a clean backup taken before the incident occurred.
6.  **Post-Incident Activity (Lessons Learned):** The team analyzes the incident. What went well? What could be improved? The Incident Response Plan is updated based on these findings.
    *   **Example:** The team determines that the response was slowed because the on-call contact list was out of date. They update the list and schedule quarterly reviews for it.

---

### 1.2 Conduct search and seizure

In a legal context, this refers to the lawful process of obtaining digital devices for investigation. In a corporate setting, this is governed by internal policies. An employee suspected of wrongdoing might have their company-owned laptop and phone collected for forensic analysis based on the terms of their employment agreement.

---

### 1.3 Collect evidence

#### Content:
*   **Demonstrate digital evidence collection in cybersecurity:** The hands-on process of acquiring data.
*   **Categorise types of collectible data:** Understanding the difference between volatile and non-volatile data.

**Digital Evidence:** Any information stored or transmitted in a digital form that can be used in a legal proceeding. It's crucial that evidence is collected in a way that is forensically sound, meaning the collection process itself does not alter the evidence.

**Types of Collectible Data (Order of Volatility):**
Evidence should be collected from most volatile to least volatile.

1.  **Volatile Data:** Data that is lost when a device loses power. It exists in transit or in temporary storage.
    *   **Examples:**
        *   **RAM (Random Access Memory):** Contains running processes, open files, network connections, and sometimes even encryption keys.
        *   **CPU Cache:** Extremely fast memory used by the processor.
        *   **Current Network Connections:** A list of active connections to and from a computer.
2.  **Non-Volatile Data:** Data that is preserved even when the device is powered off. It is stored on long-term storage media.
    *   **Examples:**
        *   **Hard Drives (HDD) and Solid-State Drives (SSD):** Contains the operating system, user files, logs, etc.
        *   **USB Drives, DVDs, etc.**
        *   **System Logs and Application Logs.**

---

### 1.4 Secure evidence

#### Content:
*   **Identify critical steps in preserving digital evidence:** Ensuring evidence remains untampered.

**Chain of Custody:** This is the most critical concept in securing evidence. It is a chronological record that documents the "who, what, when, where, and why" of the evidence. It tracks every person who handled the evidence, the date/time it was collected or transferred, and the purpose of the transfer.

**Example: Chain of Custody Log Entry**
| Date/Time         | Item Description        | Handled By (Name, Title) | From             | To                 | Purpose             |
|-------------------|-------------------------|--------------------------|------------------|--------------------|---------------------|
| 2023-10-31 09:15  | Laptop (Dell #12345)    | John Doe, IT Specialist  | User's Desk      | Secure Evidence Locker | Seized for analysis |
| 2023-10-31 11:30  | Hard Drive from #12345  | Jane Smith, Forensic Analyst | Evidence Locker  | Forensic Workstation| Create forensic image|

---

### 1.5 Acquire data

#### Content:
*   **Explain types of forensic acquisition methods:** How to copy data correctly.
*   **Use acquisition tools:** The software used for the job.

**Data Acquisition:** The process of creating a forensically sound copy (an "image") of digital evidence. A simple copy-and-paste is not sufficient because it alters file metadata (like the "last accessed" time).

**Acquisition Methods:**

*   **Disk-to-Image:** Creating a bit-for-bit, identical copy of an entire storage device (e.g., a hard drive) and saving it as a single file (the "forensic image"). This is the most common and preferred method as it captures everything, including deleted files and unallocated space.
*   **Live Acquisition:** Capturing volatile data (like RAM) from a system while it is still running.

**Acquisition Tools:**

*   **Hardware:** A **write-blocker** is a device that allows an analyst to read data from a hard drive without any possibility of writing to it, preventing contamination of the original evidence.
*   **Software:**
    *   **dd (and dc3dd/dcfldd):** A powerful command-line tool in Linux for creating raw disk images. The specialized forensic versions add features like hashing for integrity verification.
    *   **FTK Imager:** A free tool from AccessData that is widely used for creating forensic images.
    *   **EnCase:** A commercial, end-to-end forensic investigation suite.

---

### 1.6 & 1.7 Analyze and assess evidence

This is the investigative phase where the forensic analyst uses specialized software to examine the acquired data image. They might search for keywords, recover deleted files, analyze email headers, or reconstruct a timeline of user activity.

---

### 1.8 Document and report

The final step is to produce a detailed, formal report that describes the entire investigation. It should be written in clear, concise language that can be understood by a non-technical audience (like lawyers or management). It must detail the steps taken, the evidence found, and the conclusions drawn from that evidence.

---
---

## Learning Outcome 02: PRODUCE CYBERSECURITY RISK ASSESSMENT REPORT

A **risk assessment** is a formal process to identify, analyze, and evaluate potential security risks. The goal is to understand the risks and decide how best to manage them.

---

### 2.1 & 2.2 Perform scoping and identify risk

**Scoping:** Before starting, you must define the scope of the assessment. What are we assessing?
*   **Example:** "This assessment covers the customer database and the web server that hosts the company's e-commerce application."

**Risk Identification:**
This involves identifying the components of risk.
*   **Asset:** What are we trying to protect? (e.g., the customer database, the company's reputation).
*   **Vulnerability:** What is a weakness in our defenses? (e.g., an unpatched web server, weak employee passwords).
*   **Threat:** What is the danger that could exploit the vulnerability? (e.g., a hacker, a virus, an employee mistake).

**Diagram: The Asset-Threat-Vulnerability Cycle**
```
+----------------+      +----------------+      +----------------+
|      Asset     |----->|  Vulnerability |----->|     Threat     |
| (e.g., Database)|      |  (e.g., No FW) |      | (e.g., Hacker) |
+----------------+      +----------------+      +----------------+
        ^                                               |
        |                                               |
        +--------------------Risk-----------------------+
```

---

### 2.3 & 2.4 Analyse and evaluate risk

**Risk Analysis:**
This step involves determining how serious each identified risk is. It's often calculated with a formula:
`Risk = Likelihood x Impact`

*   **Likelihood:** How likely is it that this threat will occur? (e.g., High, Medium, Low).
*   **Impact:** If it does occur, how bad will the damage be? (e.g., Financial loss, reputational damage).

**Risk Evaluation:**
Once the level of risk is understood, the organization can decide how to treat it.
*   **Mitigate:** Apply security controls to reduce the risk (e.g., install a firewall).
*   **Accept:** The risk is low enough that the organization decides to live with it.
*   **Transfer:** Transfer the risk to a third party (e.g., buy cybersecurity insurance).
*   **Avoid:** Stop doing the activity that is causing the risk.

---

### 2.5 Document and report

The final output is a formal **Risk Assessment Report**. This document details all the identified risks, their analysis and evaluation, and the recommended controls for mitigating them. It is a key document for guiding the organization's security strategy.

---
---

## Learning Outcome 03: TEST VULNERABILITY AND PENETRATION

This LO covers the proactive and ethical "hacking" of systems to find and fix security weaknesses before malicious attackers do.

---

### 3.1, 3.2 & 3.3 Analyse, discover, and prioritize vulnerability

**Vulnerability Assessment:**
An automated process of scanning systems, networks, and applications for *known* vulnerabilities.

*   **Tools:** Nessus, OpenVAS, Qualys.
*   **Process:**
    1.  The scanner connects to a target system.
    2.  It checks for open ports, software versions, and configuration settings.
    3.  It compares this information against a database of thousands of known vulnerabilities.
    4.  It generates a report listing all the vulnerabilities it found, usually with a severity score (e.g., CVSS score).

**Vulnerability Prioritization:** Not all vulnerabilities are created equal. Prioritization involves considering:
*   **Severity Score (CVSS):** How technically severe is the vulnerability?
*   **Business Context:** How critical is the affected system? A critical vulnerability on a non-important test server is less of a priority than a medium vulnerability on the main e-commerce database.

---

### 3.4 - 3.7 Plan and perform penetration testing

**Penetration Test (Pen Test):**
A manual, goal-oriented exercise that simulates a real-world attack to find and *exploit* vulnerabilities. It goes a step further than a vulnerability assessment by trying to prove that a vulnerability can be used to cause damage.

**Penetration Testing Stages:**

1.  **Planning and Reconnaissance:** Defining the rules of engagement with the client. Gathering information about the target (e.g., IP addresses, technologies used).
2.  **Scanning:** Using tools like Nmap to discover live hosts, open ports, and running services.
3.  **Gaining Access (Exploitation):** Using tools like Metasploit to exploit a vulnerability and gain a foothold on a system.
4.  **Maintaining Access:** Attempting to install persistent access mechanisms (like a backdoor) to see if long-term control of the system is possible.
5.  **Analysis and Reporting:** Documenting all findings in a detailed report, including the steps taken to exploit vulnerabilities and recommendations for fixing them.

---
---

## Learning Outcome 04: MONITOR AND REPORT CYBERSECURITY THREATS

This is about the day-to-day work of a Security Operations Center (SOC), which involves continuous monitoring and response.

---

### 4.1 Automate threat collection

It is impossible to manually monitor all the activity on a network. Automation is key.

*   **Security Information and Event Management (SIEM):** This is the core tool. A SIEM ingests log data from many sources (firewalls, servers, workstations, etc.), correlates the data to find patterns, and generates alerts for suspicious activity.
    *   **Example:** A SIEM might receive a log from a firewall that a user's computer is communicating with a known malicious IP address. It would then correlate this with logs from the user's computer and generate a single, high-priority alert for the security analyst.

---

### 4.2 Analyze indicators of potential threats

**Indicator of Compromise (IoC):** A piece of forensic data that indicates a potential intrusion. Analysts use IoCs to hunt for threats.

*   **Examples of IoCs:**
    *   Unusual outbound network traffic.
    *   Anomalies in privileged user account activity.
    *   Suspicious registry or system file changes.
    *   Known malware file hashes or C2 domains.

---

### 4.3 Triage or tag threats with appropriate action

**Triage:** When a SIEM generates hundreds or thousands of alerts a day, triage is the process of quickly sorting through them to determine which ones are the most important and need immediate attention. This is a critical skill for a security analyst to avoid "alert fatigue."

---
---

## Learning Outcome 05: ENFORCE CYBERSECURITY COMPLIANCE

Compliance means following the rules, whether those rules are set by law, industry bodies, or internal policy.

---

### 5.1 & 5.6 Identify requirements and apply relevant legislation

Different types of data are subject to different rules. An organization must first identify what sensitive data it handles.

*   **Personally Identifiable Information (PII):** Name, address, ID numbers.
*   **Personal Health Information (PHI):** Medical records.
*   **Financial Data:** Credit card numbers, bank account details.

Based on the data type, different legal frameworks apply:
*   **GDPR:** Protects the data of EU citizens.
*   **HIPAA:** Protects patient health information in the US.
*   **PCI-DSS:** A standard that applies to any organization that accepts credit card payments.

---

### 5.2 - 5.5 Implement controls and policies

To achieve compliance, an organization must implement a range of controls.

*   **Appoint a Chief Information Security Officer (CISO):** A senior-level executive responsible for the organization's information security.
*   **Implement Technical Controls:** These are safeguards implemented in hardware or software.
    *   **Examples:** Firewalls, data encryption, password policies, network access control.
*   **Implement Policies, Procedures, and Process Controls:** These are administrative controls.
    *   **Examples:** An Incident Response Plan, an Acceptable Use Policy, regular employee security training.

---

### 5.7 Perform reviews and tests

Compliance is not a one-time event. It requires continuous monitoring.
*   **Regular Audits:** An internal or external auditor will review the controls to ensure they are being followed.
*   **Penetration Testing:** Can be used to test if the controls are effective at stopping attacks.

---
---

## Learning Outcome 06: SUPPORT CYBERSECURITY CUSTOMERS

This LO covers the operational aspects of providing security support, often in the context of a help desk or SOC.

---

### 6.1 & 6.2 Define incidents and develop SOPs

*   **Trouble Ticketing System:** A system used to track user-reported issues and security incidents. It's important to have clear definitions:
    *   **Event:** Any observable occurrence in a system or network. Most events are benign.
    *   **Incident:** A violation of security policy; a security event that has a negative consequence.
    *   **Problem:** The underlying root cause of one or more incidents.
*   **Standard Operating Procedures (SOPs):** Detailed, step-by-step checklists that guide an analyst on how to perform a specific task. SOPs ensure that responses are consistent, efficient, and complete.
    *   **Example SOP:** "Procedure for Handling a Phishing Email Report."

---
---

## Learning Outcome 07: ANALYSE NETWORK SECURITY

This covers the fundamental technologies and strategies for securing a computer network.

---

### 7.1, 7.3 & 7.6 Observe good practices, deploy systems, and ensure security

*   **Defense in Depth:** The strategy of having multiple layers of security controls. If one layer fails, another layer is there to stop the attack.
*   **Principle of Least Privilege:** Users and systems should only be given the minimum level of access and permissions necessary to perform their function.
*   **Network Segmentation:** Dividing a network into smaller, isolated segments. This can help to contain a breach if one part of the network is compromised.

---

### 7.2 & 7.4 Source and maintain hardware and software solutions

This involves deploying and managing various network security tools.

*   **Firewalls:** Act as a barrier between a trusted internal network and an untrusted external network (like the internet).
*   **Intrusion Detection/Prevention Systems (IDS/IPS):**
    *   **IDS:** Monitors network traffic and sends an alert if it detects suspicious activity.
    *   **IPS:** Sits in-line with network traffic and can actively block malicious packets.
*   **Virtual Private Network (VPN):** Uses encryption to create a secure "tunnel" over an untrusted network, allowing for secure remote access.
*   **Data Loss Prevention (DLP):** A set of tools and processes used to ensure that sensitive data is not lost, misused, or accessed by unauthorized users.

---

### 7.5 Generate performance and failure reports

This involves continuous monitoring of network security devices to ensure they are working correctly. It also includes generating regular reports on security incidents, network traffic patterns, and the overall security posture of the network.
