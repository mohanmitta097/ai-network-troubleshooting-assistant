# BGP Neighbour Down — Synthetic Training Runbook

## Symptoms
- BGP peer state is not Established.
- Expected routes from the peer may be absent.

## Initial checks
- Check the physical and logical interface state associated with the peer.
- Verify local and peer IP addresses against the approved lab topology.
- Check whether the peer address is reachable using an approved diagnostic method.
- Review the BGP neighbour state and last reported error.
- Compare local and peer autonomous system values with the approved lab design.
- Review approved change records and relevant logs.

## Example read-only Juniper lab commands
- `show interfaces terse`
- `show bgp summary`
- `show route <peer-ip>`

Confirm syntax for the exact device and software release.

## Possible causes
- Associated interface or link is down.
- Peer address is not reachable.
- AS information does not match the intended design.
- Routing or policy issue.
- Remote peer issue.

## Caution
A BGP session being down does not prove the cause. Gather evidence first. Do not apply configuration changes based only on this runbook.
