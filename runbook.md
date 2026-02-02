 ## Workflow

### Custom validators
 
### Branching
    - adding change
    - viewing changes and diffs

### Change Management
    - approving changes
    - policies

### Discovery
- Show NetBox Diode plugin
- Show SDK
- Show Agents
  - Network, go through configuration
  - Device, go through configuration
- Show branching.

#### Examples
**device agent**
```
docker run --rm \
  -v /home/rick/diode-demo/agents:/opt/orb/ \
  -e DIODE_CLIENT_ID="${DIODE_CLIENT_ID}" \
  -e DIODE_CLIENT_SECRET="${DIODE_CLIENT_SECRET}" \
  -e DEVICE_PASSWORD="${DEVICE_PASSWORD}" \
  netboxlabs/orb-agent:2.6.0 run -c /opt/orb/device_agent.yaml
```
**network agent**
```
        docker run --rm \
          -v /home/rick/diode-demo/agents:/opt/orb/ \
          -e DIODE_CLIENT_ID="${DIODE_CLIENT_ID}" \
          -e DIODE_CLIENT_SECRET="${DIODE_CLIENT_SECRET}" \
          netboxlabs/orb-agent:2.6.0 run -c /opt/orb/network_agent.yaml
```
**sdk excel**
```
uv run sdk/diode_sdk_import_excel.py
```
**sdk_simple**
``` 
uv run sdk/diode_sdk_simple_create.py
```

**Assurance**
- Make change to network.
- Run Diode
- View deviations
- Apply certain changes to a branch
- Apply changes from branch to NetBox

