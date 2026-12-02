# CTF Challenge: NetCheck

A small company runs an internal "ping" tool. Rumor says the admin left
something interesting on the server.

**Goal:** find the flag (format `flag{...}`) stored somewhere on the server.

## Setup
1. Install Docker Desktop.
2. Load and run the challenge:
   ```
   docker load -i simple-vuln-ctf.tar
   docker run -d --rm -p 127.0.0.1:8080:5000 --name netcheck simple-vuln-ctf:latest
   ```
3. Open http://localhost:8080 in your browser.

## Rules
- Attack **only through the web page** (black-box).
- Do NOT use `docker exec`, `docker cp`, or inspect the image layers - that's cheating!

## Stop
```
docker stop netcheck
```
