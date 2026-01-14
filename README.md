# Diode Demos and Examples


## Resources

- [Diode GitHub](https://github.com/netboxlabs/diode)
- [Diode SDK Documentation](https://netboxlabs.github.io/diode-sdk/)



```
export $(cat .env)        
docker run -v /home/rick/diode-demo/agents:/opt/orb/ \
-e DIODE_TARGET=${DIODE_TARGET} \
-e DIODE_CLIENT_ID=${DIODE_CLIENT_ID} \
-e DIODE_CLIENT_SECRET=${DIODE_CLIENT_SECRET} \
-e DEVICE_PASSWORD=${DEVICE_PASSWORD} \
netboxlabs/orb-agent:2.6.0 run -c /opt/orb/device_agent.yaml
```
