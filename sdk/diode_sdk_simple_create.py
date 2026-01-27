from netboxlabs.diode.sdk import DiodeClient
from netboxlabs.diode.sdk.ingester import Device, Entity
from dotenv import load_dotenv
import os

load_dotenv(".env")

APP_NAME = "diode-sdk-simple"
APP_VERSION = "0.1.0"
DIODE_TARGET = os.getenv("DIODE_TARGET")
CLIENT_ID = os.getenv("CLIENT_ID")
CLIENT_SECRET = os.getenv("CLIENT_SECRET")
TENANT = "Diode SDK - Simple Device Creation"

with DiodeClient(
    app_name=APP_NAME,
    app_version=APP_VERSION,
    target=DIODE_TARGET,
    client_id=CLIENT_ID,
    client_secret=CLIENT_SECRET,
) as client:

    device_1 = Device(
        name="leaf-01",
        device_type="vEOS",
        site="London",
        role="leaf",
        manufacturer="Arista",
        tenant=TENANT
    )


    response = client.ingest(entities=[Entity(device=device_1)])

    if response.errors:
        print("Errors:")
        for error in response.errors:
            print(error)
    else:
        print("Devices ingested successfully")



