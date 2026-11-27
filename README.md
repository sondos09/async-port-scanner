# Async Port Scanner 🔍⚡

A lightweight and fast asynchronous port scanner built with Python's native `asyncio` library to check the status of network ports without blocking execution.

## Features
* **High Performance:** Uses `asyncio` for non-blocking network I/O operations.
* **Custom Timeout:** Prevents hanging on unresponsive or filtered ports by enforcing a configurable timeout.
* **Graceful Error Handling:** Cleanly catches connection refusals, timeouts, and OS-level socket errors.
* **Zero Dependencies:** Uses only Python's standard library.

## Requirements
* Python 3.7 or higher.

## Usage

Import the `scan_port_async` function and run it inside an `asyncio` event loop:

```python
import asyncio
from scanner import scan_port_async  # Assuming your file is named scanner.py

async def main():
    target_ip = "127.0.0.1"
    target_port = 80
    timeout = 2.0

    ip, port, is_open = await scan_port_async(target_ip, target_port, timeout)
    
    if is_open:
        print(f"Port {port} on {ip} is OPEN ✅")
    else:
        print(f"Port {port} on {ip} is CLOSED or FILTERED ❌")

if __name__ == "__main__":
    asyncio.run(main())
```

## API Reference

`scan_port_async(ip, port, timeout)`

* **Parameters:**
  * `ip` *(str)*: The target IP address or hostname.
  * `port` *(int)*: The target port number to scan.
  * `timeout` *(float | int)*: Maximum time in seconds to wait for a connection before timing out.
* **Returns:**
  * `tuple[str, int, bool]`: A tuple containing `(ip, port, is_open)`, where `is_open` is `True` if the port is open, and `False` otherwise.

## Disclaimer
This tool is intended for educational purposes and authorized network testing only. Do not use it to scan networks or systems without explicit permission.
