# Access routes to <system>

<!-- Written with the access-routes skill. Replace everything in angle brackets and delete rows that do not apply. -->

A way of reaching <system> is a **route**, written as a combination of the codes below. The numbers are labels, not priorities. Every list here is closed: something that does not fit is added to this file before it is built.

## Dimensions

| Dimension | Code | Value | What it covers |
|---|---|---|---|
| <D data source> | D1 | <the local copy> | <...> |
| | D2 | <the server> | <...> |
| <I interface> | I1 | <...> | <...> |

<Which codes may be left out, and what leaving them out means.>

## Routes that exist

| Route | What it is | Permission it needs | Properties | Used by | Status |
|---|---|---|---|---|---|
| `<D1·I1>` | <...> | <...> | <read only, how fresh, which identifier form, side effects> | <operations or tools> | <in use / not built / not tested> |

## Which route an operation takes

| Operation | Order, or "only", or how the route is chosen before the first attempt | Why |
|---|---|---|
| <reading> | <`D1·I1`, then `D1·I2`> | <...> |

## Moving to the next route

A move is added to this table only if all four hold: the earlier attempt changed nothing and left no trace that matters; the next route gives the same result as promised to callers, or names the difference; neither the caller nor a policy named a route; the next route does not have more authority, unless the user set it up or approved it. A move that is not in the table is not made.

| Operation | From | To | When | Status |
|---|---|---|---|---|
| <...> | <...> | <...> | <...> | <in use / decided, not built / in the code, fails condition N> |

On an unknown or partly done result: <stop, what is reported, and where to look>.

## How each route fails

| Route | Typical failure | Would anyone notice? |
|---|---|---|
| <...> | <...> | <...> |

## Tested so far

| What | When and where | Result |
|---|---|---|
| <...> | <...> | <...> |

## Old names

<Delete this section when there was no earlier naming.>

| Old | Route |
|---|---|
| <...> | <...> |
