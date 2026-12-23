# Wi-Fi download speed, 23 December 2026

Alioth on Wi-Fi 6, 5 GHz, link 1200 Mbit/s (the highest the driver lists), 1000 Mbit/s internet line,
wired PC as reference. Build `1798058934` contains the fix and confirms it, see the
[Android check](android-audit-20261223.md#build-with-the-changes).

## Cause

From the local network the phone received about 870 Mbit/s, but only about 500 from near internet
servers, with one connection or four. The PC got 650 to 790. Encryption, CPU load, power save and the
receive window were ruled out.

About half of the internet packets arrive out of order, on the PC as well, so the cause of that lies
before the phone. GRO and delayed ACKs cannot cover such packets, and the phone sent one ACK for every
two packets, against one for 13 at home.

## Fix

Kernel `ae76f2dd2` sends a compressed ACK that came due while the socket was in use. `a2bb18c10`
leaves at least 250 us between two ACKs of a connection. `net.ipv4.tcp_ack_spacing_us` changes the
time, 0 turns it off.

| Average download, off and on in turns | Off | 250 us |
|---|---|---|
| Near server, 1 connection, 5 pairs | 495 | 651 |
| Near server, 4 connections, 5 pairs | 486 | 610 |
| Germany, 1 connection, 6 rounds | 302 | 320 |
| Germany and Amsterdam, 4 connections, 6 rounds | 604 | 559 |

Mbit/s. Near servers: every run with the fix beat every run without it. Far servers: the ranges
overlap, so neither a gain nor a small loss is shown. The PC got 43 to 107 from the same German server
at that time.

Measured on a test kernel started over USB, with the time set at run time. The committed code differs
in the default and lacks a driver experiment that was switched off. It was later confirmed in a ROM.
Local transfers, uploads and small requests were checked with 500 us and did not get slower.

## Did not help

- Collecting packets longer in the Wi-Fi driver before GRO: no gain on top of the fix, dropped.
- `tcp_delack_seg` with `tcp_use_userconfig`: the ACK count stayed the same.
- Wi-Fi high performance and low latency modes: no faster.

## Not checked

Battery use, a day of normal use, mobile data, hotspot, other routers.
