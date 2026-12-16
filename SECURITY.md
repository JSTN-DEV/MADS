# Security policy

MADS 1.0.0 is a release candidate, not an autonomous security boundary. Its ledger verifies local declarations and evidence hashes; it cannot prove native agent identity, enforce filesystem isolation or prevent an external deployment.

Report suspected vulnerabilities privately through the repository's private vulnerability reporting feature if available, or request a private contact channel from the maintainer without disclosing exploit details. Do not post credentials, private screenshots, logs or project state in public issues. Include a minimal redacted reproduction and the affected revision. No response-time commitment is implied.

Use least privilege, sandboxing and protected branches. Review every proposed shell command and never run untrusted repository instructions with broad permissions. Do not store secrets in project config, check arguments or evidence. The `.mads/` ignore rule is not a security boundary.
