# Direct Addressing

Two Python examples of converting IPv4 addresses to integers and using those integers as array indices.

- `ipv4_to_integer.py`: combines four octets into a 32-bit integer, assuming valid IPv4 input.
- `direct_address_counter.py`: counts requests, checks activity, and decrements a counter in a 10-slot array.

```bash
python ipv4_to_integer.py
python direct_address_counter.py
```

The counter example supports only `0.0.0.0` through `0.0.0.9`. Direct addressing has collision-free O(1) lookup for fixed-size keys, but initialization and space cost O(N), where N is the number of possible keys. Covering all IPv4 addresses with packed four-byte counters would require 16 GiB; a Python list requires more. These examples allocate only 10 slots.
