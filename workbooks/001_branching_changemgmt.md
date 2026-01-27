# Workbook 1: Branching and Change Management

## Learning Objectives

By the end of this workbook, you will be able to:
- Create and manage branches to isolate changes in NetBox.
- Navigate between branches and understand how changes are tracked.
- View and interpret differences between branches using the Diff feature.
- Sync changes from the main branch into a feature branch.
- Merge feature branch changes back into the main branch.
- Create and configure Change Management policies with approval rules.
- Submit changes for review and complete the approval workflow.

## Overview

In this workbook, you will learn how to use NetBox's branching feature to safely isolate changes before merging them into production. You will create feature branches, make changes in isolation, and understand how to view differences between branches. The second exercise introduces Change Management, which adds governance controls to ensure changes are reviewed and approved before being merged.

## Before You Begin

The following prerequisites are required before beginning these exercises:

1. Access to a NetBox instance with branching enabled.
2. A user account with permissions to create branches and manage change requests.
3. At least two existing devices (e.g., **leaf1** and **leaf2**) in your NetBox instance.

> [!NOTE]
> Your username and password would have been supplied to you previously.

## Exercise 1: Working with Branches

In this exercise, you will create a branch, isolate changes to that branch, review the differences, and then merge the changes into the main branch. The key concept is isolating changes before they affect production data.

### Task 1 – Create a Branch

1. Navigate to **Branching > Branches** in the NetBox menu.
2. Click the **+ Add** button to create a new branch.
3. Fill in the branch details:

   | Setting | Description |
   |---------|-------------|
   | Name    | Enter **add-device** |

4. Click **Create** to save the new branch.

### Task 2 – Switch to the Branch

1. Locate the branch selector in the top navigation bar of NetBox.
2. Click on the branch selector dropdown.
3. Select the **add-device** branch from the list.
4. Confirm that the interface now indicates you are working in the **add-device** branch.

> [!TIP]
> The branch indicator in the navigation bar will change color or display the branch name to confirm your active branch.

### Task 3 – Make a Change in the Branch

While in the **add-device** branch, you will create a new device.

1. Navigate to **Devices > Devices** and click **+ Add**.
2. Create a new device with the following values:

   | Setting | Description |
   |---------|-------------|
   | Name    | Enter **leaf3** |
   | Device Role | Select an appropriate role (e.g., **Leaf**) |
   | Device Type | Select an available device type |
   | Site    | Select your site |
   | Status  | Select **Active** |

3. Click **Create** to save the device.
4. Verify that **leaf3** now appears in the device list.

### Task 4 – Make Changes to Main

Now you will switch back to the main branch and make a separate change.

1. Click the branch selector and switch back to the **main** branch.
2. Navigate to **Devices > Devices** and select **leaf2**.
3. Click **Edit** and make a modification (for example, update the description or change the status).
4. Click **Save** to commit the change to the main branch.

> [!NOTE]
> This creates a scenario where both branches have changes that the other does not have.

### Task 5 – View Differences

1. Switch back to the **add-device** branch using the branch selector.
2. Navigate to **Branching > Branches** and select **add-device**.
3. Review the branch details page and locate the diff information:

   | Section | Description |
   |---------|-------------|
   | Changes Ahead | Changes in this branch that are not in main |
   | Changes Behind | Changes in main that are not in this branch |

4. Click on **Diff** to see a detailed comparison of the changes.

**Question**: What changes are shown as "ahead" and what changes are shown as "behind"?

<details>
<summary><b>Answer</b></summary>
<br>
The creation of <b>leaf3</b> should appear as a change "ahead" (exists in the branch but not in main). The modification to <b>leaf2</b> made in main should appear as a change "behind" (exists in main but not in this branch).

</details>

### Task 6 – Confirm the Schema ID

1. While viewing the **add-device** branch details, locate the **Schema ID** field.
2. Note the Schema ID value displayed.
3. This ID helps track the schema version and ensures compatibility when merging.

> [!NOTE]
> The Schema ID ensures that your branch is compatible with the current main branch schema. If the schema has changed significantly, you may need to rebase your branch.

### Task 7 – Sync Changes from Main

Before merging your changes, you should sync the latest changes from main into your feature branch.

1. Navigate to **Branching > Branches** and select **add-device**.
2. Click the **Sync** or **Rebase** button to pull changes from main.
3. Review any conflicts if they exist and resolve them.
4. Confirm that the "Changes Behind" count is now zero.

### Task 8 – Merge the Feature Branch

1. From the **add-device** branch details page, click **Merge**.
2. Review the summary of changes that will be merged into main.
3. Confirm the merge operation.
4. Switch to the **main** branch and verify that **leaf3** now exists.

> [!TIP]
> After a successful merge, the feature branch can be deleted if no longer needed.

---

## Exercise 2: Working with Change Management

In the previous exercise, there were no controls over who could merge or review changes. Change Management adds governance to the branching workflow by requiring approvals before merges can occur.

### Task 1 – Create a Change Management Policy

First, you will create a rule, then create a policy that uses that rule.

1. Navigate to **Change Management > Rules** and click **+ Add**.
2. Create a new rule with the following values:

   | Setting | Description |
   |---------|-------------|
   | Name    | Enter **Require Approval** |
   | Type    | Select **Approval Required** |

3. Click **Create** to save the rule.
4. Navigate to **Change Management > Policies** and click **+ Add**.
5. Create a new policy:

   | Setting | Description |
   |---------|-------------|
   | Name    | Enter **Standard Review Policy** |
   | Rules   | Select the **Require Approval** rule |

6. Click **Create** to save the policy.

### Task 2 – Make a New Branch and Change

1. Navigate to **Branching > Branches** and create a new branch called **add-prefix**.
2. Switch to the **add-prefix** branch.
3. Navigate to **IPAM > Prefixes** and click **+ Add**.
4. Create a new prefix:

   | Setting | Description |
   |---------|-------------|
   | Prefix  | Enter **10.0.0.0/24** |
   | Status  | Select **Active** |

5. Click **Create** to save the prefix.

### Task 3 – Attempt to Merge

1. Navigate to **Branching > Branches** and select **add-prefix**.
2. Click **Merge** to attempt merging the changes.
3. Observe the error message that appears.

**Question**: What message did you receive?

<details>
<summary><b>Answer</b></summary>
<br>
You should receive a message stating: <i>"No change request has been approved for this branch. Only dry runs are permitted."</i> This indicates that the Change Management policy is enforcing approval requirements.

</details>

### Task 4 – Perform the Review Process

1. From the branch details page, click **Request Review** or **Change Request**.
2. Select the **Standard Review Policy** from the policy dropdown.
3. Set the initial status to **Needs Review**.
4. Observe that the policy rules show a cross (indicating incomplete) and the status shows "Needs Review".
5. Navigate to the **Changes** tab to review the proposed changes.
6. Optionally, add comments on specific changes if needed.
7. Click **Add Review**.
8. In the review dialog, set the status to **Approved**.
9. Submit the review.
10. Observe that the status now shows **Approved** and the policy rules show complete (checkmark).

> [!NOTE]
> In a real environment, the reviewer would typically be a different person than the one who made the changes.

### Task 5 – Merge the Changes

1. With the change request now approved, click **Merge** or **Commit Changes**.
2. Confirm the merge operation.
3. Switch to the **main** branch.
4. Navigate to **IPAM > Prefixes** and verify that **10.0.0.0/24** now exists.

Your changes have now been added to the main branch after enforcing change review through the Change Management feature.

> [!TIP]
> Change Management policies can be customized with multiple rules, required reviewers, and automatic checks to match your organization's governance requirements.
