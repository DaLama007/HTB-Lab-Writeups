# Bedside

# Nmap scan 
PORT     STATE    SERVICE VERSION
22/tcp   open     ssh     OpenSSH 10.0p2 Debian 7+deb13u4 (protocol 2.0)
80/tcp   open     http    Apache httpd 2.4.68
3000/tcp filtered ppp


**Answer 1: 2**

#  Gobuster

.hta                 (Status: 403) [Size: 316]
.htaccess            (Status: 403) [Size: 316]
.htpasswd            (Status: 403) [Size: 316]
index.php            (Status: 200) [Size: 7189]
javascript           (Status: 301) [Size: 355] [--> http://bedside.htb/javascript/]
server-status        (Status: 403) [Size: 316]


By checking index.php, we  are presented with a medical site:
[Site pic](pics/site.png)

And we arent allowed to access the /javascript/ folder hosted on this site.

By doing multiple scans:
.htaccess            (Status: 403) [Size: 316]
.htpasswd            (Status: 403) [Size: 316]
.hta                 (Status: 403) [Size: 316]
jquery               (Status: 200) [Size: 289782]


We find that jquery is accessible, which gives us this:

```

/*!
 * jQuery JavaScript Library v3.6.1
 * https://jquery.com/
 *
 * Includes Sizzle.js
 * https://sizzlejs.com/
 *
 * Copyright OpenJS Foundation and other contributors
 * Released under the MIT license
 * https://jquery.org/license
 */
```


Now back to the task:
To enumerate guests i ran:
ffuf -w /usr/share/SecLists/DNS/namelist.txt -u http://10.129.156.60 -H "HOST: FUZZ.bedside.htb".

and we find the host to be **research.bedside.htb**

If we request using that as the request host, we get:
```
HTTP/1.1 200 OK
Date: Sun, 06 Dec 2026 13:55:53 GMT
Server: Apache/2.4.68 (Debian)
X-Powered-By: pdfminer.six
Vary: Accept-Encoding
Content-Length: 3152
Keep-Alive: timeout=5, max=100
Connection: Keep-Alive
Content-Type: text/html; charset=UTF-8
+ request
```

The headers reveal that this python library is used: pdfminer.six

Revealing this CVE: CVE-2025-64512

Then by running this command:
`gobuster dir -u http://bedside.htb/ -w /usr/share/SecLists/Discovery/Web-Content/common.txt -H 'Host: research.bedside.htb'`
We discover:
uploads              (Status: 301) [Size: 370] [--> http://research.bedside.htb/uploads/]

