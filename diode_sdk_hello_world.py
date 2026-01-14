from netboxlabs.diode.sdk import DiodeClient
from netboxlabs.diode.sdk.ingester import Device, Entity
from dotenv import load_dotenv

load_dotenv(".env")

def main():
    with DiodeClient(
        app_name="packet-coders-demo",
        app_version="0.1.0",
        target=DIODE_TARGET,
        client_id=CLIENT_ID,
        client_secret=CLIENT_SECRET,
    ) as client:

        entities = []

        device_1 = Device(
            name="leaf-03",
            device_type="vEOS",
            platform="EOS",
            manufacturer="Arista",
            site="lab",
            role="leaf",
            status="active",
        )

        device_2 = Device(
            name="leaf-04",
            device_type="vEOS",
            platform="EOS",
            manufacturer="Arista",
            site="lab",
            role="leaf",
            status="active",
        )

        entities.append(Entity(device=device_1))
        entities.append(Entity(device=device_2))

        response = client.ingest(entities=entities)

        if response.errors:
            print("Errors:")
            for error in response.errors:
                print(error)
        else:
            print("Devices ingested successfully")


if __name__ == "__main__":
    main()
