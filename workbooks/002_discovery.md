# Workbook 2: Discovery

## Learning Objectives

By the end of this workbook, you will be able to:
- Configure a dedicated branch for Diode imports.
- Use the Diode SDK to programmatically create devices in NetBox.
- Import device data from Excel spreadsheets using Diode SDK.
- Configure and run Network Discovery Agents to auto-discover devices.
- Understand how discovered data flows through the Assurance workflow.

## Overview

In this workbook, you will explore the various methods for importing data into NetBox using the Diode discovery features. You will work with the Diode SDK to create devices programmatically and import data from Excel files. You will also configure Discovery Agents to automatically discover network devices. Because Assurance is enabled, all imported data will be held for review rather than being applied directly to the main branch.

## Before You Begin

The following prerequisites are required before beginning these exercises:

1. Access to a NetBox instance with Diode plugin installed and configured.
2. Access to the terminal/command line to run Python scripts.
3. The Diode SDK installed in your Python environment.
4. The `devices.xlsx` file available in the project directory.

> [!NOTE]
> Your username and password would have been supplied to you previously. Ensure the Diode plugin is properly configured with API credentials.

---

## Exercise 1: Working with Diode SDK

In this exercise, you will import data into NetBox using the Diode SDK. The SDK provides a programmatic way to ingest device and infrastructure data.

### Task 1 – Create and Assign a Discovery Branch

Before importing data, you will configure a dedicated branch for Diode imports.

1. Navigate to **Branching > Branches** in NetBox.
2. Click **+ Add** to create a new branch.
3. Fill in the branch details:

   | Setting | Description |
   |---------|-------------|
   | Name    | Enter **imported_via_diode** |

4. Click **Create** to save the branch.
5. Navigate to the **Diode Plugin** settings (typically under **Plugins > Diode**).
6. Locate the branch configuration option.
7. Set the target branch to **imported_via_diode**.
8. Save the plugin settings.

> [!NOTE]
> Setting a dedicated branch for Diode imports ensures that discovered data is isolated until reviewed and approved.

### Task 2 – Create Devices Using Diode SDK

In this task, you will review and modify a Python script that uses the Diode SDK to create devices.

1. Open the file `diode_sdk_import_create.py` in your code editor.
2. Review the existing code structure that creates device objects.
3. Update the script to create **three** devices total. Add the following device definitions:

```python
device_1 = Device(
    name="leaf-01",
    device_type="vEOS",
    site="lab",
    role="leaf",
    manufacturer="Arista",
    tenant=TENANT
)
device_2 = Device(
    name="leaf-02",
    device_type="vEOS",
    site="lab",
    role="leaf",
    manufacturer="Arista",
    tenant=TENANT
)
device_3 = Device(
    name="leaf-03",
    device_type="vEOS",
    site="lab",
    role="leaf",
    manufacturer="Arista",
    tenant=TENANT
)
```

4. Save the script.
5. Run the script from the terminal:

```bash
python diode_sdk_import_create.py
```

6. Return to NetBox and answer the following questions.

**Question**: Has the imported data been added to the main branch?

<details>
<summary><b>Answer</b></summary>
<br>
No. The data has not been added to the main branch.

</details>

**Question**: Is the imported data showing within the imported_via_diode branch?

<details>
<summary><b>Answer</b></summary>
<br>
No. The data is not directly visible in the branch either.

</details>

**Question**: Where are the changes, and why are they not shown in main or the imported_via_diode branch?

<details>
<summary><b>Answer</b></summary>
<br>
The data is held within the <b>Assurance</b> section of NetBox to be approved and applied. When Assurance is enabled, imported data goes through a review workflow before being committed to any branch.

</details>

**Question**: What would happen if Assurance was not enabled?

<details>
<summary><b>Answer</b></summary>
<br>
If Assurance was not enabled, the changes would be placed directly into the branch set within the Diode plugin settings and would show as "changes ahead" ready to be merged.

</details>

### Task 3 – Import Data from Excel

In this task, you will use the Diode SDK to import device data from an Excel spreadsheet.

1. Open the file `diode_sdk_import_excel.py` in your code editor.
2. Review the script to understand how it reads the Excel file and creates device objects.
3. Locate the line where the site is assigned to each device. It should look similar to:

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
python diode_sdk_import_excel.py
```

7. Verify that the script completes without errors.

> [!NOTE]
> The imported data will be held in Assurance for review. In Workbook 3, you will learn how to review and apply this data.

---

## Exercise 2: Working with Discovery Agents

In this exercise, you will configure and run Discovery Agents to automatically discover network devices and import their data into NetBox.

### Task 1 – Review the Network Discovery Agent Configuration

1. Open the file `network_agent.yaml` in your code editor.
2. Review the configuration structure, paying attention to:
   - Target scope/IP ranges
   - Authentication credentials
   - Discovery parameters

3. Understand how the agent determines which devices to discover.

### Task 2 – Add a Device to the Discovery Scope

1. In the `network_agent.yaml` file, locate the scope or targets section.
2. Add another device to the scope so that the agent will discover **172.29.154.102**.
3. The configuration should look similar to:

```yaml
targets:
  - 172.29.154.101
  - 172.29.154.102
```

4. Save the configuration file.
5. Run the discovery agent from the terminal:

```bash
task run-network-agent
```

   Or use the appropriate command for your environment.

6. Observe the output and confirm you receive a success message.

> [!WARNING]
> If the discovery fails, check that the target device is reachable and that the credentials in the configuration are correct.

7. Navigate to NetBox.

**Question**: Can you see the imported devices in NetBox immediately?

<details>
<summary><b>Answer</b></summary>
<br>
No. Because Assurance is enabled, the discovered devices are held for review before being applied to any branch. You will not see them in the device list until they are approved through the Assurance workflow.

</details>

> [!NOTE]
> In Workbook 3, you will learn how to work with the Assurance feature to review and apply all the data imported in this workbook.

---

## Summary

In this workbook, you have learned how to:
- Configure a dedicated branch for Diode imports
- Use the Diode SDK to create devices programmatically
- Import device data from Excel spreadsheets
- Configure Discovery Agents to auto-discover network devices

All imported data is now held in the Assurance queue awaiting review. Continue to **Workbook 3: Assurance** to learn how to review, approve, and apply the discovered data.
