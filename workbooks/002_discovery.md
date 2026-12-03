# Workbook 2: Discovery

## Learning Objectives

By the end of this workbook, you will be able to:
- Use the Diode SDK to add Devices to NetBox using Python.
- Use the Diode SDK to import Devices from an Excel file.
- Configure and run Network Discovery Agents to auto-discover devices into NetBox.
- Configure and run Device  Discovery Agents to import device data into NetBox.

## Overview

In this workbook, you will explore the various methods for importing data into NetBox using the Diode discovery features. You will work with the Diode SDK to create devices programmatically and import data from Excel files. You will also configure Discovery Agents to automatically discover network devices.

## Before You Begin

1. Ensure you can access your NetBox instance using the URL and credentials provided to you.
2. Ensure you can access the device provided to you for terminal access.

## Exercise 1: Working with Diode SDK

In this exercise, you will import data into NetBox using the Diode SDK. The SDK provides a programmatic way to ingest device and infrastructure data using Python scripts.

### Task 1 – Create and Assign a Discovery Branch

Before importing data, you will configure a dedicated branch for Diode imports.

1. Navigate to **Branching > Branches** in NetBox.
2. Click **+ Add** to create a new branch.
3. Fill in the branch details:

   | Field | Setting |
   |---------|-------------|
   | Name    | Enter **imported_via_diode** |

4. Click **Create** to save the branch.
5. Go to **Diode / Settings** in the left-hand navigation.
6. Click Edit (top right).
7. Set the target branch to **imported_via_diode**.
8. Click **Save**.

### Task 2 - Confirm Diode Target and Credentials
In this task we will confirm the Diode target and client credentials which will be used shortly when configuring our Diode SDK and agent.

**Diode Target**

1. Navigate to **Diode / Settings** in the left-hand navigation.
2. Take note of the **Diode target**.

**Client Credentials**

1. Navigate to **Diode / Client Credentials** in the left-hand navigation.
2. Click **Add a credential**.
3. Add a **Client Name** of **discovery_credentials**.
4. Copy the **Client ID** and **Client Secret**.

### Task 3 - Setting Up the Discovery Environment

1. Go to your terminal environment.
2. Open the `.env` file in the repository root. The device password for the lab is already filled in.
3. Replace the three `###` values with your Diode target and the client credentials from Task 2. Leave `DEVICE_PASSWORD` as it is. For example:

`.env`
```
DIODE_TARGET=grpcs://packetcoders.cloud.netboxapp.com/diode
DIODE_CLIENT_ID=your-client-id
DIODE_CLIENT_SECRET=your-client-secret
DEVICE_PASSWORD=(already set)
```

Both SDK scripts and the agent tasks use `DIODE_CLIENT_ID` and `DIODE_CLIENT_SECRET`. The agent tasks in [Taskfile.yaml](../Taskfile.yaml) load `.env` and pass the credentials to Docker. The Device Discovery Agent also uses `DEVICE_PASSWORD` in Exercise 3.

### Task 4 – Creating Devices Using Diode SDK

In this task, you will use the Diode Python SDK to create 3 devices within your NetBox instance.

1. Open the file `sdk/diode_sdk_simple_create.py` in your code editor.
2. Review the existing code structure that creates device objects.
3. Update the script to create **three** devices total, by adding the following device definitions:

```python
    device_2 = Device(
        name="leaf-02",
        device_type="vEOS",
        site="London",
        role="leaf",
        manufacturer="Arista",
        tenant=TENANT
    )
    device_3 = Device(
        name="leaf-03",
        device_type="vEOS",
        site="London",
        role="leaf",
        manufacturer="Arista",
        tenant=TENANT
    )
```

4. Replace the existing `response = client.ingest(...)` line with the following to ingest all three devices. Keep this call inside the `with DiodeClient(...) as client:` block, after the device definitions:

```python
    response = client.ingest(entities=[
        Entity(device=device_1),
        Entity(device=device_2),
        Entity(device=device_3),
    ])
```

5. Save the script.
6. Run the script from the terminal:

```bash
uv run sdk/diode_sdk_simple_create.py
```

You should now see the terminal return: `Devices ingested successfully`.

7. Return to NetBox and answer the following questions.

**Question**: Has the imported data been added to the main branch?

<details>
<summary><b>Answer</b></summary>
<br>
No. The data has not been added to the main branch.

</details>

**Question**: Is the imported data showing within the <b>imported_via_diode</b> branch?

<details>
<summary><b>Answer</b></summary>
<br>
No. The data is not directly visible in the branch either.

</details>

**Question**: Where are the changes, and why are they not shown in <b>main</b> or the <b>imported_via_diode</b> branch?

<details>
<summary><b>Answer</b></summary>
<br>
The data is held within the <b>Assurance</b> section of NetBox to be approved and applied. When Assurance is enabled, imported data goes through a review workflow before being committed to any branch.

</details>

**Question**: What would happen if Assurance was not enabled?

<details>
<summary><b>Answer</b></summary>
<br>
If Assurance was not enabled, the changes would be placed directly into the branch set within the Diode plugin settings and would show as "changes ahead" within the configured branch.

</details>

### Task 5 – Import Data from Excel

In this task, you will use the Diode SDK to import device data from an Excel spreadsheet into your NetBox instance.

1. View the spreadsheet, `devices.xlsx`, by running the command:

```
uv run python -c "import pandas as p;print(p.read_excel('devices.xlsx').to_string(index=False))"
```

2. Open the file `sdk/diode_sdk_import_excel.py` in your code editor.
3. Review the script. In the script note:
  - the reading of the excel spreadsheet.
  - the looping over the data within the spreadsheet
4. Locate the line where the site is assigned to each device. It should look similar to:

```python
site=row.site,
```

4. Update this line to set all devices to a site of **Chicago**:

```python
site="Chicago",
```

5. Save the script.

**Question**: If you wanted to change the name of the Excel spreadsheet being imported, what would you need to change?

<details>
<summary><b>Answer</b></summary>
<br>
You would need to update the filename in the script where the Excel file is loaded, typically in a line like <code>pd.read_excel("devices.xlsx")</code> or similar.

</details>

6. Run the script from the terminal:

```bash
uv run python sdk/diode_sdk_import_excel.py
```

7. You should see the following response:
```
Adding devices:
  -- Device: RTR001
  -- Device: RTR002
  -- Device: RTR003
  -- Device: RTR004
  -- Device: RTR005
  -- Device: RTR006
  -- Device: RTR007
  -- Device: RTR008
  -- Device: RTR009
  -- Device: RTR010
  -- Device: RTR011
  -- Device: RTR012
  -- Device: RTR013
  -- Device: RTR014
  -- Device: RTR015
  -- Device: RTR016
  -- Device: RTR017
  -- Device: RTR018
  -- Device: RTR019
  -- Device: RTR020
Ingesting devices...
Devices ingested successfully
```

> [!NOTE]
> The imported data will be held in Assurance for review. In Workbook 3, you will learn how to review and apply this data.



## Exercise 2: Working with NetBox Network Discovery Agents

In this exercise, you will configure and run the Network Discovery Agent to automatically discover network devices and import their IP data into NetBox.

### Task 1 – Setup the Network Discovery Agent Configuration

1. Open the file `agents/network_agent.yaml` in your code editor.
2. Replace the current Diode target with the target you previously noted from your NetBox instance:

```
orb:
  config_manager:
    active: local
  backends:
    device_discovery:
      port: 22
    common:
      diode:
        target: <add_your_diode_target> <-----------
```

### Task 2 – Review the Network Discovery Agent Configuration

1. Within the configuration file: `agents/network_agent.yaml`.
2. Review the configuration file and note the following:
   - The authentication credentials, and the variable syntax `${VARIABLE_NAME}`.
   - The discovery scope.
   - The discovery default parameters. Such as site and tenant.

### Task 3 – Run the Network Discovery Agent

1. Open [Taskfile.yaml](../Taskfile.yaml) in the repository root and find the `network_agent` task. Review the Docker run command under its `cmds` section.
2. From the repository root, run the task:

```bash
task network_agent
```

After 20-30 seconds you will see a message similar to the following to show that the ingestion was successful:
```
{"time":"2026-02-03T10:36:08.605409192Z","level":"INFO","msg":"discovery complete","backend":"network_discovery","hosts_found":"10","policy":"discovery_1"}
{"time":"2026-02-03T10:36:08.749994562Z","level":"INFO","msg":"entities ingested successfully","backend":"network_discovery","policy":"discovery_1"}
```

3. Stop the agent via `Ctrl+C`.

> [!NOTE]
> The imported data will be held in Assurance for review. In Workbook 3, you will learn how to review and apply this data.


## Exercise 3: Working with NetBox Device Discovery Agents 

In this exercise, you will configure and run the Device Discovery Agent to automatically ingest the various attributes related to a device, such as IP addresses, etc.

### Task 1 – Setup the Device Discovery Agent Configuration

1. Open the file `agents/device_agent.yaml` in your code editor.
2. Replace the current Diode target with the target you previously noted from your NetBox instance:

```
orb:
  config_manager:
    active: local
  backends:
    device_discovery:
      port: 22
    common:
      diode:
        target: <add_your_diode_target> <-----------
...
```

### Task 2 – Review the Device Discovery Agent Configuration

1. Within the configuration file: `agents/device_agent.yaml`.
2. Review the configuration file and note the following:
   - The authentication credentials, and the variable syntax `${VARIABLE_NAME}`.
   - The discovery scope.
   - The discovery default parameters. Such as site and tenant.

### Task 3 – Add a Device to the Discovery Scope

1. In the `device_agent.yaml` file, locate the scope section.
2. Add another device to the scope so that the agent will discover **172.29.163.102** (spine2).
3. The configuration should look similar to:

```yaml
        scope:
          - driver: eos
            hostname: "172.29.163.101"
            username: "admin"
            password: ${DEVICE_PASSWORD}
          - driver: eos
            hostname: "172.29.163.102"
            username: "admin"
            password: ${DEVICE_PASSWORD}
```

### Task 4 – Run the Device Discovery Agent

1. Open [Taskfile.yaml](../Taskfile.yaml) in the repository root and find the `device_agent` task. Review the Docker run command under its `cmds` section.
2. From the repository root, run the task:

```bash
task device_agent
```

After 20-30 seconds you will see a message similar to the following to show that the ingestion was successful:

```
{"time":"2026-02-03T11:22:45.511093459Z","level":"INFO","msg":"Hostname 172.29.163.101: Successful ingestion","backend":"device_discovery","module":"device_discovery.client"}
{"time":"2026-02-03T11:22:45.511360424Z","level":"INFO","msg":"Job \"PolicyRunner.run (trigger: date[2026-02-03 11:22:43 UTC], next run at: 2026-02-03 11:22:43 UTC)\" executed successfully","backend":"device_discovery","module":"apscheduler.executors.default"}
```

3. Stop the agent via `Ctrl+C`.

> [!NOTE]
> The imported data will be held in Assurance for review. In Workbook 3, you will learn how to review and apply this data.


## Summary

In this workbook we have imported data into NetBox using the Diode SDK and Agents. A few takeaway points:
- All data now lives in NetBox Assurance, pending review
- The `imported_via_diode` branch was used to route and isolate all imports
- The `imported_via_diode` branch is no longer used

Additionally:
- Each import is tagged with an app-name to identify the data source
- SDK-based imports use a defined app-name
- Agent-based imports automatically populate the relevant source name

| field name | value |  import type
| --- | --- | --- |
| app-name | diode-sdk-simple | Diode SDK via diode_sdk_simple_create.py |
| app-name | diode-sdk-excel | Diode SDK via diode_sdk_import_excel.py |
