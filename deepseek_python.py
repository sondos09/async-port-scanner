import asyncio

async def scan_port_async(ip, port, timeout):
    try:
        reader, writer = await asyncio.wait_for(
            asyncio.open_connection(ip, port), timeout=timeout
        )
        writer.close()
        await writer.wait_closed()
        return ip, port, True
    except (asyncio.TimeoutError, ConnectionRefusedError, OSError):
        return ip, port, False
