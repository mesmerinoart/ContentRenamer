# ContentRenamer (UE5)

**ContentRenamer** is a lightweight Unreal Engine 5 tool for **batch-renaming assets**.  
It auto-detects asset classes, applies **correct prefixes** (`T_`, `M_`, `WBP_`, etc.), adds **unique numeric suffixes** to prevent duplicates, and supports **Find & Replace** and **folder scanning**—so your project stays tidy without manual fixes.


## What it does
- **Class-based prefixes**  
  Maps asset class → prefix (e.g., `Texture2D → T_`, `Material → M_`, `WidgetBlueprint → WBP_`, `Blueprint → BP_`, `Level → LVL_`).
- **Duplicate-safe renaming**  
  Automatically appends `_01/_02/_03…` when a target name already exists (no same-name errors).
- **Find & Replace**  
  Clean up text (e.g., replace `Texture_` → `T_` across selections).
- **Folder scan or selection**  
  Process selected Content Browser folders or just your current asset selection.
- **Skip already-prefixed**  
  Won’t produce `T_T_…` or double-prefixes.
- **Redirector-friendly**  
  Designed to play nice with Fix Redirectors after large batches.
- **Editor-first**  
  Built as an **Editor Utility Widget** (Blueprints). Optional tiny Python snippet adds a toolbar/menu launcher—no complex C++.

## Why it’s useful
- Enforces consistent naming for multiple disciplines pipelines.
- Prevents redirector churn and broken references from ad-hoc renames.
- Speeds up cleanup when importing or reorganizing large content drops.

## Feature highlights
- **One-click batch rename** with safe numbering.
- **DataTable-driven** prefix rules (easy to extend).
- **Quick prefix modes** (e.g., Texture/Material/Widget) or full auto-detect.
- **Output log** (communicates changes clearly).

## Sample prefix map (excerpt)
| Class (soft ref)                                      | Prefix |
|-------------------------------------------------------|--------|
| `/Script/UMGEditor.WidgetBlueprint`                   | `WBP_` |
| `/Script/Engine.Material`                             | `M_`   |
| `/Script/Engine.MaterialInstance`                     | `MI_`  |
| `/Script/Engine.Texture2D`                            | `T_`   |
| `/Script/Engine.Blueprint`                            | `BP_`  |
| `/Script/Engine.Level`                                | `LVL_` |

## Media
- Short demo video **Before → After** renames
  
https://github.com/user-attachments/assets/37b1c128-5c4a-47dc-866c-d1fb03415e87



## License
MIT
