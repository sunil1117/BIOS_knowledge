---
layout: Conceptual
title: 錯誤檢查代碼參考 - Windows drivers | Microsoft Learn
canonicalUrl: https://learn.microsoft.com/zh-tw/windows-hardware/drivers/debugger/bug-check-code-reference2
schema: Conceptual
adobe-target: true
author: robinharwood
breadcrumb_path: /windows-hardware/drivers/breadcrumbs/toc.json
depot_name: Win.drivers
description: 探索常見的錯誤檢查、檢閱錯誤檢查畫面上顯示的程序代碼，並瞭解如何在 Windows 調試程式 （WinDbg） 中使用 ！analyze 擴充功能。
document_id: ddc632b2-f4e1-b784-dd1e-878feac077f9
document_version_independent_id: 7a6866f4-3333-f2d1-86d7-dbb3d00925e0
feedback_help_link_type: get-help-at-qna
feedback_help_link_url: https://learn.microsoft.com/en-us/answers/tags/384/windows-hardware-performance
feedback_product_url: https://support.microsoft.com/help/4021566/windows-10-send-feedback-to-microsoft-with-feedback-hub-app
feedback_system: Standard
git_commit_id: 95b32c50eb443f295015f9f9429174a715bf5976
gitcommit: https://github.com/MicrosoftDocs/windows-driver-docs-pr/blob/95b32c50eb443f295015f9f9429174a715bf5976/windows-driver-docs-pr/debugger/bug-check-code-reference2.md
locale: zh-tw
ms.author: roharwoo
ms.custom: se-defect-target
ms.date: 2025-07-15T00:00:00.0000000Z
ms.service: windows-hardware-driver-quality
ms.subservice: debugger
ms.topic: error-reference
original_content_git_url: https://github.com/MicrosoftDocs/windows-driver-docs-pr/blob/live/windows-driver-docs-pr/debugger/bug-check-code-reference2.md
recommendations: true
Search.Product: eADQiWindows 10XVcnh
site_name: Docs
uhfHeaderId: MSDocsHeader-Windows
updated_at: 2026-06-23T06:19:00.0000000Z
ms.translationtype: MT
ms.contentlocale: zh-tw
loc_version: 2025-07-24T05:08:17.5484501Z
loc_source_id: Github-158612909#live
loc_file_id: Github-158612909.live.Win.drivers.debugger/bug-check-code-reference2.md
page_type: conceptual
toc_rel: toc.json
word_count: 1551
asset_id: debugger/bug-check-code-reference2
item_type: Content
cmProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/bcbcbad5-4208-4783-8035-8481272c98b8
spProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/43b2e5aa-8a6d-4de2-a252-692232e5edc8
platformId: dc253d4e-38cc-0f85-49bc-0e0fa607c0ee
---

# 錯誤檢查代碼參考 - Windows drivers | Microsoft Learn

本文說明錯誤檢查畫面上顯示的常見錯誤檢查碼。 你可以在 Windows 除錯器（WinDbg）中使用 [！analyze](../debuggercmds/-analyze) 擴充功能來顯示錯誤檢查程式碼的資訊。

本文中的資訊適用於程式設計人員。 視您的案例需求而定，您可能對另一篇文章感興趣：

- 如果您是系統顯示錯誤檢查程式代碼的客戶，請參閱 [解決 Windows 中的藍螢幕錯誤](https://support.microsoft.com/windows/resolving-blue-screen-errors-in-windows-60b01860-58f2-be66-7516-5c45a66ae3c6)。
- 如果您是 IT 專業人員，您可以在 [進階疑難解答中尋找停止程式代碼錯誤](/zh-tw/troubleshoot/windows-client/performance/stop-code-error-troubleshooting)的詳細資訊。
- 關於錯誤檢查系統停止錯誤的一般資訊，請參見[錯誤檢查。](bug-checks--blue-screens-)

## 使用 WinDbg 顯示停止代碼資訊

如果你在找一篇文章沒描述的特定錯誤檢查程式碼，可以用 WinDbg 裡的 [！analyze](../debuggercmds/-analyze) 擴充功能。 此命令會導致 WinDbg 顯示指定錯誤檢查程式代碼的相關信息。

使用語法 `!analyze -show <code>`在核心模式中執行擴充功能。 將 `<code>` 佔位元替換為要分析的錯誤檢查代碼。 如果預設數字基底 （基數） 不是 16，請在值前面 `<code>` 加上 `0x`。

如果您想顯示任何可用的參數資訊，請在 `!analyze` 命令中包含停止程式碼參數。 若要顯示參數 1 值為 0x3 的 [錯誤檢查碼 0x9F：DRIVER_POWER_STATE_FAILURE](bug-check-0x9f--driver-power-state-failure) 的資訊，請使用命令 `!analyze -show 0x9F 0x3`。 下列範例示範語法和輸出：

```dbgcmd
1: kd> !analyze -show 0x9F 0x3

DRIVER_POWER_STATE_FAILURE (9f)
A driver has failed to complete a power IRP within a specific time.

Arguments:
Arg1: 0000000000000003, A device object has been blocking an Irp for too long a time
Arg2: 0000000000000000, Physical Device Object of the stack
Arg3: 0000000000000000, nt!_TRIAGE_9F_POWER on Win7 and higher, otherwise the Functional Device Object of the stack
Arg4: 0000000000000000, The blocked IRP
```

若要下載 WinDbg，請參閱 [Windows 的偵錯工具](debugger-download-tools)。 若要深入瞭解 WinDbg 開發工具，請參閱 [開始使用 Windows 偵錯工具](getting-started-with-windows-debugging)。

## 使用轉儲檔案操作

發生系統錯誤檢查時，可能會有 **錯誤檢查傾印檔** 可用。 檔案包含停止代碼發生時的記憶體內容詳細資訊。 若要瞭解失敗期間記憶體的內容，需要處理器記憶體緩存器和元件的知識。 如需詳細資訊，請參閱

- [使用 WinDbg 分析內核模式傾印檔案](analyzing-a-kernel-mode-dump-file-with-windbg)
- WinDbg 的 [！analyze](../debuggercmds/-analyze) 擴充功能
- [處理器架構 （x86 或 x64）](processor-architecture)

**即時傾印停止代碼** 不會重設作業系統。 它們允許擷取記憶體資訊，以便在作業系統可以繼續運作的異常情況下使用。 本文不會列出即時記憶體傾印停止代碼。 如需詳細資訊，請參閱 [內核實時傾印程式碼參考](kernel-live-dump-code-reference)。

## 檢閱錯誤檢查碼

下表列出錯誤檢查碼，並提供每個程式代碼詳細信息的連結。

| Code | 名稱和參考連結 |
| --- | --- |
| 0x00000001 | [**APC\_INDEX\_MISMATCH**](bug-check-0x1--apc-index-mismatch) |
| 0x00000002 | [**DEVICE\_QUEUE\_NOT\_BUSY**](bug-check-0x2--device-queue-not-busy) |
| 0x00000003 | [**INVALID\_AFFINITY\_SET**](bug-check-0x3--invalid-affinity-set) |
| 0x00000004 | [**INVALID\_DATA\_ACCESS\_TRAP**](bug-check-0x4--invalid-data-access-trap) |
| 0x00000005 | [**INVALID\_PROCESS\_ATTACH\_ATTEMPT**](bug-check-0x5--invalid-process-attach-attempt) |
| 0x00000006 | [**INVALID\_PROCESS\_DETACH\_ATTEMPT**](bug-check-0x6--invalid-process-detach-attempt) |
| 0x00000007 | [**INVALID\_SOFTWARE\_INTERRUPT**](bug-check-0x7--invalid-software-interrupt) |
| 0x00000008 | [**IRQL\_NOT\_DISPATCH\_LEVEL**](bug-check-0x8--irql-not-dispatch-level) |
| 0x00000009 | [**IRQL\_NOT\_GREATER\_OR\_EQUAL**](bug-check-0x9--irql-not-greater-or-equal) |
| 0x0000000A | [**IRQL\_NOT\_LESS\_OR\_EQUAL**](bug-check-0xa--irql-not-less-or-equal) |
| 0x0000000B | [**NO\_EXCEPTION\_HANDLING\_SUPPORT**](bug-check-0xb--no-exception-handling-support) |
| 0x0000000C | [**MAXIMUM\_WAIT\_OBJECTS\_EXCEEDED**](bug-check-0xc--maximum-wait-objects-exceeded) |
| 0x0000000D | [**MUTEX\_LEVEL\_NUMBER\_VIOLATION**](bug-check-0xd--mutex-level-number-violation) |
| 0x0000000E | [**NO\_USER\_MODE\_CONTEXT**](bug-check-0xe--no-user-mode-context) |
| 0x0000000F | [**SPIN\_LOCK\_ALREADY\_OWNED**](bug-check-0xf--spin-lock-already-owned) |
| 0x00000010 | [**SPIN\_LOCK\_NOT\_OWNED**](bug-check-0x10--spin-lock-not-owned) |
| 0x00000011 | [**THREAD\_NOT\_MUTEX\_OWNER**](bug-check-0x11--thread-not-mutex-owner) |
| 0x00000012 | [**TRAP\_CAUSE\_UNKNOWN**](bug-check-0x12--trap-cause-unknown) |
| 0x00000013 | [**EMPTY\_THREAD\_REAPER\_LIST**](bug-check-0x13--empty-thread-reaper-list) |
| 0x00000014 | [**CREATE\_DELETE\_LOCK\_NOT\_LOCKED**](bug-check-0x14--create-delete-lock-not-locked) |
| 0x00000015 | [**LAST\_CHANCE\_CALLED\_FROM\_KMODE**](bug-check-0x15--last-chance-called-from-kmode) |
| 0x00000016 | [**CID\_HANDLE\_CREATION**](bug-check-0x16--cid-handle-creation) |
| 0x00000017 | [**CID\_HANDLE\_DELETION**](bug-check-0x17--cid-handle-deletion) |
| 0x00000018 | [**REFERENCE\_BY\_POINTER**](bug-check-0x18--reference-by-pointer) |
| 0x00000019 | [**BAD\_POOL\_HEADER**](bug-check-0x19--bad-pool-header) |
| 0x0000001A | [**MEMORY\_MANAGEMENT**](bug-check-0x1a--memory-management) |
| 0x0000001B | [**PFN\_SHARE\_COUNT**](bug-check-0x1b--pfn-share-count) |
| 0x0000001C | [**PFN\_REFERENCE\_COUNT**](bug-check-0x1c--pfn-reference-count) |
| 0x0000001D | [**NO\_SPIN\_LOCK\_AVAILABLE**](bug-check-0x1d--no-spin-lock-available) |
| 0x0000001E | [**KMODE\_EXCEPTION\_NOT\_HANDLED**](bug-check-0x1e--kmode-exception-not-handled) |
| 0x0000001F | [**SHARED\_RESOURCE\_CONV\_ERROR**](bug-check-0x1f--shared-resource-conv-error) |
| 0x00000020 | [**KERNEL\_APC\_PENDING\_DURING\_EXIT**](bug-check-0x20--kernel-apc-pending-during-exit) |
| 0x00000021 | [**QUOTA\_UNDERFLOW**](bug-check-0x21--quota-underflow) |
| 0x00000022 | [**FILE\_SYSTEM**](bug-check-0x22--file-system) |
| 0x00000023 | [**FAT\_FILE\_SYSTEM**](bug-check-0x23--fat-file-system) |
| 0x00000024 | [**NTFS\_FILE\_SYSTEM**](bug-check-0x24--ntfs-file-system) |
| 0x00000025 | [**NPFS\_FILE\_SYSTEM**](bug-check-0x25--npfs-file-system) |
| 0x00000026 | [**CDFS\_FILE\_SYSTEM**](bug-check-0x26--cdfs-file-system) |
| 0x00000027 | [**RDR\_FILE\_SYSTEM**](bug-check-0x27--rdr-file-system) |
| 0x00000028 | [**CORRUPT\_ACCESS\_TOKEN**](bug-check-0x28--corrupt-access-token) |
| 0x00000029 | [**SECURITY\_SYSTEM**](bug-check-0x29--security-system) |
| 0x0000002A | [**INCONSISTENT\_IRP**](bug-check-0x2a--inconsistent-irp) |
| 0x0000002B | [**PANIC\_STACK\_SWITCH**](bug-check-0x2b--panic-stack-switch) |
| 0x0000002C | [**PORT\_DRIVER\_INTERNAL**](bug-check-0x2c--port-driver-internal) |
| 0x0000002D | [**SCSI\_DISK\_DRIVER\_INTERNAL**](bug-check-0x2d--scsi-disk-driver-internal) |
| 0x0000002E | [**DATA\_BUS\_ERROR**](bug-check-0x2e--data-bus-error) |
| 0x0000002F | [**INSTRUCTION\_BUS\_ERROR**](bug-check-0x2f--instruction-bus-error) |
| 0x00000030 | [**SET\_OF\_INVALID\_CONTEXT**](bug-check-0x30--set-of-invalid-context) |
| 0x00000031 | [**PHASE0\_INITIALIZATION\_FAILED**](bug-check-0x31--phase0-initialization-failed) |
| 0x00000032 | [**PHASE1\_INITIALIZATION\_FAILED**](bug-check-0x32--phase1-initialization-failed) |
| 0x00000033 | [**UNEXPECTED\_INITIALIZATION\_CALL**](bug-check-0x33--unexpected-initialization-call) |
| 0x00000034 | [**CACHE\_MANAGER**](bug-check-0x34--cache-manager) |
| 0x00000035 | [**NO\_MORE\_IRP\_STACK\_LOCATIONS**](bug-check-0x35--no-more-irp-stack-locations) |
| 0x00000036 | [**DEVICE\_REFERENCE\_COUNT\_NOT\_ZERO**](bug-check-0x36--device-reference-count-not-zero) |
| 0x00000037 | [**FLOPPY\_INTERNAL\_ERROR**](bug-check-0x37--floppy-internal-error) |
| 0x00000038 | [**SERIAL\_DRIVER\_INTERNAL**](bug-check-0x38--serial-driver-internal) |
| 0x00000039 | [**SYSTEM\_EXIT\_OWNED\_MUTEX**](bug-check-0x39--system-exit-owned-mutex) |
| 0x0000003A | [**SYSTEM\_UNWIND\_PREVIOUS\_USER**](bug-check-0x3a--system-unwind-previous-user) |
| 0x0000003B | [**SYSTEM\_SERVICE\_EXCEPTION**](bug-check-0x3b--system-service-exception) |
| 0x0000003C | [**INTERRUPT\_UNWIND\_ATTEMPTED**](bug-check-0x3c--interrupt-unwind-attempted) |
| 0x0000003D | [**INTERRUPT\_EXCEPTION\_NOT\_HANDLED**](bug-check-0x3d--interrupt-exception-not-handled) |
| 0x0000003E | [**MULTIPROCESSOR\_CONFIGURATION\_NOT\_SUPPORTED**](bug-check-0x3e--multiprocessor-configuration-not-supported) |
| 0x0000003F | [**NO\_MORE\_SYSTEM\_PTES**](bug-check-0x3f--no-more-system-ptes) |
| 0x00000040 | [**TARGET\_MDL\_TOO\_SMALL**](bug-check-0x40--target-mdl-too-small) |
| 0x00000041 | [**MUST\_SUCCEED\_POOL\_EMPTY**](bug-check-0x41--must-succeed-pool-empty) |
| 0x00000042 | [**ATDISK\_DRIVER\_INTERNAL**](bug-check-0x42--atdisk-driver-internal) |
| 0x00000043 | [**NO\_SUCH\_PARTITION**](bug-check-0x43--no-such-partition) |
| 0x00000044 | [**MULTIPLE\_IRP\_COMPLETE\_REQUESTS**](bug-check-0x44--multiple-irp-complete-requests) |
| 0x00000045 | [**INSUFFICIENT\_SYSTEM\_MAP\_REGS**](bug-check-0x45--insufficient-system-map-regs) |
| 0x00000046 | [**DEREF\_UNKNOWN\_LOGON\_SESSION**](bug-check-0x46--deref-unknown-logon-session) |
| 0x00000047 | [**REF\_UNKNOWN\_LOGON\_SESSION**](bug-check-0x47--ref-unknown-logon-session) |
| 0x00000048 | [**CANCEL\_STATE\_IN\_COMPLETED\_IRP**](bug-check-0x48--cancel-state-in-completed-irp) |
| 0x00000049 | [**PAGE\_FAULT\_WITH\_INTERRUPTS\_OFF**](bug-check-0x49--page-fault-with-interrupts-off) |
| 0x0000004A | [**IRQL\_GT\_ZERO\_AT\_SYSTEM\_SERVICE**](bug-check-0x4a--irql-gt-zero-at-system-service) |
| 0x0000004B | [**STREAMS\_INTERNAL\_ERROR**](bug-check-0x4b--streams-internal-error) |
| 0x0000004C | [**FATAL\_UNHANDLED\_HARD\_ERROR**](bug-check-0x4c--fatal-unhandled-hard-error) |
| 0x0000004D | [**NO\_PAGES\_AVAILABLE**](bug-check-0x4d--no-pages-available) |
| 0x0000004E | [**PFN\_LIST\_CORRUPT**](bug-check-0x4e--pfn-list-corrupt) |
| 0x0000004F | [**NDIS\_INTERNAL\_ERROR**](bug-check-0x4f--ndis-internal-error) |
| 0x00000050 | [**PAGE\_FAULT\_IN\_NONPAGED\_AREA**](bug-check-0x50--page-fault-in-nonpaged-area) |
| 0x00000051 | [**REGISTRY\_ERROR**](bug-check-0x51--registry-error) |
| 0x00000052 | [**MAILSLOT\_FILE\_SYSTEM**](bug-check-0x52--mailslot-file-system) |
| 0x00000053 | [**NO\_BOOT\_DEVICE**](bug-check-0x53--no-boot-device) |
| 0x00000054 | [**LM\_SERVER\_INTERNAL\_ERROR**](bug-check-0x54--lm-server-internal-error) |
| 0x00000055 | [**DATA\_COHERENCY\_EXCEPTION**](bug-check-0x55--data-coherency-exception) |
| 0x00000056 | [**INSTRUCTION\_COHERENCY\_EXCEPTION**](bug-check-0x56--instruction-coherency-exception) |
| 0x00000057 | [**XNS\_INTERNAL\_ERROR**](bug-check-0x57--xns-internal-error) |
| 0x00000058 | [**FTDISK\_INTERNAL\_ERROR**](bug-check-0x58--ftdisk-internal-error) |
| 0x00000059 | [**PINBALL\_FILE\_SYSTEM**](bug-check-0x59--pinball-file-system) |
| 0x0000005A | [**CRITICAL\_SERVICE\_FAILED**](bug-check-0x5a--critical-service-failed) |
| 0x0000005B | [**SET\_ENV\_VAR\_FAILED**](bug-check-0x5b--set-env-var-failed) |
| 0x0000005C | [**HAL\_INITIALIZATION\_FAILED**](bug-check-0x5c--hal-initialization-failed) |
| 0x0000005D | [**UNSUPPORTED\_PROCESSOR**](bug-check-0x5d--unsupported-processor) |
| 0x0000005E | [**OBJECT\_INITIALIZATION\_FAILED**](bug-check-0x5e--object-initialization-failed) |
| 0x0000005F | [**SECURITY\_INITIALIZATION\_FAILED**](bug-check-0x5f--security-initialization-failed) |
| 0x00000060 | [**PROCESS\_INITIALIZATION\_FAILED**](bug-check-0x60--process-initialization-failed) |
| 0x00000061 | [**HAL1\_INITIALIZATION\_FAILED**](bug-check-0x61--hal1-initialization-failed) |
| 0x00000062 | [**OBJECT1\_INITIALIZATION\_FAILED**](bug-check-0x62--object1-initialization-failed) |
| 0x00000063 | [**SECURITY1\_INITIALIZATION\_FAILED**](bug-check-0x63--security1-initialization-failed) |
| 0x00000064 | [**SYMBOLIC\_INITIALIZATION\_FAILED**](bug-check-0x64--symbolic-initialization-failed) |
| 0x00000065 | [**MEMORY1\_INITIALIZATION\_FAILED**](bug-check-0x65--memory1-initialization-failed) |
| 0x00000066 | [**CACHE\_INITIALIZATION\_FAILED**](bug-check-0x66--cache-initialization-failed) |
| 0x00000067 | [**CONFIG\_INITIALIZATION\_FAILED**](bug-check-0x67--config-initialization-failed) |
| 0x00000068 | [**FILE\_INITIALIZATION\_FAILED**](bug-check-0x68--file-initialization-failed) |
| 0x00000069 | [**IO1\_INITIALIZATION\_FAILED**](bug-check-0x69--io1-initialization-failed) |
| 0x0000006A | [**LPC\_INITIALIZATION\_FAILED**](bug-check-0x6a--lpc-initialization-failed) |
| 0x0000006B | [**PROCESS1\_INITIALIZATION\_FAILED**](bug-check-0x6b--process1-initialization-failed) |
| 0x0000006C | [**REFMON\_INITIALIZATION\_FAILED**](bug-check-0x6c--refmon-initialization-failed) |
| 0x0000006D | [**SESSION1\_INITIALIZATION\_FAILED**](bug-check-0x6d--session1-initialization-failed) |
| 0x0000006E | [**SESSION2\_INITIALIZATION\_FAILED**](bug-check-0x6e--session2-initialization-failed) |
| 0x0000006F | [**SESSION3\_INITIALIZATION\_FAILED**](bug-check-0x6f--session3-initialization-failed) |
| 0x00000070 | [**SESSION4\_INITIALIZATION\_FAILED**](bug-check-0x70--session4-initialization-failed) |
| 0x00000071 | [**SESSION5\_INITIALIZATION\_FAILED**](bug-check-0x71--session5-initialization-failed) |
| 0x00000072 | [**ASSIGN\_DRIVE\_LETTERS\_FAILED**](bug-check-0x72--assign-drive-letters-failed) |
| 0x00000073 | [**CONFIG\_LIST\_FAILED**](bug-check-0x73--config-list-failed) |
| 0x00000074 | [**BAD\_SYSTEM\_CONFIG\_INFO**](bug-check-0x74--bad-system-config-info) |
| 0x00000075 | [**CANNOT\_WRITE\_CONFIGURATION**](bug-check-0x75--cannot-write-configuration) |
| 0x00000076 | [**PROCESS\_HAS\_LOCKED\_PAGES**](bug-check-0x76--process-has-locked-pages) |
| 0x00000077 | [**KERNEL\_STACK\_INPAGE\_ERROR**](bug-check-0x77--kernel-stack-inpage-error) |
| 0x00000078 | [**PHASE0\_EXCEPTION**](bug-check-0x78--phase0-exception) |
| 0x00000079 | [**MISMATCHED\_HAL**](bug-check-0x79--mismatched-hal) |
| 0x0000007A | [**KERNEL\_DATA\_INPAGE\_ERROR**](bug-check-0x7a--kernel-data-inpage-error) |
| 0x0000007B | [**INACCESSIBLE\_BOOT\_DEVICE**](bug-check-0x7b--inaccessible-boot-device) |
| 0x0000007C | [**BUGCODE\_NDIS\_DRIVER**](bug-check-0x7c--bugcode-ndis-driver) |
| 0x0000007D | [**INSTALL\_MORE\_MEMORY**](bug-check-0x7d--install-more-memory) |
| 0x0000007E | [**SYSTEM\_THREAD\_EXCEPTION\_NOT\_HANDLED**](bug-check-0x7e--system-thread-exception-not-handled) |
| 0x0000007F | [**UNEXPECTED\_KERNEL\_MODE\_TRAP**](bug-check-0x7f--unexpected-kernel-mode-trap) |
| 0x00000080 | [**NMI\_HARDWARE\_FAILURE**](bug-check-0x80--nmi-hardware-failure) |
| 0x00000081 | [**SPIN\_LOCK\_INIT\_FAILURE**](bug-check-0x81--spin-lock-init-failure) |
| 0x00000082 | [**DFS\_FILE\_SYSTEM**](bug-check-0x82--dfs-file-system) |
| 0x00000085 | [**SETUP\_FAILURE**](bug-check-0x85--setup-failure) |
| 0x0000008B | [**MBR\_CHECKSUM\_MISMATCH**](bug-check-0x8b--mbr-checksum-mismatch) |
| 0x0000008E | [**KERNEL\_MODE\_EXCEPTION\_NOT\_HANDLED**](bug-check-0x8e--kernel-mode-exception-not-handled) |
| 0x0000008F | [**PP0\_INITIALIZATION\_FAILED**](bug-check-0x8f--pp0-initialization-failed) |
| 0x00000090 | [**PP1\_INITIALIZATION\_FAILED**](bug-check-0x90--pp1-initialization-failed) |
| 0x00000092 | [**UP\_DRIVER\_ON\_MP\_SYSTEM**](bug-check-0x92--up-driver-on-mp-system) |
| 0x00000093 | [**INVALID\_KERNEL\_HANDLE**](bug-check-0x93--invalid-kernel-handle) |
| 0x00000094 | [**KERNEL\_STACK\_LOCKED\_AT\_EXIT**](bug-check-0x94--kernel-stack-locked-at-exit) |
| 0x00000096 | [**INVALID\_WORK\_QUEUE\_ITEM**](bug-check-0x96--invalid-work-queue-item) |
| 0x00000097 | [**BOUND\_IMAGE\_UNSUPPORTED**](bug-check-0x97--bound-image-unsupported) |
| 0x00000098 | [**END\_OF\_NT\_EVALUATION\_PERIOD**](bug-check-0x98--end-of-nt-evaluation-period) |
| 0x00000099 | [**INVALID\_REGION\_OR\_SEGMENT**](bug-check-0x99--invalid-region-or-segment) |
| 0x0000009A | [**SYSTEM\_LICENSE\_VIOLATION**](bug-check-0x9a--system-license-violation) |
| 0x0000009B | [**UDFS\_FILE\_SYSTEM**](bug-check-0x9b--udfs-file-system) |
| 0x0000009C | [**MACHINE\_CHECK\_EXCEPTION**](bug-check-0x9c--machine-check-exception) |
| 0x0000009E | [**USER\_MODE\_HEALTH\_MONITOR**](bug-check-0x9e--user-mode-health-monitor) |
| 0x0000009F | [**DRIVER\_POWER\_STATE\_FAILURE**](bug-check-0x9f--driver-power-state-failure) |
| 0x000000A0 | [**INTERNAL\_POWER\_ERROR**](bug-check-0xa0--internal-power-error) |
| 0x000000A1 | [**PCI\_BUS\_DRIVER\_INTERNAL**](bug-check-0xa1--pci-bus-driver-internal) |
| 0x000000A2 | [**MEMORY\_IMAGE\_CORRUPT**](bug-check-0xa2--memory-image-corrupt) |
| 0x000000A3 | [**ACPI\_DRIVER\_INTERNAL**](bug-check-0xa3--acpi-driver-internal) |
| 0x000000A4 | [**CNSS\_FILE\_SYSTEM\_FILTER**](bug-check-0xa4--cnss-file-system-filter) |
| 0x000000A5 | [**ACPI\_BIOS\_ERROR**](bug-check-0xa5--acpi-bios-error) |
| 0x000000A7 | [**BAD\_EXHANDLE**](bug-check-0xa7--bad-exhandle) |
| 0x000000AC | [**HAL\_MEMORY\_ALLOCATION**](bug-check-0xac--hal-memory-allocation) |
| 0x000000AD | [**VIDEO\_DRIVER\_DEBUG\_REPORT\_REQUEST**](bug-check-0xad--video-driver-debug-report-request) |
| 0x000000B1 | [**BGI\_DETECTED\_VIOLATION**](bug-check-0xb1--bgi-detected-violation) |
| 0x000000B4 | [**VIDEO\_DRIVER\_INIT\_FAILURE**](bug-check-0xb4--video-driver-init-failure) |
| 0x000000B8 | [**ATTEMPTED\_SWITCH\_FROM\_DPC**](bug-check-0xb8--attempted-switch-from-dpc) |
| 0x000000B9 | [**CHIPSET\_DETECTED\_ERROR**](bug-check-0xb9--chipset-detected-error) |
| 0x000000BA | [**SESSION\_HAS\_VALID\_VIEWS\_ON\_EXIT**](bug-check-0xba--session-has-valid-views-on-exit) |
| 0x000000BB | [**NETWORK\_BOOT\_INITIALIZATION\_FAILED**](bug-check-0xbb--network-boot-initialization-failed) |
| 0x000000BC | [**NETWORK\_BOOT\_DUPLICATE\_ADDRESS**](bug-check-0xbc--network-boot-duplicate-address) |
| 0x000000BD | [**INVALID\_HIBERNATED\_STATE**](bug-check-0xbd--invalid-hibernated-state) |
| 0x000000BE | [**ATTEMPTED\_WRITE\_TO\_READONLY\_MEMORY**](bug-check-0xbe--attempted-write-to-readonly-memory) |
| 0x000000BF | [**MUTEX\_ALREADY\_OWNED**](bug-check-0xbf--mutex-already-owned) |
| 0x000000C1 | [**SPECIAL\_POOL\_DETECTED\_MEMORY\_CORRUPTION**](bug-check-0xc1--special-pool-detected-memory-corruption) |
| 0x000000C2 | [**BAD\_POOL\_CALLER**](bug-check-0xc2--bad-pool-caller) |
| 0x000000C4 | [**DRIVER\_VERIFIER\_DETECTED\_VIOLATION**](bug-check-0xc4--driver-verifier-detected-violation) |
| 0x000000C5 | [**DRIVER\_CORRUPTED\_EXPOOL**](bug-check-0xc5--driver-corrupted-expool) |
| 0x000000C6 | [**DRIVER\_CAUGHT\_MODIFYING\_FREED\_POOL**](bug-check-0xc6--driver-caught-modifying-freed-pool) |
| 0x000000C7 | [**TIMER\_OR\_DPC\_INVALID**](bug-check-0xc7--timer-or-dpc-invalid) |
| 0x000000C8 | [**IRQL\_UNEXPECTED\_VALUE**](bug-check-0xc8--irql-unexpected-value) |
| 0x000000C9 | [**DRIVER\_VERIFIER\_IOMANAGER\_VIOLATION**](bug-check-0xc9--driver-verifier-iomanager-violation) |
| 0x000000CA | [**PNP\_DETECTED\_FATAL\_ERROR**](bug-check-0xca--pnp-detected-fatal-error) |
| 0x000000CB | [**DRIVER\_LEFT\_LOCKED\_PAGES\_IN\_PROCESS**](bug-check-0xcb--driver-left-locked-pages-in-process) |
| 0x000000CC | [**PAGE\_FAULT\_IN\_FREED\_SPECIAL\_POOL**](bug-check-0xcc--page-fault-in-freed-special-pool) |
| 0x000000CD | [**PAGE\_FAULT\_BEYOND\_END\_OF\_ALLOCATION**](bug-check-0xcd--page-fault-beyond-end-of-allocation) |
| 0x000000CE | [**DRIVER\_UNLOADED\_WITHOUT\_CANCELLING\_PENDING\_OPERATIONS**](bug-check-0xce--driver-unloaded-without-cancelling-pending-operations) |
| 0x000000CF | [**TERMINAL\_SERVER\_DRIVER\_MADE\_INCORRECT\_MEMORY\_REFERENCE**](bug-check-0xcf--terminal-server-driver-made-incorrect-memory-reference) |
| 0x000000D0 | [**DRIVER\_CORRUPTED\_MMPOOL**](bug-check-0xd0--driver-corrupted-mmpool) |
| 0x000000D1 | [**DRIVER\_IRQL\_NOT\_LESS\_OR\_EQUAL**](bug-check-0xd1--driver-irql-not-less-or-equal) |
| 0x000000D2 | [**BUGCODE\_ID\_DRIVER**](bug-check-0xd2--bugcode-id-driver) |
| 0x000000D3 | [**DRIVER\_PORTION\_MUST\_BE\_NONPAGED**](bug-check-0xd3--driver-portion-must-be-nonpaged) |
| 0x000000D4 | [**SYSTEM\_SCAN\_AT\_RAISED\_IRQL\_CAUGHT\_IMPROPER\_DRIVER\_UNLOAD**](bug-check-0xd4--system-scan-at-raised-irql-caught-improper-driver-unlo) |
| 0x000000D5 | [**DRIVER\_PAGE\_FAULT\_IN\_FREED\_SPECIAL\_POOL**](bug-check-0xd5--driver-page-fault-in-freed-special-pool) |
| 0x000000D6 | [**DRIVER\_PAGE\_FAULT\_BEYOND\_END\_OF\_ALLOCATION**](bug-check-0xd6--driver-page-fault-beyond-end-of-allocation) |
| 0x000000D7 | [**DRIVER\_UNMAPPING\_INVALID\_VIEW**](bug-check-0xd7--driver-unmapping-invalid-view) |
| 0x000000D8 | [**DRIVER\_USED\_EXCESSIVE\_PTES**](bug-check-0xd8--driver-used-excessive-ptes) |
| 0x000000D9 | [**LOCKED\_PAGES\_TRACKER\_CORRUPTION**](bug-check-0xd9--locked-pages-tracker-corruption) |
| 0x000000DA | [**SYSTEM\_PTE\_MISUSE**](bug-check-0xda--system-pte-misuse) |
| 0x000000DB | [**DRIVER\_CORRUPTED\_SYSPTES**](bug-check-0xdb--driver-corrupted-sysptes) |
| 0x000000DC | [**DRIVER\_INVALID\_STACK\_ACCESS**](bug-check-0xdc--driver-invalid-stack-access) |
| 0x000000DE | [**POOL\_CORRUPTION\_IN\_FILE\_AREA**](bug-check-0xde--pool-corruption-in-file-area) |
| 0x000000DF | I[**MPERSONATING\_WORKER\_THREAD**](bug-check-0xdf--impersonating-worker-thread) |
| 0x000000E0 | [**ACPI\_BIOS\_FATAL\_ERROR**](bug-check-0xe0--acpi-bios-fatal-error) |
| 0x000000E1 | [**WORKER\_THREAD\_RETURNED\_AT\_BAD\_IRQL**](bug-check-0xe1--worker-thread-returned-at-bad-irql) |
| 0x000000E2 | [**MANUALLY\_INITIATED\_CRASH**](bug-check-0xe2--manually-initiated-crash) |
| 0x000000E3 | [**RESOURCE\_NOT\_OWNED**](bug-check-0xe3--resource-not-owned) |
| 0x000000E4 | [**WORKER\_INVALID**](bug-check-0xe4--worker-invalid) |
| 0x000000E6 | [**DRIVER\_VERIFIER\_DMA\_VIOLATION**](bug-check-0xe6--driver-verifier-dma-violation) |
| 0x000000E7 | [**INVALID\_FLOATING\_POINT\_STATE**](bug-check-0xe7--invalid-floating-point-state) |
| 0x000000E8 | [**INVALID\_CANCEL\_OF\_FILE\_OPEN**](bug-check-0xe8--invalid-cancel-of-file-open) |
| 0x000000E9 | [**ACTIVE\_EX\_WORKER\_THREAD\_TERMINATION**](bug-check-0xe9--active-ex-worker-thread-termination) |
| 0x000000EA | [**THREAD\_STUCK\_IN\_DEVICE\_DRIVER**](bug-check-0xea--thread-stuck-in-device-driver) |
| 0x000000EB | [**DIRTY\_MAPPED\_PAGES\_CONGESTION**](bug-check-0xeb--dirty-mapped-pages-congestion) |
| 0x000000EC | [**SESSION\_HAS\_VALID\_SPECIAL\_POOL\_ON\_EXIT**](bug-check-0xec--session-has-valid-special-pool-on-exit) |
| 0x000000ED | [**UNMOUNTABLE\_BOOT\_VOLUME**](bug-check-0xed--unmountable-boot-volume) |
| 0x000000EF | [**CRITICAL\_PROCESS\_DIED**](bug-check-0xef--critical-process-died) |
| 0x000000F0 | [**STORAGE\_MINIPORT\_ERROR**](bug-check-0xf0--storage-miniport-error) |
| 0x000000F1 | [**SCSI\_VERIFIER\_DETECTED\_VIOLATION**](bug-check-0xf1--scsi-verifier-detected-violation) |
| 0x000000F2 | [**HARDWARE\_INTERRUPT\_STORM**](bug-check-0xf2--hardware-interrupt-storm) |
| 0x000000F3 | [**DISORDERLY\_SHUTDOWN**](bug-check-0xf3--disorderly-shutdown) |
| 0x000000F4 | [**CRITICAL\_OBJECT\_TERMINATION**](bug-check-0xf4--critical-object-termination) |
| 0x000000F5 | [**FLTMGR\_FILE\_SYSTEM**](bug-check-0xf5--fltmgr-file-system) |
| 0x000000F6 | [**PCI\_VERIFIER\_DETECTED\_VIOLATION**](bug-check-0xf6--pci-verifier-detected-violation) |
| 0x000000F7 | [**DRIVER\_OVERRAN\_STACK\_BUFFER**](bug-check-0xf7--driver-overran-stack-buffer) |
| 0x000000F8 | [**RAMDISK\_BOOT\_INITIALIZATION\_FAILED**](bug-check-0xf8--ramdisk-boot-initialization-failed) |
| 0x000000F9 | [**DRIVER\_RETURNED\_STATUS\_REPARSE\_FOR\_VOLUME\_OPEN**](bug-check-0xf9--driver-returned-status-reparse-for-volume-open) |
| 0x000000FA | [**HTTP\_DRIVER\_CORRUPTED**](bug-check-0xfa---http-driver-corrupted) |
| 0x000000FC | [**ATTEMPTED\_EXECUTE\_OF\_NOEXECUTE\_MEMORY**](bug-check-0xfc---attempted-execute-of-noexecute-memory) |
| 0x000000FD | [**DIRTY\_NOWRITE\_PAGES\_CONGESTION**](bug-check-0xfd---dirty-nowrite-pages-congestion) |
| 0x000000FE | [**BUGCODE\_USB\_DRIVER**](bug-check-0xfe--bugcode-usb-driver) |
| 0x000000FF | [**RESERVE\_QUEUE\_OVERFLOW**](bug-check-0xff---reserve-queue-overflow) |
| 0x00000100 | [**LOADER\_BLOCK\_MISMATCH**](bug-check-0x100---loader-block-mismatch) |
| 0x00000101 | [**CLOCK\_WATCHDOG\_TIMEOUT**](bug-check-0x101---clock-watchdog-timeout) |
| 0x00000102 | [**DPC\_WATCHDOG\_TIMEOUT**](bug-check-0x102--dpc-watchdog-timeout) |
| 0x00000103 | [**MUP\_FILE\_SYSTEM**](bug-check-0x103---mup-file-system) |
| 0x00000104 | [**AGP\_INVALID\_ACCESS**](bug-check-0x104---agp-invalid-access) |
| 0x00000105 | [**AGP\_GART\_CORRUPTION**](bug-check-0x105---agp-gart-corruption) |
| 0x00000106 | [**AGP\_ILLEGALLY\_REPROGRAMMED**](bug-check-0x106---agp-illegally-reprogrammed) |
| 0x00000108 | [**THIRD\_PARTY\_FILE\_SYSTEM\_FAILURE**](bug-check-0x108--third-party-file-system-failure) |
| 0x00000109 | [**CRITICAL\_STRUCTURE\_CORRUPTION**](bug-check-0x109---critical-structure-corruption) |
| 0x0000010A | [**APP\_TAGGING\_INITIALIZATION\_FAILED**](bug-check-0x10a---app-tagging-initialization-failed) |
| 0x0000010C | [**FSRTL\_EXTRA\_CREATE\_PARAMETER\_VIOLATION**](bug-check-0x10c---fsrtl-extra-create-parameter-violation) |
| 0x0000010D | [**WDF\_VIOLATION**](bug-check-0x10d---wdf-violation) |
| 0x0000010E | [**VIDEO\_MEMORY\_MANAGEMENT\_INTERNAL**](bug-check-0x10e---video-memory-management-internal) |
| 0x0000010F | [**RESOURCE\_MANAGER\_EXCEPTION\_NOT\_HANDLED**](bug-check-0x10f---resource-manager-exception-not-handled) |
| 0x00000111 | [**RECURSIVE\_NMI**](bug-check-0x111---recursive-nmi) |
| 0x00000112 | [**MSRPC\_STATE\_VIOLATION**](bug-check-0x112---msrpc-state-violation) |
| 0x00000113 | [**VIDEO\_DXGKRNL\_FATAL\_ERROR**](bug-check-0x113---video-dxgkrnl-fatal-error) |
| 0x00000114 | [**VIDEO\_SHADOW\_DRIVER\_FATAL\_ERROR**](bug-check-0x114---video-shadow-driver-fatal-error) |
| 0x00000115 | [**AGP\_INTERNAL**](bug-check-0x115---agp-internal) |
| 0x00000116 | [**VIDEO\_TDR\_FAILURE**](bug-check-0x116---video-tdr-failure) |
| 0x00000117 | [**VIDEO\_TDR\_TIMEOUT\_DETECTED**](bug-check-0x117---video-tdr-timeout-detected) |
| 0x00000119 | [**VIDEO\_SCHEDULER\_INTERNAL\_ERROR**](bug-check-0x119---video-scheduler-internal-error) |
| 0x0000011A | [**EM\_INITIALIZATION\_FAILURE**](bug-check-0x11a---em-initialization-failure) |
| 0x0000011B | [**DRIVER\_RETURNED\_HOLDING\_CANCEL\_LOCK**](bug-check-0x11b---driver-returned-holding-cancel-lock) |
| 0x0000011C | [**ATTEMPTED\_WRITE\_TO\_CM\_PROTECTED\_STORAGE**](bug-check-0x11c--attempted-write-to-cm-protected-storage) |
| 0x0000011D | [**EVENT\_TRACING\_FATAL\_ERROR**](bug-check-0x11d---event-tracing-fatal-error) |
| 0x0000011E | [**TOO\_MANY\_RECURSIVE\_FAULTS**](bug-check-0x11e--too-many-recursive-faults) |
| 0x0000011F | [**INVALID\_DRIVER\_HANDLE**](bug-check-0x11f--invalid-driver-handle) |
| 0x00000120 | [**BITLOCKER\_FATAL\_ERROR**](bug-check-0x120--bitlocker-fatal-error-) |
| 0x00000121 | [**DRIVER\_VIOLATION**](bug-check-0x121---driver-violation) |
| 0x00000122 | [**WHEA\_INTERNAL\_ERROR**](bug-check-0x122---whea-internal-error) |
| 0x00000123 | [**CRYPTO\_SELF\_TEST\_FAILURE**](bug-check-0x123--crypto-self-test-failure-) |
| 0x00000124 | [**WHEA\_UNCORRECTABLE\_ERROR**](bug-check-0x124---whea-uncorrectable-error) |
| 0x00000125 | [**NMR\_INVALID\_STATE**](bug-check-0x125--nmr-invalid-state) |
| 0x00000126 | [**NETIO\_INVALID\_POOL\_CALLER**](bug-check-0x126--netio-invalid-pool-caller) |
| 0x00000127 | [**PAGE\_NOT\_ZERO**](bug-check-0x127---page-not-zero) |
| 0x00000128 | [**WORKER\_THREAD\_RETURNED\_WITH\_BAD\_IO\_PRIORITY**](bug-check-0x128--worker-thread-returned-with-bad-io-priority) |
| 0x00000129 | [**WORKER\_THREAD\_RETURNED\_WITH\_BAD\_PAGING\_IO\_PRIORITY**](bug-check-0x129--worker-thread-returned-with-bad-paging-io-priority) |
| 0x0000012A | [**MUI\_NO\_VALID\_SYSTEM\_LANGUAGE**](bug-check-0x12a--mui-no-valid-system-language) |
| 0x0000012B | [**FAULTY\_HARDWARE\_CORRUPTED\_PAGE**](bug-check-0x12b---faulty-hardware-corrupted-page) |
| 0x0000012C | [**EXFAT\_FILE\_SYSTEM**](bug-check-0x12c---exfat-file-system) |
| 0x0000012D | [**VOLSNAP\_OVERLAPPED\_TABLE\_ACCESS**](bug-check-0x12d--volsnap-overlapped-table-access) |
| 0x0000012E | [**INVALID\_MDL\_RANGE**](bug-check-0x12e--invalid-mdl-range) |
| 0x0000012F | [**VHD\_BOOT\_INITIALIZATION\_FAILED**](bug-check-0x12f--vhd-boot-initialization-failed) |
| 0x00000130 | [**DYNAMIC\_ADD\_PROCESSOR\_MISMATCH**](bug-check-0x130--dynamic-add-processor-mismatch) |
| 0x00000131 | [**INVALID\_EXTENDED\_PROCESSOR\_STATE**](bug-check-0x131--invalid-extended-processor-state) |
| 0x00000132 | [**RESOURCE\_OWNER\_POINTER\_INVALID**](bug-check-0x132--resource-owner-pointer-invalid) |
| 0x00000133 | [**DPC\_WATCHDOG\_VIOLATION**](bug-check-0x133-dpc-watchdog-violation) |
| 0x00000134 | [**DRIVE\_EXTENDER**](bug-check-0x134--drive-extender) |
| 0x00000135 | [**REGISTRY\_FILTER\_DRIVER\_EXCEPTION**](bug-check-0x135--registry-filter-driver-exception) |
| 0x00000136 | [**VHD\_BOOT\_HOST\_VOLUME\_NOT\_ENOUGH\_SPACE**](bug-check-0x136--vhd-boot-host-volume-not-enough-space) |
| 0x00000137 | [**WIN32K\_HANDLE\_MANAGER**](bug-check-0x137--win32k-handle-manager) |
| 0x00000138 | [**GPIO\_CONTROLLER\_DRIVER\_ERROR**](bug-check-0x138-gpio-controller-driver-error) |
| 0x00000139 | [**KERNEL\_SECURITY\_CHECK\_FAILURE**](bug-check-0x139--kernel-security-check-failure) |
| 0x0000013A | [**KERNEL\_MODE\_HEAP\_CORRUPTION**](bug-check-0x13a--kernel-mode-heap-corruption) |
| 0x0000013B | [**PASSIVE\_INTERRUPT\_ERROR**](bug-check-0x13b--passive-interrupt-error) |
| 0x0000013C | [**INVALID\_IO\_BOOST\_STATE**](bug-check-0x13c--invalid-io-boost-state) |
| 0x0000013D | [**CRITICAL\_INITIALIZATION\_FAILURE**](bug-check-0x13d--critical-initialization-failure) |
| 0x00000140 | [**STORAGE\_DEVICE\_ABNORMALITY\_DETECTED**](bug-check-0x140--storage-device-abnormality-detected) |
| 0x00000143 | [**PROCESSOR\_DRIVER\_INTERNAL**](bug-check-0x143--processor-driver-internal) |
| 0x00000144 | [**BUGCODE\_USB3\_DRIVER**](bug-check-0x144--bugcode-usb3-driver) |
| 0x00000145 | [**SECURE\_BOOT\_VIOLATION**](bug-check-0x145--secure-boot-violation-) |
| 0x00000147 | [**ABNORMAL\_RESET\_DETECTED**](bug-check-0x147--abnormal-reset-detected) |
| 0x00000149 | [**REFS\_FILE\_SYSTEM**](bug-check-0x149--refs-file-system) |
| 0x0000014A | [**KERNEL\_WMI\_INTERNAL**](bug-check-0x14a--kernel-wmi-internal) |
| 0x0000014B | [**SOC\_SUBSYSTEM\_FAILURE**](bug-check-0x14b--soc-subsystem-failure) |
| 0x0000014C | [**FATAL\_ABNORMAL\_RESET\_ERROR**](bug-check-0x14c--fatal-abnormal-reset-error) |
| 0x0000014D | [**EXCEPTION\_SCOPE\_INVALID**](bug-check-0x14d--exception-scope-invalid) |
| 0x0000014E | [**SOC\_CRITICAL\_DEVICE\_REMOVED**](bug-check-0x14e--soc-critical-device-removed) |
| 0x0000014F | [**PDC\_WATCHDOG\_TIMEOUT**](bug-check-0x14f--pdc-watchdog-timeout) |
| 0x00000150 | [**TCPIP\_AOAC\_NIC\_ACTIVE\_REFERENCE\_LEAK**](bug-check-0x150--tcpip-aoac-nic-active-reference-leak) |
| 0x00000151 | [**UNSUPPORTED\_INSTRUCTION\_MODE**](bug-check-0x151--unsupported-instruction-mode) |
| 0x00000152 | [**INVALID\_PUSH\_LOCK\_FLAGS**](bug-check-0x152--invalid-push-lock-flags) |
| 0x00000153 | [**KERNEL\_LOCK\_ENTRY\_LEAKED\_ON\_THREAD\_TERMINATION**](bug-check-0x153--kernel-lock-entry-leaked-on-thread-termination) |
| 0x00000154 | [**UNEXPECTED\_STORE\_EXCEPTION**](bug-check-0x154--unexpected-store-exception) |
| 0x00000155 | [**OS\_DATA\_TAMPERING**](bug-check-0x155--os-data-tampering) |
| 0x00000157 | [**KERNEL\_THREAD\_PRIORITY\_FLOOR\_VIOLATION**](bug-check-0x157--kernel-thread-priority-floor-violation) |
| 0x00000158 | [**ILLEGAL\_IOMMU\_PAGE\_FAULT**](bug-check-0x158--illegal-iommu-page-fault) |
| 0x00000159 | [**HAL\_ILLEGAL\_IOMMU\_PAGE\_FAULT**](bug-check-0x159--hal-illegal-iommu-page-fault) |
| 0x0000015A | [**SDBUS\_INTERNAL\_ERROR**](bug-check-0x15a--sdbus-internal-error) |
| 0x0000015B | [**WORKER\_THREAD\_RETURNED\_WITH\_SYSTEM\_PAGE\_PRIORITY\_ACTIVE**](bug-check-0x15b--worker-thread-returned-with-system-page-priority-active) |
| 0x00000160 | [**WIN32K\_ATOMIC\_CHECK\_FAILURE**](bug-check-0x160--win32k-atomic-check-failure) |
| 0x00000162 | [**KERNEL\_AUTO\_BOOST\_INVALID\_LOCK\_RELEASE**](bug-check-0x162--kernel-auto-boost-invalid-lock-release) |
| 0x00000163 | [**WORKER\_THREAD\_TEST\_CONDITION**](bug-check-0x163--worker-thread-test-condition) |
| 0x00000164 | [**WIN32K\_CRITICAL\_FAILURE**](bug-check-0x164--win32k-critical-failure) |
| 0x0000016C | [**INVALID\_RUNDOWN\_PROTECTION\_FLAGS**](bug-check-0x16c--invalid-rundown-protection-flags) |
| 0x0000016D | [**INVALID\_SLOT\_ALLOCATOR\_FLAGS**](bug-check-0x16d--invalid-slot-allocator-flags) |
| 0x0000016E | [**ERESOURCE\_INVALID\_RELEASE**](bug-check-0x16e--eresource-invalid-release) |
| 0x00000170 | [**CLUSTER\_CSV\_CLUSSVC\_DISCONNECT\_WATCHDOG**](bug-check-0x170--cluster-csv-clussvc-disconnect-watchdog) |
| 0x00000171 | [**CRYPTO\_LIBRARY\_INTERNAL\_ERROR**](bug-check-0x171--crypto-library-internal-error) |
| 0x00000173 | [**COREMSGCALL\_INTERNAL\_ERROR**](bug-check-0x173--coremsgcall-internal-error) |
| 0x00000174 | [**COREMSG\_INTERNAL\_ERROR**](bug-check-0x174--coremsg-internal-error) |
| 0x00000178 | [**ELAM\_DRIVER\_DETECTED\_FATAL\_ERROR**](bug-check-0x178--elam-driver-detected-fatal-error) |
| 0x0000017B | [**PROFILER\_CONFIGURATION\_ILLEGAL**](bug-check-0x17b--profiler-configuration-illegal) |
| 0x0000017E | [**MICROCODE\_REVISION\_MISMATCH**](bug-check-0x17e--microcode-revision-mismatch) |
| 0x00000187 | [**VIDEO\_DWMINIT\_TIMEOUT\_FALLBACK\_BDD**](bug-check-0x187--video-dwminit-timeout-fallback-bdd) |
| 0x00000189 | [**BAD\_OBJECT\_HEADER**](bug-check-0x189--bad-object-header) |
| 0x0000018B | [**SECURE\_KERNEL\_ERROR**](bug-check-0x18b--secure-kernel-error) |
| 0x0000018C | [**HYPERGUARD\_VIOLATION**](bug-check-0x18c--hyperguard-violation) |
| 0x0000018D | [**SECURE\_FAULT\_UNHANDLED**](bug-check-0x18d--secure-fault-unhandled) |
| 0x0000018E | [**KERNEL\_PARTITION\_REFERENCE\_VIOLATION**](bug-check-0x18e--kernel-partition-reference-violation) |
| 0x00000191 | [**PF\_DETECTED\_CORRUPTION**](bug-check-0x191--pf-detected-corruption) |
| 0x00000192 | [**KERNEL\_AUTO\_BOOST\_LOCK\_ACQUISITION\_WITH\_RAISED\_IRQL**](bug-check-0x192--kernel-auto-boost-lock-acquisition-with-raised-irql) |
| 0x00000196 | [**LOADER\_ROLLBACK\_DETECTED**](bug-check-0x196--loader-rollback-detected) |
| 0x00000197 | [**WIN32K\_SECURITY\_FAILURE**](bug-check-0x197--win32k-security-failure) |
| 0x00000199 | [**KERNEL\_STORAGE\_SLOT\_IN\_USE**](bug-check-0x199--kernel-storage-slot-in-use) |
| 0x0000019A | [**WORKER\_THREAD\_RETURNED\_WHILE\_ATTACHED\_TO\_SILO**](bug-check-0x19a--worker-thread-returned-while-attached-to-silo) |
| 0x0000019B | [**TTM\_FATAL\_ERROR**](bug-check-0x19b--ttm-fatal-error) |
| 0x0000019C | [**WIN32K\_POWER\_WATCHDOG\_TIMEOUT**](bug-check-0x19c--win32k-power-watchdog-timeout) |
| 0x000001A0 | [**TTM\_WATCHDOG\_TIMEOUT**](bug-check-0x1a0--ttm-watchdog-timeout) |
| 0x000001A2 | [**WIN32K\_CALLOUT\_WATCHDOG\_BUGCHECK**](bug-check-0x1a2--win32k-callout-watchdog-bugcheck) |
| 0x000001AA | [**EXCEPTION\_ON\_INVALID\_STACK**](bug-check-0x1aa-exception-on-invalid-stack) |
| 0x000001AB | [**UNWIND\_ON\_INVALID\_STACK**](bug-check-0x1ab-unwind-on-invalid-stack) |
| 0x000001C6 | [**FAST\_ERESOURCE\_PRECONDITION\_VIOLATION**](bug-check-0x1c6--fast-eresource-precondition-violation) |
| 0x000001C7 | [**STORE\_DATA\_STRUCTURE\_CORRUPTION**](bug-check-0x1c7--store-data-structure-corruption) |
| 0x000001C8 | [**MANUALLY\_INITIATED\_POWER\_BUTTON\_HOLD**](bug-check-0x1c8--manually-initiated-power-button-hold) |
| 0x000001CA | [**SYNTHETIC\_WATCHDOG\_TIMEOUT**](bug-check-0x1ca--synthetic-watchdog-timeout) |
| 0x000001CB | [**INVALID\_SILO\_DETACH**](bug-check-0x1cb--invalid-silo-detach) |
| 0x000001CD | [**INVALID\_CALLBACK\_STACK\_ADDRESS**](bug-check-0x1cd--invalid-callback-stack-address) |
| 0x000001CE | [**INVALID\_KERNEL\_STACK\_ADDRESS**](bug-check-0x1ce--invalid-kernel-stack-address) |
| 0x000001CF | [**HARDWARE\_WATCHDOG\_TIMEOUT**](bug-check-0x1cf--hardware-watchdog-timeout) |
| 0x000001D0 | [**CPI\_FIRMWARE\_WATCHDOG\_TIMEOUT**](bug-check-0x1d0--acpi-firmware-watchdog-timeout) |
| 0x000001D2 | [**WORKER\_THREAD\_INVALID\_STATE**](bug-check-0x1d2--worker-thread-invalid-state) |
| 0x000001D3 | [**WFP\_INVALID\_OPERATION**](bug-check-0x1d3--wfp-invalid-operation) |
| 0x000001D5 | [**DRIVER\_PNP\_WATCHDOG**](bug-check-0x1d5--driver-pnp-watchdog) |
| 0x000001D6 | [**WORKER\_THREAD\_RETURNED\_WITH\_NON\_DEFAULT\_WORKLOAD\_CLASS**](bug-check-0x1d6--worker-thread-returned-with-non-default-workload-class) |
| 0x000001D7 | [**EFS\_FATAL\_ERROR**](bug-check-0x1d7--efs-fatal-error) |
| 0x000001D8 | [**UCMUCSI\_FAILURE**](bug-check-0x1d8--ucmucsi-failure) |
| 0x000001D9 | [**HAL\_IOMMU\_INTERNAL\_ERROR**](bug-check-0x1d8--ucmucsi-failure) |
| 0x000001DA | [**HAL\_BLOCKED\_PROCESSOR\_INTERNAL\_ERROR**](bug-check-0x1da--hal-blocked-processor-internal-error) |
| 0x000001DB | [**IPI\_WATCHDOG\_TIMEOUT**](bug-check-0x1db--ipi-watchdog-timeout) |
| 0x000001DC | [**DMA\_COMMON\_BUFFER\_VECTOR\_ERROR**](bug-check-0x1dc--dma-common-buffer-vector-error) |
| 0x000001DD | [**BUGCODE\_MBBADAPTER\_DRIVER**](bug-check-0x1dd--bugcode-mbbadapter-driver) |
| 0x000001DE | [**BUGCODE\_WIFIADAPTER\_DRIVER**](bug-check-0x1de--bugcode-wifiadapter-driver) |
| 0x000001DF | [**PROCESSOR\_START\_TIMEOUT**](bug-check-0x1df--processor-start-timeout) |
| 0x000001E4 | [**VIDEO\_DXGKRNL\_SYSMM\_FATAL\_ERROR**](bug-check-0x1e4--video-dxgkrnl-sysmm-fatal-error) |
| 0x000001E9 | [**ILLEGAL\_ATS\_INITIALIZATION**](bug-check-0x1e9--illegal-ats-initialization) |
| 0x000001EA | [**SECURE\_PCI\_CONFIG\_SPACE\_ACCESS\_VIOLATION**](bug-check-0x1ea--secure-pci-config-space-access-violation) |
| 0x000001EB | [**DAM\_WATCHDOG\_TIMEOUT**](bug-check-0x1eb--dam-watchdog-timeout) |
| 0x000001ED | [**HANDLE\_ERROR\_ON\_CRITICAL\_THREAD**](bug-check-0x1ed--handle-error-on-critical-thread) |
| 0x000001F1 | [**KASAN\_ENLIGHTENMENT\_VIOLATION**](bug-check-0x1f1--kasan-enlightement-violation) |
| 0x000001F2 | [**KASAN\_ILLEGAL\_ACCESS**](bug-check-0x1f2--kasan-illegal-access) |
| 0x00000356 | [**XBOX\_ERACTRL\_CS\_TIMEOUT**](bug-check-0x356--xbox-eractrl-cs-timeout) |
| 0x00000BFE | [**BC\_BLUETOOTH\_VERIFIER\_FAULT**](bug-check-0xbfe--bc-bluetooth-verifier-fault) |
| 0x00000BFF | [**BC\_BTHMINI\_VERIFIER\_FAULT**](bug-check-0xbff--bc-bthmini-verifier-fault) |
| 0x00020001 | [**HYPERVISOR\_ERROR**](bug-check-0x20001--hypervisor-error) |
| 0x1000007E | [**SYSTEM\_THREAD\_EXCEPTION\_NOT\_HANDLED\_M**](bug-check-0x1000007e--system-thread-exception-not-handled-m) |
| 0x1000007F | [**UNEXPECTED\_KERNEL\_MODE\_TRAP\_M**](bug-check-0x1000007f--unexpected-kernel-mode-trap-m) |
| 0x1000008E | [**KERNEL\_MODE\_EXCEPTION\_NOT\_HANDLED\_M**](bug-check-0x1000008e--kernel-mode-exception-not-handled-m) |
| 0x100000EA | [**THREAD\_STUCK\_IN\_DEVICE\_DRIVER\_M**](bug-check-0x100000ea--thread-stuck-in-device-driver-m) |
| 0x4000008A | [**THREAD\_TERMINATE\_HELD\_MUTEX**](bug-check-0x4000008a--thread-terminate-held-mutex) |
| 0xC0000218 | [**STATUS\_CANNOT\_LOAD\_REGISTRY\_FILE**](bug-check-0xc0000218--status-cannot-load-registry-file) |
| 0xC000021A | [**WINLOGON\_FATAL\_ERROR**](bug-check-0xc000021a--winlogin-fatal-error) |
| 0xC0000221 | [**STATUS\_IMAGE\_CHECKSUM\_MISMATCH**](bug-check-0xc0000221--status-image-checksum-mismatch) |
| 0xDEADDEAD | [**MANUALLY\_INITIATED\_CRASH1**](bug-check-0xdeaddead--manually-initiated-crash1) |