# Changing an existing model

## Choose one way of working and keep it

| Situation | How to work | When it takes effect |
|---|---|---|
| There is a PBIP/TMDL folder and a modeling MCP | Open the **folder** with the MCP. No data and no DAX | After saving to the folder, and reloading Desktop or deploying |
| There is a PBIP/TMDL folder and no MCP | Edit the TMDL files | After reloading Desktop or deploying |
| MCP connected to Desktop | Changes go to the open model | Immediately; the files change when the person saves |
| No folder and no MCP | **Stop.** Ask to save as PBIP or to enable the MCP | – |

- The folder is the source of truth whenever it exists. Changing the open model instead is only for skills that say so (`dax-measures`) or on request.
- **Never mix** file edits and live changes in the same task: one overwrites the other.
- Read the tool's definition before using it; do not guess operation names.
- Some update operations replace the whole object. Send the complete definition.

## If Desktop has the project open

The safest option is to close it. If `CONVENTIONS.md` allows working with it open:

1. The person **saves** in Desktop before you edit.
2. You edit and save the files.
3. The person reloads (Desktop offers to apply external changes), or closes and reopens the project.
4. Confirm that your change is there **before** testing.

- Desktop does not apply the changes by itself, and its next save overwrites your files.
- Recent versions show a banner, **Apply external changes** ([documentation](https://learn.microsoft.com/power-bi/developer/projects/projects-external-editing)). It discards what was not saved in Desktop. If there is no banner, or a report file or folder was renamed, restart Desktop.

## Sequence

- [ ] **1. Locate** the right model. If more than one could match, confirm.
- [ ] **2. Learn the surroundings:** what the object uses, what uses it, names, formats and folders nearby.
- [ ] **3. Look for something that already does this.** Reuse or extend it instead of creating a near-duplicate.
- [ ] **4. Capture a baseline** of the affected measures (testing rules in `team-practices`).
- [ ] **5. Plan** in order: partitions and columns → relationships → measures → metadata.
- [ ] **6. Apply** everything in one batch, and check that nothing is in error.
- [ ] **7. Test** the new behavior and repeat the baseline.

## Ask before

- Deleting or renaming something that reports may use.
- Changing the storage mode, data types or relationships.
- Changing security.
- Upgrading the compatibility level (cannot be undone).
- Overwriting a published model.
- Writing a business definition the model does not have.

## Where changes break things

- **Rename or delete:** run `impact-analysis`. It covers the model, the report folders and the published reports, and says what it could not see.
- **Data types:** can change rounding and break relationships.
- **Storage mode:** confirm that the source supports the new one. Files do not support DirectQuery.
- **Relationships:** a different filter path changes totals without giving an error.
- **Calculation groups:** a new item or a different precedence affects every measure.
- **Columns:** a new column in the source does not appear by itself. Declare it with the exact `sourceColumn`.

## TMDL: what stops it from loading

- Indentation with tabs, one level per object.
- Names with spaces or symbols in single quotes; a single quote inside the name is doubled.
- `///` for descriptions, directly above the object, **with no blank line in between**. Relationships do not accept a description.
- `//` only inside DAX or M. On a line of its own between objects, the model does not load.
- References only resolve with the whole folder: write every file of the change before testing.
- If `model.tmdl` lists `ref` for tables, roles or cultures, add the new one and remove the deleted one.
- Do not change `lineageTag`s or `PBI_*` annotations, and do not copy them to another object.
- Edit only the lines of the change. Do not reformat the file.
- Keep translations, perspectives, annotations and anything you do not recognize.

## PBIP: good to know

- Desktop opens **reports**: a model folder on its own does not open. It needs a report whose `definition.pbir` points to it.
- `.pbi/` belongs to Desktop. `localSettings.json` and `cache.abf` stay out of Git.
- Without `cache.abf`, the project opens with no data until it is refreshed.
- `.platform` identifies the item in Fabric. Do not change the `logicalId` of an existing item; a copy for a new item needs a new one.
- Files in UTF-8 without BOM, and short paths: Windows has a path length limit.
- Page, visual and bookmark folder names: only letters, digits, `_` and `-`. With anything else, the page can disappear **with no error**.
- A PBIX is only converted to PBIP in Desktop (**File → Save as**). Never unzip or rebuild it with a script.

## When there is an error

- Never delete and recreate a model or object just to get past an error.
- On permission, credential or sensitivity label errors, stop and explain.
