---
layout: Conceptual
title: Modern Standby | Microsoft Learn
canonicalUrl: https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/modern-standby
feedback_system: None
uhfHeaderId: MSDocsHeader-WinHW
breadcrumb_path: /windows-hardware/design/breadcrumbs/toc.json
author: windows-driver-content
ms.author: windowsmanufacturing
ms.service: windows-hardware-driver-quality
ms.subservice: windows-oem
ms.topic: article
recommendations: true
description: Windows 10 Modern Standby (MS) expands the Windows 8.1 Connected Standby power model to be more inclusive and allows systems based on rotational media and hybrid media (for example, SSD + HDD or SSHD), and/or a NIC that doesn’t support all of the prior requirements for Connected Standby to still take advantage of the low power idle model. In Modern Standby, the PC uses the S0 low power idle model. Modern Standby has the flexibility to configure the default behavior to limit network activity while in the low power state.
MS-HAID:
- cstandby.connected\_standby\_portal
- p\_weg\_hardware.modern\_standby
MSHAttr:
- PreferredSiteName:MSDN
- PreferredLib:/library/windows/hardware
ms.assetid: a5704441-d856-44ae-a3de-82c66af65098
ms.date: 2020-04-23T00:00:00.0000000Z
locale: en-us
document_id: 1ff3aed7-f207-adaf-89e4-4182bd847b8e
document_version_independent_id: d0c6ae55-9bff-b485-dcec-95c087abc415
updated_at: 2021-03-03T11:54:00.0000000Z
original_content_git_url: https://github.com/MicrosoftDocs/commercialization-docs-pr/blob/live/design/device-experiences/modern-standby.md
gitcommit: https://github.com/MicrosoftDocs/commercialization-docs-pr/blob/c219555b3949afaed58fa256b149135c8b1c96a5/design/device-experiences/modern-standby.md
git_commit_id: c219555b3949afaed58fa256b149135c8b1c96a5
site_name: Docs
depot_name: MSDN.design-oem
page_type: conceptual
toc_rel: ../toc.json
pdf_url_template: https://learn.microsoft.com/pdfstore/en-us/MSDN.design-oem/{branchName}{pdfName}
feedback_product_url: ''
feedback_help_link_type: ''
feedback_help_link_url: ''
word_count: 938
asset_id: device-experiences/modern-standby
moniker_range_name: 
monikers: []
item_type: Content
source_path: design/device-experiences/modern-standby.md
cmProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/bcbcbad5-4208-4783-8035-8481272c98b8
spProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/43b2e5aa-8a6d-4de2-a252-692232e5edc8
platformId: 71eedb53-3fe0-bbc2-6650-987644b05422
---

# Modern Standby | Microsoft Learn

Windows 10 Modern Standby (Modern Standby) expands the Windows 8.1 Connected Standby power model. Connected Standby, and consequently Modern Standby, enable an instant on / instant off user experience, similar to smartphone power models. Just like the phone, the S0 low power idle model enables the system to stay connected to the network while in a low power mode.

Although Modern Standby enables an instant on/off user experience like Connected Standby, Modern Standby is more inclusive than the Windows 8.1 Connected Standby power model. Modern Standby allows for market segments previously limited to the Traditional Sleep (S3) power model to take advantage of the low power idle model. Example systems include systems based on rotational media and hybrid media (for example, SSD + HDD or SSHD) and/or a NIC that doesn’t support all of the prior requirements for Connected Standby.

The number of systems supporting Modern Standby rather than S3 is increasing over time. The Modern Standby section outlines important changes, partner requirements, and best practices for enabling Modern Standby.

Note

Modern Standby is available for both Windows 10 desktop and Windows 10X.

Switching between S3 and Modern Standby cannot be done by changing a setting in the BIOS. Switching the power model is not supported in Windows without a complete OS re-install.

## Functional Overview of Modern Standby

A Modern Standby session encompasses the entire screen-off to screen-on user scenario. However, individual *screen off* and *sleep* segments make up an overall Modern Standby session. These states differentiate periods of quiescing software behavior from periods of long term low power. For this reason, Microsoft conceputalizes modern sleep as equivalent to traditional S3 sleep, with the added benefit of allowing value-added software activities to run periodically.

In Windows 10, low power is achieved by only waking from the lowest power state when absolutely necessary and only allowing software to execute in short, controlled bursts of activity, dramatically reducing the opportunities for software components to execute. Windows and the SoC hardware are always listening for interesting events (such as a network packet or user input at a keyboard) and will wake up instantly when needed. The system will wake when there is real time action required, such as for OS maintenance or when a user wakes the system.

Modern Standby consists of multiple hardware and software power modes, all of which occur with the screen turned off. The complexity of Modern Standby is a result of keeping the system alive to process background tasks, while ensuring that the system stays quiet enough to achieve long battery life.

### Entry to Modern Standby

Modern Standby starts when the user causes the system to enter sleep (e.g user pressing the power button, closing the lid, idling out, or selecting Sleep from the power button in the Windows Start menu). On entry to Modern Standby, apps and system software must be made ready for the transition to low-power operation. (See [Prepare software for Modern Standby](prepare-software-for-modern-standby).) After software components and apps have been prepared for low-power operation, hardware components, including their software device drivers, must be similarly prepared for low-power operation. (See [Prepare hardware for Modern Standby](prepare-hardware-for-modern-standby).) **Both software and hardware must be made ready for low-power operation.**

### Activity during Modern Standby

On-demand transitions to active mode can occur in response to user inputs, interrupts from networking devices and other hardware events. Windows transitions the SoC from active mode to idle mode after all software activity is stopped and the devices on and off the SoC have entered low-power states. (See [Transitioning between active and idle states](transitioning-between-idle-and-active-states).)

The networking and communications devices automatically transition between active and low-power modes based on the software activity of the system during Modern Standby. When there are no system services or Microsoft Store app background tasks that require the network, the networking device is in the low-power, protocol offload, and WoL patterns mode. When a system service or background task requires network access, Windows automatically transitions the networking device to an active mode.

On occasion, the system stays in the active mode (with the screen off) for a longer interval of time. These longer active intervals occur for a variety of reasons, for example, processing incoming email or downloading critical Windows updates. Windows components that are allowed to leave the SoC in the active power state are called [activators](activators) because they are registered with the power manager as capable of blocking the transition back to the idle power mode. The durations of these activities vary widely but are controlled to extend battery life. The durations of the activities can be viewed with the built-in [SleepStudy software tool](modern-standby-sleepstudy) or through Event Tracing for Windows (ETW)-based instrumentation.

On Windows 8.1 Connected Standby systems, during Modern Standby, Windows transitions the SoC from idle mode to active mode a minimum of every 30 seconds to perform kernel maintenance tasks. This maintenance activity is extremely brief in duration (typically no more than a few hundred milliseconds) and cannot be adjusted. This does not happen on Windows 10 Modern Standby systems.

### Resume from Modern Standby

When the user causes the system to resume from standby, e.g. presses the power button, the display is immediately turned on and networking devices are restored to their normal, active operating modes. The time from the power button press to the display turning on is less than one second. After the display is turned on and the networking device returns to normal operating mode, desktop applications resume and the system returns to its normal, screen-on active behavior.
