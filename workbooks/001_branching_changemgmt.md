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

Please ensure you can access your NetBox instance using the URL and credentials provided to you.


## Exercise 1: Working with Branches

In this exercise, you will create a branch, isolate changes to that branch, review the differences, and then attempt to merge the changes into the main branch. The key concept is isolating changes before they affect production data.

### Task 1 – Create a Branch

1. Navigate to **Branching > Branches** in the NetBox menu.
2. Click the **+ Add** button to create a new branch.
3. Fill in the branch details:


   | Field | Setting |
   |---------|-------------|
   | Name    | Enter **add-device** |

4. Click **Create** to save the new branch.

### Task 2 – Switch to the Branch

1. Locate the branch selector in the top navigation bar of NetBox.
2. Click on the branch selector dropdown.
3. Select the **add-device** branch from the list.

> [!TIP]
> The branch indicator in the navigation bar will change color or display the branch name to confirm your active branch.

### Task 3 – Make a Change in the Branch

While in the **add-device** branch, you will create a new device.

1. Navigate to **Devices > Devices** and click **+ Add**.
2. Create a new device with the following values:


   | Field | Setting |
   |---------|-------------|
   | Name    | Enter **leaf3** |
   | Device Role | Select an appropriate role (e.g., **Leaf**) |
   | Device Type | Select an available device type |
   | Site    | Select any site |

3. Click **Create** to save the device.
4. Verify that **leaf3** now appears in the device list.

### Task 4 – Make Changes to Main

Now you will switch back to the main branch and make a separate change.

1. Click the branch selector and switch back to the **main** branch.
2. Navigate to **Devices > Devices** and select **leaf2**.
3. Click **Edit** and add a description as "**Example Description**.
4. Click **Save** to commit the change to the main branch.

> [!NOTE]
> This creates a scenario where both branches have changes that the other does not have.

### Task 5 – View Differences

1. Switch back to the **add-device** branch using the branch selector.
2. Navigate to **Branching > Branches** and select **add-device**.
3. Review the branch details page and locate the diff information:


   | Field | Setting |
   |---------|-------------|
   | Changes Ahead | Changes in this branch that are not in main |
   | Changes Behind | Changes in main that are not in this branch |


**Question**: What changes are shown as "ahead" and what changes are shown as "behind"?

<details>
<summary><b>Answer</b></summary>
<br>
The creation of <b>leaf3</b> should appear as a change "ahead" (exists in the branch but not in main). The modification to <b>leaf2</b> made in main should appear as a change "behind" (exists in main but not in this branch).

</details>

### Task 6 – Confirm the Schema ID

1. While viewing the **add-device** branch details, locate the **Schema ID** field.

> [!NOTE]
   > The Schema ID is used when querying the NetBox API (REST or GraphQL) via the HTTP header `X-NetBox-Branch` to specify which branch to return data from. 

### Task 7 – Sync Changes from Main

Before merging your changes, you should sync the latest changes from main into your feature branch.

1. Navigate to **Branching > Branches** and select **add-device**.
2. Click the **Sync** button. 
3. Click **commit changes** then click **Sync Branch** to pull changes from main.
4. Confirm that the "Changes Behind" count is now zero (note: you may need to refresh the page).
5. Go to **Devices > Devices** and select **leaf2**. Confirm the description shows **Example Description**.

### Task 8 – Attempt to Merge the Feature Branch

1. From the **add-device** branch details page, click **Merge**.
2. Leave the **Merge Strategy** as **Iterative**.
3. Observe that **Commit Changes** is greyed out, so the branch can't be merged.

> [!NOTE]
> With the Change Management plugin installed, an approved change request is required before merging. Without this plugin, **Merge Branch** would be clickable at this point. Therefore, leave **add-device** unmerged. We will continue with the theory section of Change Management.




## Exercise 2: Working with Change Management

In the previous exercise, Change Management blocked the merge because no change request had been approved. In this exercise, you will configure a policy and complete the approval workflow for a new branch.

### Task 1 – Create a Change Management Policy

First, you will create a policy, then create a rule that belongs to it.

1. Navigate to **Change Management > Policies** and click **+ Add**.
2. Create a new policy:


   | Field | Setting |
   |---------|-------------|
   | Name    | Enter **Standard Review Policy** |

3. Click **Create** to save the policy.

### Task 2 – Create Change Management Policy Rules

1. Navigate to **Change Management > Policy Rules** and click **+ Add**.
2. Create a new rule with the following values:


   | Field | Setting |
   |---------|-------------|
   | Policy  | Select the **Standard Review Policy** |
   | Name    | Enter **Approval Team 1** |
   | Enabled    | Enabled |
   | Minimum reviews | Enter **1** |
   | Reviewers | Select **your own user** (the one you are logged in as) |
3. Click **Create** to save the rule.



### Task 3 – Create a Change

1. Navigate to **Branching > Branches** and create a new branch called **add-prefix**.
2. Switch to the **add-prefix** branch.
3. Navigate to **IPAM > Prefixes** and click **+ Add**.
4. Create a new prefix:

   | Field | Setting |
   |---------|-------------|
   | Prefix  | Enter **10.0.0.0/24** |
   | Status  | Select **Active** |

5. Click **Create** to save the prefix.

### Task 4 – Attempt to Merge

1. Navigate to **Branching > Branches** and select **add-prefix**.
2. Click **Merge** to merge the changes to the main branch.
3. Observe the error message that appears.

**Question**: What message did you receive?

<details>
<summary><b>Answer</b></summary>
<br>
You should receive a message stating: 

> "No change request has been approved for this branch. Only 
dry runs are permitted." 

This indicates that the Change Management policy is enforcing change management approval.

</details>

### Task 5 – Create a Change Request 

1. From the branch details page, click **Request Review**.
2. Create a new Change Request using the following details:

| Field | Setting |
|---------|-------------|
| Name    | Enter **Add Prefix** |
| Policy  | Select **Standard Review Policy** |
| Branch  | Select **add-prefix** |
| Status  | Select **Needs Review** |
| Priority | Select **Medium** |

> [!NOTE]
> In a real environment, the reviewer would typically be a different person than the one who made the changes.

### Task 6 - Perform the Review

1. Go to **Change Management > Change Requests**, 
2. Within the list you will see your **Change Request** with a status of **Needs Review**.
3. Click on your **Change Request**.

You will now need to add the require review to your **Change Request** to allow the status to be marked as **Approved**. 

1. View (at a high level) the changes by clicking **Changes**.
2. Click on the **Add Review** button (right hand side)
3. Select **Approved** as the **Status**. 
4. Click **Create**.

You will now see the status of the **Change Request** has changed to **Approved**.

### Task 7 – Merge the Changes

1. With the change request now approved, go to **Branching > Branches**, select **add-prefix** and click **Merge**
2. Enable **Commit Changes**.
3. Click **Merge Branch**.

Your changes have now been added to the main branch after enforcing change review through the Change Management feature.

