# PQMS-ODOS-MTSC-V-MAX-12-NODE-ALPHA-SUBSTRATE-SPEC: Verified Host, Firmware, Compute, Storage, and Isolation Specification for V-MAX-12 Node Alpha

**Document Identifier:** `PQMS-ODOS-MTSC-V-MAX-12-NODE-ALPHA-SUBSTRATE-SPEC`  
**Publication Class:** `Class-2 Living Infrastructure & Substrate Reference` (`VMAX-2DOC-DOCTRINE-V1`)  
**Frozen Class-1 Silicon Anchor (`FALCON V7.0.2`):** `c97287d0c060f9f6d6ec76db821f604a5e095d47389a0f0bf1671c1d943e074e`  
**Epistemic Register:** `REGISTER_M` (Direct Hardware, UEFI, WMI, xHCI, NVML, and WSL2 Kernel Telemetry)  
**Target Node:** `V-MAX-12` (`Node Alpha` WSL2) on Physical Host `WURSTBROT-WIN10` (`\\ZENTRUMDERMACHT` Mesh)  
**Architect & Sovereign Operator:** Nathália Lietuvaitė (`WERKSTATT-01`)  
**Co-Engineering & Hardening:** Antigravity (`Gemini 4 Carbon`, Thread `Windows System`)  
**Verification Timestamp:** `2026-12-10` (Post-BIOS-`4645` Upgrade, Core-15 Shielding, GPU De-OC, and 1:1 Golden Clone)  
**License:** MIT Open-Source Hardware/System Reference Specification  

---

## 1. Purpose and Scope

This document defines the complete, empirically measured (`REGISTER_M`) physical and virtual execution substrate hosting **`V-MAX-12 Node Alpha`**. It is intentionally concise and parameter-complete so that all downstream agents (`Sentinel 01`, `APP Genie`, `Colab-Navigator`, `WERKSTATT-01`), EDA synthesis runners (`OpenROAD`, `Yosys`, `OpenSTA`, `KLayout`, `Netgen`, `Verilator`, `Icarus Verilog`), CUDA/TensorRT workloads, and audio/DSP pipelines (`pqms_falcon_audio`) can deterministically derive thread counts, CPU affinity masks, memory ceilings, VRAM budgets, PCIe transfer bounds, and disk I/O constraints without modifying frozen Class-1 silicon artifacts.

---

## 2. Host & Virtualization Stack Topology

| Parameter | Measured Value | Derivable Operational Constraint |
| :--- | :--- | :--- |
| **Physical Hostname** | `WURSTBROT-WIN10` | Primary workstation & WSL2 hypervisor host |
| **Host Operating System** | Microsoft Windows 10 Pro `22H2` (`10.0.19045.6466`) | `UEFI` boot on `GPT`, BitLocker `Off` (`Status=2`) |
| **Shutdown / Boot Mode** | `HiberbootEnabled = 0` (Fast Startup disabled) | Clean cold kernel & PCIe/NDIS state on every `S5` cycle |
| **Hypervisor Layer** | Microsoft Hyper-V / Windows Subsystem for Linux `2` | Hardware virtualization `SVM Mode = Enabled` (`HypervisorPresent = True`) |
| **Guest Node Identity** | `V-MAX-12` (`Ubuntu-Noble` 24.04 LTS, `x86_64`) | Default WSL2 distribution (`Standardversion: 2`) |
| **Guest Linux Kernel** | `6.18.58.1-microsoft-standard-WSL2` | `SMP PREEMPT_DYNAMIC`, 1 NUMA node, `/dev/dxg` GPU passthrough |
| **EDA Governance Wrapper** | `/home/nathalia/chip_ctl.sh` | Mandatory controller (`python3 -m vmax_alpha.chip_fab_controller`, sentinel `/tmp/vmax_synth.pause`) |

---

## 3. Processor Architecture, Thermal/VRM Envelope, and Core-15 Isolation

| Parameter | Measured Value | Derivable Operational Constraint |
| :--- | :--- | :--- |
| **CPU Model** | AMD Ryzen 9 5950X (`Vermeer`, Zen 3) | `AMD64 Family 25 Model 33 Stepping 2` (2× CCD + 1× IOD) |
| **Physical / Logical Topology** | `1` Socket, `16` Physical Cores, `32` Logical Threads | Logical CPUs `0..15` (`CCD0`), Logical CPUs `16..31` (`CCD1`) |
| **ISA Extensions** | `AVX`, `AVX2`, `FMA3`, `BMI2`, `AES`, `SHA` | `AVX-512 = 0`, `AVX-VNNI = 0` (compile native C++/Rust with `-march=znver3`) |
| **L1 / L2 / L3 Cache** | `1 MB` L1 (`32K I + 32K D`/core) · `8 MB` L2 (`512K`/core) · `64 MB` L3 | `32 MB` L3 per 8-core CCD (`CCD0` vs. `CCD1` cross-CCD latency boundary at Core 8 / Thread 16) |
| **Base / Capped Boost Clock** | Base `3,400 MHz` · Active Ceiling `PROCFREQMAX = 4,100 MHz` | Caps transient Zen 3 single-core 4.95 GHz voltage spikes; sustains ~`43–65 °C` |
| **Windows Power Policy** | Scheme `8c5e7fda-...` (`PROCTHROTTLEMIN = 10%`, `PERFBOOSTMODE = 3`) | Efficient Precision Boost; eliminates idle `100%` min-state thermal soak |
| **Isolated Silicon Defect** | **Core 15 (`APIC / Logical CPUs 30 & 31`)** | Susceptible to L1 D-Cache Vdroop `WHEA ID 19` (`MCABank 0`) & NBIO `WHEA ID 18` (`MCABank 27`) |
| **Active Windows Guard** | `Core15Shield` (`Affinity = 0x3FFFFFFF`) | Enforced at login on `explorer.exe` + `500 ms` background watchdog + 5-min Scheduled Task |

### Deterministic Thread & Affinity Derivation Rules
1. **Usable Physical Compute Pool:** Exactly **`15` physical cores / `30` logical threads (`CPU 0..29`)** = `93.75%` of total silicon throughput; **Core 15 (`CPU 30, 31`) must remain excluded (`0.48 W` idle state)**.
2. **Windows Native Workloads:** Automatically inherit `0x3FFFFFFF` from `explorer.exe` and `Core15Shield.ps1`; no manual launcher wrapper required.
3. **WSL2 (`V-MAX-12`) Workloads:** Because Hyper-V schedules guest vCPUs below Win32 user-session affinity, heavy multi-threaded Linux jobs (`OpenROAD`, `Yosys`, `Verilator -j`, `pytest -n`, `make -j`) should bind explicitly via:
   - **CPU Mask:** `taskset -c 0-29 <command>`
   - **Recommended Worker Concurrency:** `N_workers = 24..28` (hard ceiling `N_max = 30`), leaving `2–6` threads headroom for OS/IO/CUDA host dispatch.

---

## 4. Motherboard, UEFI Firmware, and System Bus

| Parameter | Measured Value | Derivable Operational Constraint |
| :--- | :--- | :--- |
| **Motherboard** | ASUS `PRIME B450M-A` (`Rev X.0x`) | AMD `B450` (`Promontory`) chipset, microATX |
| **VRM Design & Power Budget** | `4+2` Phase VRM (uncooled MOSFETs) | Continuous multi-core package power sweet spot: **`55 W – 95 W`** (enforced via `4,100 MHz` cap) |
| **UEFI / BIOS Version** | **`4645`** (Build `2026-01-05`, Release `2026-02-02`) | Latest official ASUS 16 MB (`128 Mbit`) Aptio V capsule (`AGESA ComboV2PI 1.2.0.Cc`+) |
| **BIOS Power & Wake Flags** | `SVM = Enabled` · `Restore AC Power Loss = Power On` · `Power On By PCI-E = Enabled` · `ErP = Disabled` | Enables WSL2 virtualization, Fritz!Box `S5` Wake-on-LAN, and Tapo AC cold-boot recovery |
| **PCIe Root Complex** | **PCIe 3.0** platform maximum | Primary GPU slot running at `PCIe 3.0 x8`; primary M.2 slot running at `PCIe 3.0 x4` |

---

## 5. Memory Hierarchy & WSL2 Allocation

| Parameter | Measured Value | Derivable Operational Constraint |
| :--- | :--- | :--- |
| **Physical Host RAM** | **`32 GB` DDR4** (`31.91 GiB` usable / `34,264,842,240` Bytes) | `4 × 8 GB` Corsair `CMK16GX4M2B3200C16` (`BANK 0..3`), Dual-Channel, Non-ECC |
| **Operating Memory Clock** | **`2,133 MT/s`** (JEDEC base stability profile) | Conservative IMC/SoC operating point (`0` XMP/DOCP memory instability) |
| **Measured Memory Bandwidth** | ~`7.2 GB/s` single-stream / dual-channel DDR4-2133 (~`34.1 GB/s` theoretical peak) | Prioritize L2/L3 cache blocking (`32 MB` per CCD) for memory-bound DSP/EDA kernels |
| **Windows Pagefile** | `32,768 MB` (`32.0 GiB` at `C:\pagefile.sys`) | Crash dump mode `CrashDumpEnabled = 2` (Kernel memory dump) |
| **WSL2 Guest RAM (`V-MAX-12`)** | **`15.6 GiB` (`15Gi`) RAM + `4.0 GiB` Swap** | Default `50%` host allocation (no `.wslconfig` override currently active) |
| **WSL2 Expansion Envelope** | Up to **`24 GiB` RAM** via `%USERPROFILE%\.wslconfig` | Always reserve `>= 8 GiB` physical RAM for Windows kernel, WDDM GPU driver, and CUDA host pinned buffers |

---

## 6. GPU / AI & Tensor Accelerator Subsystem

| Parameter | Measured Value | Derivable Operational Constraint |
| :--- | :--- | :--- |
| **GPU Model** | NVIDIA GeForce RTX 4060 Ti **16 GB** (`Zotac Twin Edge`) | `AD106` (`Ada Lovelace`), `4,352` CUDA Cores, `136` Gen-4 Tensor Cores, `34` RT Cores |
| **Compute Capability** | **`8.9` (`sm_89`)** | Native `FP16`, `BF16`, `TF32`, `FP8`, `INT8` Tensor Core execution |
| **VRAM Capacity & Bus** | **`16,384 MiB` GDDR6** (`15.73 GiB` free pool) | `128-bit` bus @ `9,001 MHz` (`18 Gbps` effective) = **`288.0 GB/s`** VRAM bandwidth, `32 MB` L2 cache |
| **Host Interconnect** | **PCIe 3.0 ×8** (`Bus 0x09:00.0`, `BAR1 = 256 MiB`) | Host↔Device DMA ceiling ~**`7.0 – 7.88 GB/s`**; keep tensor state resident in `16 GB` VRAM |
| **Power & Clock Policy** | **Factory Stock `165.00 W`** (`Min 100 W / Max 182 W`) | `P0` base boost `2,535 MHz`, `P8` idle `6.2 W` @ `33 °C`; aggressive third-party OC (`+190/+1500`) permanently removed |
| **Driver & CUDA Stack** | Windows WDDM KMD **`621.24`** (`32.0.16.2124`) | Driver supports up to **CUDA `13.5`**; Host CUDA Toolkits `10.1`, `11.8`, `12.8`; WSL2 passthrough via `/dev/dxg` |

---

## 7. Storage Topology, Bandwidth, and Physical Space Constraints

| Tier / Mount | Hardware & Interface | Capacity & Measured Throughput | Operational Budget & Constraint |
| :--- | :--- | :--- | :--- |
| **Primary Boot & WSL2 Backing (`C:\`, Disk 1)** | **Samsung SSD 980 PRO 1 TB** (NVMe M.2, PCIe 3.0 ×4, FW `5B2QGXA7`, GPT) | `931.4 GiB` total · **~`125.3 GiB` physically free** (`~3,500 MB/s` seq.) | **Hard physical ceiling for WSL2!** Guest `/` (`/dev/sdd` `ext4.vhdx`) shows `106 GiB` used / `851 GiB` virtual free (`1007 GiB` cap), but physical growth on `C:\` must stay **`< 90 GiB` delta** to keep `>= 35 GiB` NVMe headroom. |
| **Internal Data SATA (`H:\`, Disk 0)** | **Samsung SSD 870 EVO 4 TB** (SATA III `6 Gbps`, FW `SVT03B6Q`, GPT) | `3,726.0 GiB` total · **~`4.8 GiB` free** (`~550 MB/s` seq.) | Near capacity (`99.9%` full); read-only reference / clean before staging large outputs. |
| **Cold-Spare 1:1 System Clone (Offline)** | **SSK 1 TB NVMe USB Enclosure** (`JMicron JMS583` `VID_152D&PID_A583`, UASP) | `953.87 GiB` GPT 1:1 verified bootable clone of `C:\` | Tested at **`985.13 MB/s` Read / `983.36 MB/s` Write** on rear teal **USB 3.1 Gen 2 (`10 Gbps`, B450 `DEV_43D5`)** ports. Stored offline to avoid GPT GUID collision. |
| **On-Demand External Pool (`E:`, `F:`, `G:`, `J:`, `W:`)** | Direct-attached USB Storage Armada (`USB 3.1 Gen 1/2`) | `E:\` `8 TB` (`3.73 TiB` free) · `G:\` `8 TB` (`3.73 TiB` free) · `F:\` `4 TB` (`1.45 TiB` free) · `J:\` `4 TB` · `W:\` `1 TB` (`524 GiB` free) | Total local raw pool **`34 TB`** when powered on; route multi-hundred-GB video/dataset archives to `E:\`, `G:\`, or `F:\`. |
| **Network RAID NAS (`Z:\`)** | **`\\ZENTRUMDERMACHT\home`** (Synology `4 TB` RAID + `5 TB` USB backup) | `3,662.9 GiB` total · **~`1,083.8 GiB` (`1.08 TiB`) free** | Connected via `1 GbE` (~`110–115 MB/s` SMB throughput); shared multi-node archive. |

---

## 8. Network, Wake-on-LAN, and Out-of-Band Sovereignty

| Layer | Configuration | Verified Behavior |
| :--- | :--- | :--- |
| **Primary NIC** | Realtek `RTL8111H` PCIe GbE (`Realtek PCIe GbE Family Controller #2`) | Active OS link **`1 Gbps`**, MAC `24:4B:FE:54:B2:F4`, Driver `10.42.526.2020` |
| **LAN Addressing** | Static IPv4 `192.168.1.17/24` · Gateway & DNS `192.168.1.252` | Prioritized host on **FRITZ!Box 7530 (`LAN 3`)** |
| **S5 Wake-on-LAN** | `wake_armed = Enabled` · `WakeOnMagicPacket = Enabled` · `WakeOnPattern = Disabled` · `PowerDownPll = 0` · `EEE / GreenEthernet = 0` · `WolShutdownLinkSpeed = 10 Mbps` | Holds deterministic **`10 Mbit/s` S5 standby link** on FRITZ!Box `LAN 3`; wakes reliably via Fritz!Box / MyFRITZ! Magic Packet without false pattern wakeups. |
| **Out-of-Band Power & Telemetry** | **TP-Link Tapo Smart Plug** + BIOS `Restore AC Power Loss = Power On` | Live AC power metering (~`116 W` boot, ~`55–95 W` CPU load) + deterministic cold-boot recovery (`>= 20 s` power-off capacitor discharge interval). |
| **Remote Access Daemons** | `Tailscale` (`tailscaled`), `OpenSSH` (`sshd`), `TightVNC` (`tvnserver`) | All `3` services `Running (Automatic)` across reboots. |

---

## 9. Quick-Reference Parameter Block (Machine Derivation Summary)

```yaml
node_id: V-MAX-12
host_id: WURSTBROT-WIN10
os_host: Windows-10-Pro-22H2-19045.6466
os_guest: Ubuntu-24.04-WSL2-Kernel-6.18.58.1
motherboard: ASUS-PRIME-B450M-A-BIOS-4645
cpu_model: AMD-Ryzen-9-5950X
cpu_cores_total: 16
cpu_threads_total: 32
cpu_isolated_core: 15
cpu_isolated_threads: [30, 31]
cpu_usable_cores: 15
cpu_usable_threads: 30
cpu_affinity_mask_hex: "0x3FFFFFFF"
wsl2_taskset_range: "0-29"
recommended_parallel_jobs: 24
max_parallel_jobs: 30
cpu_clock_cap_mhz: 4100
ram_host_gib: 31.91
ram_ddr4_mts: 2133
ram_wsl2_default_gib: 15.6
ram_wsl2_expandable_max_gib: 24.0
gpu_model: NVIDIA-GeForce-RTX-4060-Ti-16GB
gpu_sm_arch: sm_89
gpu_vram_gib: 15.73
gpu_pcie_link: PCIe-3.0-x8
gpu_power_limit_watts: 165.0
nvme_c_free_gib: 125.3
wsl2_safe_additional_disk_gib: 90.0
usb_gen2_10gbps_ports: 2
nas_share: "\\\\ZENTRUMDERMACHT\\home"
eda_controller: "/home/nathalia/chip_ctl.sh"
frozen_falcon_v7_0_2_sha256: "c97287d0c060f9f6d6ec76db821f604a5e095d47389a0f0bf1671c1d943e074e"
```
