# 🚩 NetCheck — Command Injection CTF

A small, **intentionally vulnerable** web app packaged as a Docker image for hands-on security training. Students attack a simple "ping" tool, discover an **OS command injection** flaw, and capture a hidden flag.

<p>
  <img alt="Vulnerability" src="https://img.shields.io/badge/Vuln-OS%20Command%20Injection-b00020">
  <img alt="CWE" src="https://img.shields.io/badge/CWE-78-b00020">
  <img alt="OWASP" src="https://img.shields.io/badge/OWASP-A03%3A2021%20Injection-orange">
  <img alt="Difficulty" src="https://img.shields.io/badge/Difficulty-Beginner-2e7d32">
  <img alt="Stack" src="https://img.shields.io/badge/Stack-Python%20%7C%20Flask%20%7C%20Docker-2e74b5">
</p>

> [!WARNING]
> This application is **deliberately insecure**. Run it only on an isolated, local machine (it binds to `127.0.0.1`). **Never deploy it on a real network or the public internet.**

> [!CAUTION]
> This repository is the **instructor copy** — it contains the flag and full solution. Do **not** share the repo with students. Share only the built image (`simple-vuln-ctf.tar`) and [`README_STUDENTS.md`](README_STUDENTS.md).

---

## 📖 The challenge

> *"A small company runs an internal network tool that lets staff check whether a host is online. Rumour says the admin left something interesting on the server. **Find the flag.**"*

The web page runs `ping` against whatever host you type. The input is never sanitised, so it can be abused to run arbitrary commands and read a secret flag file (`flag{...}`) on the server.

![NetCheck app screenshot](images/Screenshot%202026-12-02%20095117.png)

---

## 🚀 Quick start

### Students — run the shared image
```bash
docker load -i simple-vuln-ctf.tar
docker run -d --rm -p 127.0.0.1:8080:5000 --name netcheck simple-vuln-ctf:latest
# open http://localhost:8080
```
Stop it when done:
```bash
docker stop netcheck
```

### Instructors — build & export the sharable image
```bash
docker build -t simple-vuln-ctf:latest .
docker save -o simple-vuln-ctf.tar simple-vuln-ctf:latest
# share simple-vuln-ctf.tar  (~47 MB)
```
On Windows you can just run the helper script:
```powershell
./build_and_export.ps1
```
Or use Compose to build & run locally:
```bash
docker compose up --build
```

---

## 🎯 Objective & rules

**Goal:** retrieve the flag in the format `flag{...}`.

**Rules (black-box):**
- ✅ Attack **only through the web page**.
- ❌ No `docker exec`, `docker cp`, or inspecting image layers — that's cheating.

---

## 🧩 Vulnerability

| Scheme | Record |
|---|---|
| **Type** | OS Command Injection → Remote Code Execution |
| **CWE** | [CWE-78](https://cwe.mitre.org/data/definitions/78.html) — Improper Neutralization of Special Elements used in an OS Command |
| **OWASP Top 10** | A03:2021 — Injection |
| **MITRE CAPEC** | CAPEC-88 — OS Command Injection |
| **MITRE ATT&CK** | T1190 (Initial Access) + T1059.004 (Execution — Unix Shell) |
| **CVE** | N/A — custom training code (CVEs apply to named products) |

**Root cause** — user input is concatenated into a shell command:
```python
cmd = f"ping -c 2 {host}"                      # host comes straight from the form
subprocess.run(cmd, shell=True, ...)           # shell=True → injection
```

<details>
<summary><b>💡 Solution & flag (spoiler — instructors only)</b></summary>

**Exploit** — type this in the input box:
```
127.0.0.1; cat /flag.txt
```
Other separators also work: `&&`, `|`, `$(...)`.

**Flag:** `flag{c0mm4nd_1nj3ct10n_p1ng_pwn3d}`

**Fix** — validate input and pass arguments as a list (no shell):
```python
import ipaddress, subprocess
ipaddress.ip_address(host)                     # rejects non-IP input
subprocess.run(["ping", "-c", "2", host], capture_output=True, text=True, timeout=10)
```
See [`SOLUTION_INSTRUCTOR.md`](SOLUTION_INSTRUCTOR.md) for the full write-up.
</details>

---

## 📂 Repository layout

| Path | Audience | Purpose |
|---|---|---|
| `simple-vuln-ctf.tar` | Students | The shareable Docker image |
| `README_STUDENTS.md` | Students | Setup, goal and rules |
| `app/app.py` | Instructor | The vulnerable Flask application |
| `Dockerfile` · `docker-compose.yml` | Instructor | Build definition |
| `flag.txt` | Instructor | The flag (edit to change it) |
| `build_and_export.ps1` | Instructor | Rebuild + export helper (Windows) |
| `SOLUTION_INSTRUCTOR.md` | Instructor | Full solution and remediation |
| `docs/NetCheck_CTF_Report.pdf` | Instructor | Formal design & exploitation report |

---

## 🔁 Changing the flag

Edit `flag.txt`, then rebuild and re-export:
```bash
docker build -t simple-vuln-ctf:latest .
docker save -o simple-vuln-ctf.tar simple-vuln-ctf:latest
```

---

## 🛡️ Disclaimer

For **education and authorised training only**. The authors accept no liability for misuse. Do not use these techniques against systems you do not own or have explicit permission to test.
