# Pre-Refactor Audit

This audit records the starter application's structural and maintainability problems before any refactoring changes were made. The untouched starter state is preserved in the preceding Git commit (`chore: import Dev Confessions starter code`).

## Findings

| Area | Finding | Location | Risk or cost |
|---|---|---|---|
| File responsibilities | `app.js` owns configuration, middleware, in-memory persistence, business rules, request handling, response formatting, logging, and server startup. | `app.js`, lines 1–117 | A change in one concern requires navigating and modifying an unrelated monolithic file. |
| Function size | `handleAll()` handles five unrelated operations selected by a string flag. | `app.js`, lines 6–96 | The function is difficult to test and changes to one operation can affect the others. |
| Variable naming | `x`, `d`, `r`, `t`, `arr`, `result`, `i`, `info`, `cat`, `cats`, `stuff`, `handler`, and `res2` do not communicate intent. | `app.js`, lines 5–108 | Readers must infer meaning from surrounding code, increasing review and onboarding time. |
| Routing design | Every route delegates to one conditional dispatcher instead of expressing its own responsibility. | `app.js`, lines 97–109 | Route behavior is hidden behind magic strings such as `getCat` and `del`. |
| Business logic placement | Validation, category checks, persistence, sorting, filtering, and deletion are embedded inside the HTTP handler. | `app.js`, lines 9–92 | Business rules cannot be reused or tested without constructing HTTP requests and responses. |
| Configuration | The port `3000` and delete token `supersecret123` are hardcoded in source. | `app.js`, lines 76 and 110 | Configuration and a secret-like value are difficult to change safely and should not be committed as runtime values. |
| API base path | The `/api/v1` path is repeated in every route declaration. | `app.js`, lines 97–107 | A version or mount-point change requires editing multiple lines. |
| Comments | Existing comments and log messages are vague, informal, or explain neither intent nor constraints. | `app.js`, throughout | Future maintainers lack the rationale for non-obvious constraints such as the 500-character limit. |
| Error handling | The code mixes JSON and plain-text error responses and uses inconsistent message keys. | `app.js`, lines 11, 29, 31, 34, 37, 57, 59, 73, 77, 87, 90, 94 | Clients must handle several undocumented response shapes. Refactoring must preserve these existing responses. |
| Input parsing | `parseInt()` is used without an explicit radix. | `app.js`, lines 49 and 80 | The intended decimal identifier format is implicit. |
| Mutation during reads | The collection is sorted in place by the list endpoint. | `app.js`, line 41 | A read operation mutates shared state, making later behavior harder to reason about. |
| Persistence abstraction | The in-memory collection and ID counter are module-level globals with no service boundary. | `app.js`, lines 4–5 | Persistence behavior is tightly coupled to the transport layer and difficult to replace. |
| Dead or misplaced logic | The collection-size check runs only at startup, before any requests can add data. | `app.js`, lines 114–116 | The check cannot observe the condition it appears intended to monitor. |
| Server lifecycle | Importing the application immediately starts listening on a port. | `app.js`, lines 110–113 | Tests and other consumers cannot import the Express app without opening a network listener. |
| Dependency metadata | No environment loader, test script, or lockfile is present. | `package.json` | Reproducibility and automated verification are weaker than they need to be. |

## Refactoring Contract

The implementation will address each finding while preserving the existing endpoint paths, success payloads, status codes, validation boundaries, category names, and delete-header behavior. The refactored app will expose the Express instance separately from server startup so the test suite can exercise the API deterministically.
