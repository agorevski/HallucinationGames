---
name: studio-multiplayer
description: Specialist procedure for networked Android play - social verb and topology choices, authority and replicated state, a two-independent-client walking skeleton, reconnect/duplicate/version-mismatch/host-loss tests under healthy and lossy networks, and real-partner playtests. Use when implementing or testing sessions, joining, state sync, turn exchange, matchmaking, relays or servers.
---

# Networked play

Topology, hosting, accounts, public interaction and any recurring cost are **lead and owner decisions**. Workers implement and test the approved design and pause before provisioning anything. A LAN run, two windows on one machine, or a bot partner is a simulation; label it that way.

Name the social verb (coordinate, outguess, build together), player count, simultaneous vs asynchronous turns, private invite vs public discovery, and internet vs LAN requirement. Draw two players' first-session flows side by side. What useful thing can each do that the other cannot? What happens if a partner is late, disappears or finishes a turn while the other phone sleeps? Don't add accounts, public chat or live hosting without product need and owner consent. If public interaction is proposed, budget for age suitability, block/report, moderation and ongoing operations before approving it.

Compare viable topologies for this particular loop: local host/peer, authoritative service, or durable turn exchange. State who decides outcomes, what state is replicated, how sessions are identified, what survives disconnects, version mismatch behavior, and whether a host leaving ends the game. Explain latency, fairness, privacy, ongoing cost and operation burden in plain language. For remote play, account for discovery/relay or a server, expected concurrency and monthly cost including idle costs; pause before provisioning. A LAN prototype or two local windows is not proof of internet matchmaking.

Build a walking skeleton with **two independent clients**: join the same session, make a consequential action on one, see the accepted outcome on both, reach a result, replay or exit. For real-time games choose an appropriate update cadence, interpolation/prediction only where helpful, and reconcile to one outcome. For asynchronous games test stale turns, idempotent retries, expiry and notification-free re-entry rather than adding a tick server. Validate legal state transitions on the authority, don't trust a client score, and minimize stored player data.

Run the same scenario under healthy and delayed/lossy connections, background/foreground, reconnect, duplicate action, version mismatch and host loss; record both client builds and observed outcomes. Verify the advertised network type on separate devices before calling it release-ready. Playtest with real partners and swap roles: capture coordination, idle time, blame/confusion and whether each role wants another turn. A scripted bot may unblock UI work; label it a simulation and keep the social fun gate open.
