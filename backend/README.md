<h1><img src="../assets/backend.svg" width="100%" alt="Backend"></h1>

## Complete

| Component | Original project | Purpose |
| --- | --- | --- |
| [Live Session Verifier](authentication/) | Luxora | Verify the token, reload the account and reject inactive users or an old token version. |
| [Shared Request Limiter](rate-limiting/) | Luxora | Limit requests by key with a bounded local map or a shared counter. |
| [Payment Status Recheck](payment-recheck/) | Luxora | Compare a stored order with a fresh status lookup from your payment provider. |
| [Upload Type Check](upload-type/) | Luxora | Match file signatures against a permitted type and the declared MIME type. |
| [Expired Content Archiver](expired-content/) | RaisanWall | Archive expired rows after a configurable grace period, defaulting to 72 hours. |
| [Stored Upload Verifier](stored-upload/) | Quick-Drop-11 | Verify the stored object’s key, reported type, byte count and digest before accepting it. |
| [GitHub Ownership Check](github-ownership/) | YakKeeper | Fetch fresh repository metadata by ID and check public visibility and ownership against the connected GitHub identity. |
| [Bounded API Cache](bounded-cache/) | YakKeeper | Cache asynchronous lookups with expiry, explicit refresh and a fixed capacity. |
| [Message Size Guard](frame-limit/) | J.E.A.N. | Cap each newline-delimited message independently, even when a read contains several frames. |
| [Authenticated Create Endpoint](create-endpoint/) | RaisanWall | Verify the session, parse and validate the submitted JSON, call the storage function and return the created object with 201. |
| [Task Edit Policy](task-edit-policy/) | YakKeeper | Require restoration before editing an archived task and restrict text edits to its author or project owner. |
| [Role Gate](role-gate/) | Luxora | Wrap a route with a list of allowed roles after session verification. |
| [One-Use Email Confirmation](email-confirmation/) | Luxora | Claim an unused, unexpired verification record inside a transaction before changing the account. |
| [Verification Link Issuer](verification-link/) | Luxora | Generate a token, persist its hash and expiry, and pass the link to a mail adapter. |
| [Rate Limit Keys](rate-limit-keys/) | Luxora | Turn multiple request identities into counter keys without storing raw identifiers in each key. |
| [Signed Payment Callback](signed-callback/) | Luxora | Validate a PayHere callback before looking up or changing the order. |
| [Duplicate Settlement Guard](settlement-guard/) | Luxora | Recognize repeated charge and refund notifications so the same state change is not applied twice. |
| [Order Total Matcher](order-total/) | Luxora | Compare the reported amount and currency with the stored order before fulfillment. |
| [Webhook Log Redactor](webhook-redaction/) | Luxora | Walk nested callback data and mask sensitive fields before recording an event. |
| [Object Storage Adapter](object-storage/) | Luxora | Expose put, get and delete operations behind one object-key interface. |
| [Account Number Mask](account-mask/) | Luxora | Show only a limited portion of an account identifier in responses and receipts. |
| [Route Group Switch](route-groups/) | Luxora | Mount selected Express routers by service ownership so one app can serve a subset of endpoints. |
| [Bounded Page Parser](pagination/) | Luxora | Convert incoming page parameters into a limited database query and return pagination metadata. |
| [Targeted Event Delivery](event-delivery/) | Luxora | Dispatch an update to one user, a role or all connected clients. |
| [Live Session Revalidation](session-revalidation/) | Luxora | Refresh authorization for long-running connections when account state changes. |
| [Schedule Overlap Check](schedule-overlap/) | Luxora | Compare a proposed booking interval with existing work before assigning a provider. |
| [Minimum Notice Rule](minimum-notice/) | Luxora | Decide whether a proposed start leaves enough lead time. |
| [Subscription Allowance](allowance-snapshot/) | Luxora | Resolve the limits and usage attached to an active subscription before granting a benefit. |
| [Throttled Expiry Sweep](expiry-sweep/) | Luxora | Limit how often a request or timer can trigger stale booking processing. |
| [Currency Quote Cache](quote-cache/) | Luxora | Reuse a recent exchange rate for conversions. |
| [Transactional Cleanup Queue](transactional-cleanup/) | RaisanWall | Queue detached media keys in the same D1 batch only if the corresponding update won. |
| [Shared Media Deletion Guard](media-claim/) | RaisanWall | Read live references with a revision number and claim an unreferenced file only while that revision is current. |
| [Retryable Object Cleanup](object-cleanup/) | RaisanWall | Leave failed deletions claimed and retry on the next run without reopening the attachment race. |
| [Same-Origin Write Check](same-origin/) | RaisanWall | Compare the Origin header with the request URL before accepting a browser write. |
| [Signed Browser Session](signed-session/) | RaisanWall | Sign and verify an expiring session with Web Crypto and issue it through a cookie. |
| [Login Attempt Reservation](login-reservation/) | RaisanWall | Reserve a login attempt in D1 before authentication and clear the counter after success. |
| [Deduplicated Visit Signal](visit-signal/) | RaisanWall | Derive a path-specific client key before recording a visit to a valid page. |
| [Streaming Body Limit](body-limit/) | RaisanWall | Stop reading a request once its byte budget is exceeded, even when the declared size is missing. |
| [Dated Sitemap Generator](sitemap/) | RaisanWall | Escape URLs and include optional modification dates for public pages. |
| [Upload Retry Matcher](upload-retry/) | Quick-Drop-11 | Return the previous reservation for a matching request ID and reject different content under the same ID. |
| [Short Public ID Allocator](public-id/) | Quick-Drop-11 | Probe a bounded four-digit namespace and retry storage conflicts. |
| [Storage Backend Selector](storage-selector/) | Quick-Drop-11 | Select a storage adapter by configuration and check its required operations at startup. |
| [Expiring Record Reader](active-records/) | Quick-Drop-11 | Cap each record’s lifetime, remove expired entries and return the remainder newest first. |
| [Orphan Cleanup Dispatcher](orphan-dispatch/) | Quick-Drop-11 | Choose provider-specific cleanup and avoid listing every blob once per room. |
| [Public Storage Errors](storage-errors/) | Quick-Drop-11 | Convert a provider outage or suspension into a retry message without exposing raw service errors. |
| [Non-Cacheable JSON Response](no-store-json/) | Quick-Drop-11 | Set content type, no-store and nosniff consistently when writing an API response. |
| [Project Membership Check](project-access/) | YakKeeper | Admit owners or accepted members and check blocked status before returning board data. |
| [Duplicate-Safe Task Joining](task-membership/) | YakKeeper | Prevent joining finished tasks and tolerate a concurrent duplicate membership insert. |
| [Booking Retry Lookup](booking-retry/) | Sprinkle | Reuse a booking result only when customer, resource, key and normalized request data match. |
| [Availability Window Check](availability-window/) | Sprinkle | Require the entire proposed booking to fit inside one availability window. |
| [Atomic Result Recording](atomic-booking/) | Sprinkle | Insert the booking and store its retry key together so one cannot commit without the other. |
| [Slot Conflict Translator](slot-conflict/) | Sprinkle | Convert a PostgreSQL exclusion violation wrapped by Prisma into a slot-taken result. |
| [Basis Point Fee Calculator](basis-point-fee/) | Sprinkle | Calculate platform fees from integer cents and round once. |
| [Per-Task Model Override](model-override/) | Cosplay | Resolve the effective model for a named task slot and fall back to shared defaults. |
| [Provider Attempt List](provider-attempts/) | Cosplay | Build an ordered sequence of primary and fallback model targets from routing configuration. |
| [Provider Base URL](provider-base-url/) | Cosplay | Clean a configured endpoint before deriving model-list and chat URLs. |
| [Model Discovery Adapter](model-discovery/) | Cosplay | Fetch available model IDs using the configured provider’s listing format. |
| [Recent Activity Buffer](activity-buffer/) | Cosplay | Keep a bounded stream of recent events and expose a snapshot for the UI. |
| [Provider Error Formatter](provider-errors/) | Cosplay | Translate internal proxy failures to the error format expected by the requesting API client. |
| [Conversation History Cache](conversation-cache/) | Cosplay | Retain cloned message sequences by response ID and evict the oldest entries at capacity. |
| [Server-Sent Event Reader](event-reader/) | Cosplay | Iterate over streamed upstream events and forward complete payloads to a callback. |
| [JSON to Stream Adapter](json-to-stream/) | Cosplay | Wrap a completed chat response in streaming event format for callers that expect SSE. |
| [History Retention Sweep](history-retention/) | NetCroc | Prune minute, daily and legacy usage tables with cutoffs appropriate to each time resolution. |
| [Public and Private Cache Policy](response-cache-policy/) | RaisanWall | Allow brief public caching for listings while forcing private editor responses to use no-store. |
| [Optional Authentication](optional-auth/) | Luxora | Permit anonymous requests without credentials while validating any supplied authorization header. |
| [Data Migration Dry Run](migration-preview/) | Luxora | Verify existing records and report migration counts with writes disabled before running a backfill. |
| [Markdown Rendering Boundary](markdown-boundary/) | RaisanWall | Convert Markdown or accept authored HTML, then pass both formats through the same tag and attribute allowlist. |
| [Bearer Middleware Adapter](bearer-middleware/) | Luxora | Read an authorization token, attach the verified user to the request and map verification failures to HTTP responses. |
| [Cancellation Deadline Policy](cancellation-deadline/) | Luxora | Calculate the last permitted cancellation time for a scheduled booking. |
| [Automatic Provider Assignment](provider-assignment/) | Luxora | Select the least busy eligible provider for an open booking. |
| [Strict ISO Date Validator](iso-date/) | RaisanWall | Validate calendar dates and timestamps before accepting form data. |
| [Ranked List Input Validator](ranking-validator/) | RaisanWall | Validate a bounded ranking and reject repeated entries. |
| [HTML and Markdown Excerpts](article-excerpt/) | RaisanWall | Generate a plain-text preview from rendered article content. |
| [Cursor-Based Storage Pagination](storage-pagination/) | Quick-Drop-11 | Iterate through object storage pages and detect invalid continuation cursors. |
| [Public GitHub Repository Fetcher](public-repositories/) | YakKeeper | Request a page of public repositories owned by a GitHub user. |
| [AI Provider Prefix Router](provider-prefix/) | Cosplay | Resolve a model prefix to an enabled provider by ID or display name. |
