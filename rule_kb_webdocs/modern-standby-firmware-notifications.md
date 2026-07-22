---
layout: Conceptual
title: Modern Standby firmware notifications | Microsoft Learn
canonicalUrl: https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/modern-standby-firmware-notifications
feedback_system: None
uhfHeaderId: MSDocsHeader-WinHW
breadcrumb_path: /windows-hardware/design/breadcrumbs/toc.json
author: windows-driver-content
ms.author: windowsmanufacturing
ms.service: windows-hardware-driver-quality
ms.subservice: windows-oem
ms.topic: article
recommendations: true
description: Outlines the firmware notifications available to system designers for handling state transitions in Modern standby
MS-HAID:
- cstandby.modern\_standby\_firmware\_notifications
- p\_weg\_hardware.modern\_standby\_firmware\_notifications
MSHAttr:
- PreferredSiteName:MSDN
- PreferredLib:/library/windows/hardware
ms.assetid: dfd59983-f830-415b-87e7-7376e39bcddb
ms.date: 2019-12-31T00:00:00.0000000Z
locale: en-us
document_id: 993ee518-624a-a9f7-f775-490ea1105d39
document_version_independent_id: efb447af-09f2-8f3e-fa63-d272009c483e
updated_at: 2024-05-23T11:03:00.0000000Z
original_content_git_url: https://github.com/MicrosoftDocs/commercialization-docs-pr/blob/live/design/device-experiences/modern-standby-firmware-notifications.md
gitcommit: https://github.com/MicrosoftDocs/commercialization-docs-pr/blob/1abcb98769d77ba9828e38e7a619a056193adcc5/design/device-experiences/modern-standby-firmware-notifications.md
git_commit_id: 1abcb98769d77ba9828e38e7a619a056193adcc5
site_name: Docs
depot_name: MSDN.design-oem
page_type: conceptual
toc_rel: ../toc.json
pdf_url_template: https://learn.microsoft.com/pdfstore/en-us/MSDN.design-oem/{branchName}{pdfName}
feedback_product_url: ''
feedback_help_link_type: ''
feedback_help_link_url: ''
word_count: 1112
asset_id: device-experiences/modern-standby-firmware-notifications
moniker_range_name: 
monikers: []
item_type: Content
source_path: design/device-experiences/modern-standby-firmware-notifications.md
---

# Modern Standby firmware notifications | Microsoft Learn

In line with the Modern Standby system states outlined, Microsoft provides notifications to indicate when the system transitions into and out of these states. It is important to note that these are firmware notifications rather than OS-level notifications.

These notifications are a set of Device Specific Method (\_DSM) functions that can be used by the operating system to interact with system firmware for power and functionality optimizations around key system state transitions. When designing a Modern Standby-capable system, engineers must consider how and under what circumstances certain system behaviors should be implemented. One important factor in these decisions is the system's power state—the designer may want to take certain action when the display turns off, when the system enters sleep, etc. This section seeks to provide an overview of the notifications exposed for power state transitions on Modern Standby systems. Microsoft exposes notifications for three main transitions upon entry and exit. These transitions and corresponding notifications are shown in the following diagram:

## Enumerate Functions (Function 0)

In order for the operating system to interact with the platform, an ACPI device must be exposed through the Namespace. **This Device must include a \__CID object containing EISAID("PNP0D80").** This device's scope must contain the following \__DSM definition indicating which \__DSMs the device supports.

In order to indicate support for functions 3 through 8 listed above, the Enumerate Functions function (function 0) should return **Buffer(){0xFF, 0x01}**.

| \__DSM Function | Supported Since |
| --- | --- |
| Function 0, 3-6 | Windows 10 version 1903 |
| Function 7,8 | Windows 10 2004 |
| Function 9 | Windows 11 22H2 |

## Display Off Notification (Function 3)

This \__DSM Function will be invoked when the operating system has entered a state where all displays—local and remote, if any—have been turned off. This could occur based on some user action, e.g. a button press or lid close event, or expiration of some display power down timer.

- Arg0: UUID: **11E00D56-CE64-47ce-837B-1F898F9AA461**
- Arg1: Revision ID: 0
- Arg2: Function Index: 3
- Arg3: Unused

## Display On Notification (Function 4)

This \__DSM Function must be invoked if a Display Off Notification has occurred and any display—local or remote—is returned to an active state.

- Arg0: UUID: **11E00D56-CE64-47ce-837B-1F898F9AA461**
- Arg1: Revision ID: 0
- Arg2: Function Index: 4
- Arg3: Unused

## Lowest Power State Entry Notification (Function 5)

This \__DSM function is invoked when all software activity has ceased (no activators are held) allowing the system to enter its lowest power state. The system may enter and exit this state several times during a Modern Standby session to service explicitly allowed, user-desired behaviors.

- Arg0: UUID: **11E00D56-CE64-47ce-837B-1F898F9AA461**
- Arg1: Revision ID: 0
- Arg2: Function Index: 5
- Arg3: Unused

## Lowest Power State Exit Notification (Function 6)

This \__DSM function may be invoked whenever the system wakes from its lowest power state to run software activity (an activator is taken). The system may enter and exit this several times during a Modern Standby session.

- Arg0: UUID: **11E00D56-CE64-47ce-837B-1F898F9AA461**
- Arg1: Revision ID: 0
- Arg2: Function Index: 6
- Arg3: Unused

## Sleep Entry Notification (Function 7)

This \__DSM function is invoked when the system enters the Sleep state of a modern standby session. This is defined as entry into the low power phase, when all ancillary system quiescing behavior has completed, and only explicitly allowed, user-desired, value-adding software activity can run. Microsoft recommends keyboard backlight, power button LED and fan turn off at this notification, as it indicates that larger workloads should be completed and the system has officially entered its long-term Sleep state.

- Arg0: UUID: **11E00D56-CE64-47ce-837B-1F898F9AA461**
- Arg1: Revision ID: 0
- Arg2: Function Index: 7
- Arg3: Unused

## Sleep Exit Notification (Function 8)

This \__DSM function is invoked when the system exits from the Sleep state of a modern standby session. This is defined as exit from the low power phase, where the system is no longer in the explicit sleep state and may now allow larger workloads to run.

- Arg0: UUID: **11E00D56-CE64-47ce-837B-1F898F9AA461**
- Arg1: Revision ID: 0
- Arg2: Function Index: 8
- Arg3: Unused

## Turn On Display Notification (Function 9)

This \__DSM is invoked when the system intends to turn on the display when exiting Modern Standby.

- Arg0: UUID: **11E00D56-CE64-47ce-837B-1F898F9AA461**
- Arg1: Revision ID: 0
- Arg2: Function Index: 9
- Arg3: Unused
