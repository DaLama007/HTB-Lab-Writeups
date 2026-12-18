# ENIGMA - Retiring Machine - Easy - Linux

## Initial Recon
Add the ip to hosts.

### Nmap Scan
PORT     STATE SERVICE
22/tcp   open  ssh
80/tcp   open  http
110/tcp  open  pop3
111/tcp  open  rpcbind
143/tcp  open  imap
993/tcp  open  imaps
995/tcp  open  pop3s
2049/tcp open  nfs

With versions:
22/tcp   open  ssh      OpenSSH 9.6p1 Ubuntu 3ubuntu13.16 (Ubuntu Linux; protocol 2.0)
80/tcp   open  http     nginx 1.24.0 (Ubuntu)
110/tcp  open  pop3     Dovecot pop3d
111/tcp  open  rpcbind  2-4 (RPC #100000)
143/tcp  open  imap     Dovecot imapd (Ubuntu)
993/tcp  open  ssl/imap Dovecot imapd (Ubuntu)
995/tcp  open  ssl/pop3 Dovecot pop3d
2049/tcp open  nfs_acl  3 (RPC #100227)
Service Info: OS: Linux; CPE: cpe:/o:linux:linux_kernel

### Host flag
SSH-2.0-OpenSSH_9.6p1 Ubuntu-3ubuntu13.16

### Check site functionality
Site for IT support and other related services. 

#### Scanning for endpoints

index.html              [Status: 200, Size: 31133, Words: 6184, Lines: 1196, Duration: 25ms]

Only found the main page as an endpoint, so we should probably look at other services.

### Vulnerability Conspiracy Theories

I believe that the vuln lies in the imap service for emails. We should try submitting an email with mailicious content.


## Vulnerability

