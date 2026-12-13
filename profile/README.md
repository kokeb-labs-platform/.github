<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/kokeb-labs/.github/main/brand/profile/banner-kokeb-labs-platform.dark.svg">
  <img src="https://raw.githubusercontent.com/kokeb-labs/.github/main/brand/profile/banner-kokeb-labs-platform.svg"
    width="100%" alt="Kokeb Labs Platform: the software connected devices run on and talk to.">
</picture>

<p align="center">
  <a href="https://github.com/kokeb-labs">Kokeb Labs</a> ·
  <b>Platform</b> ·
  <a href="https://github.com/kokeb-labs-drivers">Drivers</a> ·
  <a href="https://github.com/kokeb-labs-boards">Boards</a> ·
  <a href="https://github.com/kokeb-labs-hil">HIL</a> ·
  <a href="https://github.com/kokeb-labs-robotics">Robotics</a>
</p>

## Hello from Platform

This is where Kokeb Labs devices come to life: the software a connected device runs, the cloud that looks after a
fleet of them, and the firmware of our own products. It builds on the drivers and boards from the rest of the
ecosystem.

## What lives here

The platform is layered so product applications do not have to reimplement contracts, boot safety or device foundations.

| Layer | Repositories | Responsibility and current evidence |
| --- | --- | --- |
| Shared MCU foundation | [**kb-core**](https://github.com/kokeb-labs-platform/kb-core), `kb-contracts`, `kb-boot` | C++20 runtime, generated wire/controller contracts, and signed update/rollback foundations; host-tested unless a repository says otherwise |
| Nefas | `app-nefas`, `hal-nefas`, `nefas-controller-mbd` | Application and safety roles, STM32H747 hardware abstraction, and the model-based insufflation controller; controller migration and hardware evidence remain under review |
| Vortex | `app-vortex`, `hal-vortex` | Motor-node application and ESP32-C6 hardware abstraction; host-only scaffolds today |
| Plexus | `hal-plexus` | ESP32-S3 valve-controller board description; no implementation yet |
| Embedded Linux | `kb-pulsar`, [**embedded-linux-primer**](https://github.com/kokeb-labs-platform/embedded-linux-primer) | Hardened Yocto platform and a public, source-first learning path |
| Fleet | `kb-nebula` | Device inventory, signed releases, staged rollouts, console and API on AWS |

Private repository names are shown here so members have one map; their contents remain visible only to authorized members.

### Nefas controller boundary

`nefas-controller-mbd` owns plant identification, models, controller requirements, verification evidence and a versioned controller
bundle. `app-nefas` and `hal-nefas` own the independent platform gates, fail-safe actuation and hardware integration. Simulation,
SIL and host tests are not hardware validation; the repositories state the bench work still required.

> **Early days.** Most repositories here are private while they are prepared for release; authorized members can open them.
> Nothing here is certified for regulated use, and a host or simulation result is never presented as device validation.

## The ecosystem

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/kokeb-labs/.github/main/brand/profile/map-kokeb-labs-platform.dark.svg">
  <img src="https://raw.githubusercontent.com/kokeb-labs/.github/main/brand/profile/map-kokeb-labs-platform.svg"
    width="100%"
    alt="Map of the Kokeb Labs ecosystem: Kokeb Labs at the centre with its standards and shared tools,
    surrounded by Platform, Drivers, Boards, HIL and Robotics. You are here: Platform.">
</picture>

## Travel the ecosystem

| Organization | Come here to |
| --- | --- |
| [**Kokeb Labs**](https://github.com/kokeb-labs) | Meet us, read how we build, and start a project from our templates and tools |
| [**Platform**](https://github.com/kokeb-labs-platform) · *you are here* | See the software our devices run on and the cloud that looks after them |
| [**Drivers**](https://github.com/kokeb-labs-drivers) | Talk to a chip: open C++ drivers written to run on any microcontroller |
| [**Boards**](https://github.com/kokeb-labs-boards) | Build on open hardware: development boards you can study, use and adapt |
| [**HIL**](https://github.com/kokeb-labs-hil) | See how we test on real hardware, with benches people and agents share safely |
| [**Robotics**](https://github.com/kokeb-labs-robotics) | Meet our tools to design, simulate and drive robots |

To help, read the [contributing guide](https://github.com/kokeb-labs-platform/.github/blob/main/CONTRIBUTING.md).

---

<sub>Kokeb (ኮከብ) means "star" in Amharic. Report security problems privately, as the
[security policy](https://github.com/kokeb-labs-platform/.github/blob/main/SECURITY.md) says, never in a public issue.</sub>
