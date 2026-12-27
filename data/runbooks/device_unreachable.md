# Device Unreachable — Synthetic Training Runbook

## Symptoms
- Management connection or monitoring check fails.
- An approved reachability test does not receive a response.

## Initial checks
- Confirm device name and management address using approved inventory.
- Check whether the monitoring/source system has general network connectivity.
- Verify the management interface and route using approved read-only checks.
- Check whether access-control policy or planned maintenance explains the result.
- Compare reachability from an approved alternate management point, if permitted.
- Review recent alerts and change records.

## Possible causes
- Device availability or power issue.
- Management interface or upstream link issue.
- Routing path issue.
- Access-control policy or management-plane restriction.
- Monitoring source or tool issue.

## Caution
A failed ping does not always mean the device is down; ICMP may be filtered. Confirm through approved procedures and do not bypass access controls.
