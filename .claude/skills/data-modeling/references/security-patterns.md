# Security patterns

How to write row-level security (RLS). The rules are in [modeling-standards](./modeling-standards.md#security), and how to test it in `team-practices`.

> `dim_store`, `map_access` and the other names are examples.

## Which pattern

| Situation | Pattern |
|---|---|
| A few fixed groups that rarely change | **Fixed role:** one role for each group |
| Each person has their own part, and people change | **Mapping table:** one role for everyone |
| Managers see their team and everyone below it | **Hierarchy** |
| Some people cannot see a column or table at all | **Object-level security** |

Prefer one role that reads a table to many roles that repeat a condition: with a table, a new person is a new row, not a new version of the model.

## Fixed role

Filter the dimension. The relationship takes it to every fact.

```dax
dim_store[Region] = "North"
```

## Mapping table

`map_access` has one row for each person and store: `User`, `Store ID`. Load it, hide it, and leave it **without a relationship**. In the role, filter `dim_store`:

```dax
dim_store[Store ID]
    IN CALCULATETABLE (
        VALUES ( map_access[Store ID] ),
        map_access[User] = USERPRINCIPALNAME ()
    )
```

- Someone who is not in the table gets an empty list, and sees nothing. That is the right default.
- In the same role, filter `map_access` with `FALSE ()`. Nobody can then list who has access to what, and the filter above still reads the table ([Microsoft's example](https://learn.microsoft.com/analysis-services/tutorial-tabular-1400/as-supplemental-lesson-dynamic-security)).
- For someone who sees everything, add a row for each store. A shortcut such as `"ALL"` is one more condition to get wrong.
- `USERPRINCIPALNAME ()` returns the sign-in name, which may not be the e-mail address. Guests have another format. Check with a real account.

## Hierarchy

`dim_employee` has `Employee ID`, `Manager ID`, `User`, and a calculated column with the whole chain:

```dax
Path = PATH ( dim_employee[Employee ID], dim_employee[Manager ID] )
```

In the role, on `dim_employee`:

```dax
VAR _me =
    LOOKUPVALUE ( dim_employee[Employee ID], dim_employee[User], USERPRINCIPALNAME () )
RETURN
    NOT ISBLANK ( _me ) && PATHCONTAINS ( dim_employee[Path], _me )
```

- A manager who is not in the table, or a circle in the chain, breaks `PATH`: check both at the source.
- If someone has two rows, `LOOKUPVALUE` fails. The key is one row per person.

## Object-level security

Hides a table or column by name, not by row. To someone in that role, it does not exist.

- **A visual or measure that uses it gives an error to that person.** Plan separate pages or measures.
- Create it with Tabular Editor or in TMDL.
- RLS in one role and object-level security in **another** gives an error to someone who belongs to both. Put them in the same role.

These are **not** security: a hidden column, a hidden page, a measure that returns blank for some people. The data can still be reached.

## Through MCP

`security_role_operations` lists and creates roles, and adds the filter of each table. Then read back what was written: a role with no filter shows everything.

Never add people to a role from here. Members are managed in the service.

## Before delivering

- [ ] Each role shows what it should, in **every** fact, not only in the main one.
- [ ] Someone who is not in the table sees nothing.
- [ ] Someone with two roles sees both parts together: roles add up.
- [ ] A total by role + the rest = the total without security.
- [ ] Measures with `ALL` or `REMOVEFILTERS` were tested too. They do not go around RLS, but a "% of total" becomes a % of what that person can see.
- [ ] Tested in the service with a viewer. Whoever can edit the workspace sees everything.
