# Interface Down — Synthetic Training Runbook

## Symptoms
- Interface operational state is down.
- Traffic or a routing adjacency using the interface may be affected.

## Initial checks
- Check the administrative and operational state of the interface.
- Verify the interface name against the approved topology.
- Review interface alarms, error counters, and recent link-state changes.
- Check whether the connected peer reports a corresponding link issue.
- Confirm whether approved maintenance is in progress.

## Example read-only Juniper lab commands
- `show interfaces terse`
- `show interfaces <interface-name> extensive`
- `show log messages | last 30`

Confirm syntax for the exact device and software release.

## Possible causes
- Cable, optic, or physical connectivity issue.
- Remote port is down.
- Interface is administratively disabled.
- Hardware or negotiation issue.
- Planned maintenance.

## Caution
Check both ends and available evidence. Do not automatically enable, disable, or reconfigure an interface.
