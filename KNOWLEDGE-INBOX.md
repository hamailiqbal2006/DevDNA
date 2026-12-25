# Knowledge inbox
Use this file for **proposed** reusable discoveries. Do not treat entries here as approved standards.

## K-0001 — Validate local Antigravity skill activation [PROPOSED]
**Source:** user-supplied Windows inventory, 2026-12-26.
**Observation:** nine global skills and multiple built-in capabilities exist on disk; GSD v1.23.0 directory and command-based MCP configuration were found. Runtime activation of all skills/hooks was not demonstrated.
**Potential rule:** distinguish on-disk/configured from callable and successfully exercised. Perform a harmless environment-specific test before use.
**Next validation:** inspect skill manager, plugin state, registered MCP tools and hook activation without disclosing secrets.
**Applicable to:** environment audits. **Not:** concluding an agent actually used a skill.

## K-0002 — Review npm global configuration [PROPOSED]
**Source:** terminal output showing ENOENT `D:\home` when `npm list -g --depth=0` ran.
**Hypothesis:** environment/configuration path issue. **Unverified:** actual root cause.
**Next validation:** compare npm config prefix/cache/userconfig/globalconfig with HOME/USERPROFILE, never publish configuration values containing secrets.
