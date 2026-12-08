# Cohort - Easy - Linux
## Initial scan

### Nmap scan

22/tcp  open  ssh      OpenSSH 9.6p1 Ubuntu 3ubuntu13.18 (Ubuntu Linux; protocol 2.0)
80/tcp  open  http     nginx 1.24.0 (Ubuntu)
443/tcp open  ssl/http nginx 1.24.0 (Ubuntu)

### Host assignment
echo "<ip> cohort.htb" | sudo tee -a /etc/hosts

### Webapp

Resume: Analytics site that validates sources found through given urls(GET request)

Possible vulns:
- Host malicious shell, but will they be blocked by expected formats
- Webhook
- Validating tool CVE

## Vulnerability Assessment

When reuesting to webhook: 


```
Validation service unavailable

We could not reach the validation service. Please try again shortly.
```

The allowed files are:
- CSV 
- JSON
- NDJSON
- Parquet Java

### Possible Parquet Java Exploit

Perhaps this CVE could be interesting: CVE-2025-30065
Schema parsing allows for URL calling.

No can't be the application keeps rejecting.

## Return back to Initial scan

Checking requests, we find it posts to endpoint `/api/validate`
A goal could be bypassing this: `For security, internal and loopback addresses are rejected.`

As a wise man once said: "It's time to brute-force!"

So trying around a bit, we find out that `http://0` works. Let's try and find out if any files can be accessed...


