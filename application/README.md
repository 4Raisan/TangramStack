<h1><img src="../assets/application.svg" width="100%" alt="Application"></h1>

## Complete

- [GitHub Release Updater](github-updater/) checks for a newer app build and stages a verified download.
- [Dependency Updater](dependency-updater/) updates a configurable set of Python packages. See the [yt-dlp example](dependency-updater/examples/yt-dlp/) for custom validation.

Use either module independently. To follow YT-Duo’s order, check the app release first and run the dependency check when the result is `current` or `unpublished`. Run both before starting downloads.

## More components

| Component | Original project | Purpose |
| --- | --- | --- |
| [JSON and Form Client](api-client/) | Luxora | Attach bearer credentials and caller headers, serialize JSON and let the browser set multipart boundaries. |
| [Meeting Window Filter](meeting-window/) | Hannah | Filter candidate meeting windows by process, size and title before showing a preview. |
| [Window Capture Fallback](window-capture/) | Hannah | Try isolated capture providers in order for the same selected window. |
| [DPI-Aware Window Sizing](dpi-sizing/) | Hannah | Clamp compact and expanded client dimensions against the current screen work area using device DPI. |
| [Bounded Activity Log](activity-log/) | Hannah | Store a bounded history of timestamped messages and notify the UI after writing. |
| [Window Controls](window-controls/) | YT-Duo | Connect title bar buttons to host commands and block closing during active work. |
| [GitHub Footer Links](github-footer/) | YT-Duo | Place a star link and latest-release link together in the footer. |
| [Keep Windows On Screen](window-position/) | YT-Duo | Clamp placement after a panel expands and preserve negative coordinates on displays left of the primary. |
| [Windows Filename Cleaner](windows-filename/) | YT-Duo | Remove illegal characters, guard device names and truncate a title while preserving its extension. |
| [Collision-Free Output](unique-output/) | YT-Duo | Choose a free filename when an earlier download already uses the requested name. |
| [Transfer Progress](transfer-progress/) | YT-Duo | Combine cumulative stream counts into one byte total and track unknown sizes. |
| [Latest Request Wins](latest-request/) | YakKeeper | Ignore stale responses using a unique ticket for each new request. |
| [Electron Sender Gate](electron-sender/) | OmniView | Restrict a privileged Electron handler to the expected window, frame and URL. |
| [Layout Collision Audit](layout-audit/) | LearningEdge | Report boxes outside the frame and overlapping pairs, including captions passed as boxes. |
| [Client Route Matcher](route-matcher/) | CodeWeb | Compare client paths with parameterized server routes. |
| [Small-Screen Recovery](workspace-recovery/) | NetCroc | Recheck the available workspace and shrink minimum dimensions or move the window back after display changes. |
| [Counter Reset Detector](counter-rates/) | NetCroc | Calculate rates from deltas and elapsed time. |
| [CSV Formula Guard](csv-cell/) | NetCroc | Prefix formula-like spreadsheet labels even when whitespace or control characters precede the formula. |
| [OCR Image Sizing](ocr-sizing/) | Hannah | Scale a bitmap to the Windows OCR dimension limit before recognition. |
| [HTTP Byte-Range Reader](byte-range/) | YT-Duo | Fetch a limited region of a remote file so a parser can inspect it without a full download. |
| [Fuzzy Name Search](fuzzy-search/) | PyPack | Rank approximate package names alongside direct search matches. |
| [Uniform Frame Detector](uniform-frame/) | Hannah | Sample a 20 × 20 grid to reject flat frames. |
| [Repository Card Formatter](repository-card/) | YakKeeper | Derive bounded display fields and a fallback description from authoritative GitHub data. |
| [Parent Monitor Centering](dialog-centering/) | NetCroc | Center a dialog on the monitor containing its parent and reduce its minimum size if space is limited. |
| [Task Announcement Queue](task-announcements/) | J.E.A.N. | Queue short task announcements, suppress repeats and discard stale messages. |
| [Per-App Usage Grouping](usage-grouping/) | NetCroc | Combine traffic sources under an application identity, filter tiny totals and sort by combined usage. |
| [API Base Resolver](api-base/) | Luxora | Resolve the backend address once for all frontend callers. |
| [Request Timeout Guard](request-timeout/) | Luxora | Abort a slow fetch and clear its timer. |
| [Revoked Session Cleanup](session-cleanup/) | Luxora | Clear stale browser session data for authentication failures while preserving ordinary permission errors. |
| [Event Stream Subscription](event-stream/) | Luxora | Open an EventSource, route named events to handlers and close the stream on cleanup. |
| [URL Slug Builder](url-slug/) | RaisanWall | Normalize a title into a path segment for public post links. |
| [Validated JSON Request](json-request/) | RaisanWall | Return typed JSON or turn an API error into an editor-facing message. |
| [Structured Data Encoder](structured-data/) | RaisanWall | Serialize page metadata into JSON-LD for embedding in a document. |
| [Visible Window Filter](visible-windows/) | Hannah | Match top-level handles to allowed processes and drop hidden, minimized, transparent and tool windows. |
| [Display Picker](display-picker/) | Hannah | Attach monitor names, primary status and pixel dimensions as explicit alternatives to window handles. |
| [Frame Read Timeout](frame-timeout/) | Hannah | Open a free-threaded capture pool, wait for a usable frame and abandon a stalled read. |
| [Client Area Crop](client-crop/) | Hannah | Map the client rectangle into a full-window capture to remove borders and title bars. |
| [Thumbnail Refresh](thumbnail-refresh/) | Hannah | Refresh source thumbnails in the background and discard results from an older selection generation. |
| [OCR Retry Crop](ocr-retry-crop/) | Hannah | Crop and enlarge the lower portion of a frame for a second read of small text. |
| [Single Instance Signal](instance-signal/) | Hannah | Use a named mutex and show signal to bring the existing window back when launched again. |
| [Windows Title Bar Palette](window-palette/) | Hannah | Apply title bar appearance through Windows DWM alongside the app palette. |
| [Copy Confirmation](copy-feedback/) | Hannah | Temporarily replace the copy glyph with a check mark after a successful copy. |
| [Popup Shade](popup-shade/) | Hannah | Dim the parent window while a popup is active and restore it when the matching popup closes. |
| [Scroll Selection Into View](scroll-selection/) | Hannah | Adjust list offset just enough to keep the selected row visible. |
| [Popup Wheel Forwarding](popup-wheel/) | Hannah | Route mouse wheel messages into the open owner-drawn list. |
| [Status Pill](status-pill/) | Hannah | Draw a compact colored dot and label that update with application state. |
| [Draggable Title Label](title-drag/) | YT-Duo | Begin a native drag on a primary press over the title without stealing button clicks. |
| [Content-Driven Window Height](content-height/) | YT-Duo | Adapt the native window to content while respecting a monitor-based height limit. |
| [Monitor Work Area](monitor-work-area/) | YT-Duo | Get the usable physical bounds of the monitor containing a Tk window, excluding reserved desktop space. |
| [Logical Monitor Height](logical-height/) | YT-Duo | Convert physical monitor height into Tk layout units using the current window scale. |
| [Caption Hit Testing](caption-hit-test/) | YT-Duo | Identify the draggable title strip in a custom Windows frame while keeping controls interactive. |
| [Linked Time Fields](linked-times/) | YT-Duo | Move the end clock when the start catches it and flag invalid time ranges. |
| [Merged Media Verifier](media-verifier/) | YT-Duo | Inspect the result with ffprobe and check its actual streams against the selection. |
| [Download History Lookup](download-history/) | YT-Duo | Look up an item with its stream selection before repeating a completed transfer. |
| [Orphan File Sweep](orphan-sweep/) | YT-Duo | Identify leftovers from interrupted work in managed download directories. |
| [Quality Choice Builder](quality-choices/) | YT-Duo | Derive available video heights from format metadata for a quality selector. |
| [Settings Location Migration](settings-migration/) | YT-Duo | Copy recognized legacy settings into a new location without overwriting current preferences. |
| [Direct Upload Client](direct-upload/) | Quick-Drop-11 | Hash the file in the browser, reserve an upload through the API and confirm completion after transfer. |
| [Banner Cropper](banner-crop/) | YakKeeper | Check image type and size, decode in the browser and scale to cover a 1200 × 400 canvas. |
| [Utility Class Merger](utility-classes/) | Sprinkle | Combine conditional CSS classes and resolve competing Tailwind utilities in a single helper. |
| [Desktop Preload Bridge](desktop-preload/) | OmniView | Expose named renderer operations through contextBridge and keep raw Electron IPC inside the preload script. |
| [Desktop Support Links](desktop-support-links/) | OmniView | Open fixed project and discussion URLs through the Electron main process from a renderer action. |
| [Recent File Persistence](recent-file-persistence/) | OmniView | Write history through a temporary file and rename it to protect the previous list. |
| [File-Specific Draft Key](draft-filename/) | OmniView | Derive a stable draft filename from the normalized document path instead of embedding that path in the name. |
| [Draft Directory Pruning](draft-retention/) | OmniView | Reconcile saved drafts and interrupted writes on disk. |
| [Text Encoding Probe](text-encoding-probe/) | OmniView | Recognize UTF-16 text before applying a binary-file heuristic. |
| [Document Type Probe](document-type-probe/) | OmniView | Infer a viewer type from the file signature when the extension alone is unreliable. |
| [Document HTML Sanitizer](document-html-sanitizer/) | OmniView | Apply a restricted DOMPurify policy to rendered markup and block active document elements. |
| [Current PDF Page Tracker](current-pdf-page/) | OmniView | Use binary search on page positions to update the current page while scrolling. |
| [Visible Page Render Queue](visible-page-render-queue/) | OmniView | Prioritize PDF pages near the viewport and drain pending work asynchronously. |
| [ZIP Entry Expansion Limit](zip-entry-limit/) | OmniView | Reject a selected entry whose declared expanded size exceeds the document budget. |
| [Recent Document Menu](recent-document-menu/) | OmniView | Maintain a stored list of recently opened files with a clear-history action. |
| [Child Process Cancellation](process-cancellation/) | PyPack | Stop the active subprocess tree when a user cancels an installation. |
| [Compact Package Index](package-index/) | PyPack | Store searchable package names in a flat structure with prefix buckets for candidate lookup. |
| [Streaming Package Index](streaming-index/) | PyPack | Read package names incrementally from a Simple API HTML index without loading the entire page. |
| [Batch Version Lookup](batch-versions/) | PyPack | Inspect installed versions for multiple packages as a group to avoid repeated interpreter calls. |
| [Windows DPI Initialization](dpi-initialization/) | PyPack | Request DPI awareness before building the Tk interface to improve scaling on high-density screens. |
| [Tk Worker Event Pump](tk-event-pump/) | PyPack | Poll background results from the GUI loop so worker work stays separate from widget updates. |
| [Virtual Environment Creator](virtual-environment/) | PyPack | Create an isolated Python environment and locate its interpreter for later package operations. |
| [Atomic JSON Settings](atomic-settings/) | Cosplay | Write JSON through temporary storage before replacing the active configuration. |
| [Corrupt Settings Backup](corrupt-settings/) | Cosplay | Preserve an unreadable configuration separately so recovery can start without losing the original. |
| [Transport Heartbeat](transport-heartbeat/) | J.E.A.N. | Track the latest activity and report how long a connection has been silent. |
| [Windows Argument Quoting](windows-arguments/) | J.E.A.N. | Preserve empty arguments, embedded quotes and trailing backslashes when building a native process command line. |
| [Windows Environment Block](windows-environment/) | J.E.A.N. | Produce an ordered UTF-16 environment block with the terminator expected by Windows process creation. |
| [Capture Retention Ledger](capture-retention/) | J.E.A.N. | Reconcile the manifest against owned captures before applying retention rules and preserve manually kept files. |
| [Recoverable Workspace Trash](workspace-trash/) | J.E.A.N. | Move a workspace item into managed storage with a restore path. |
| [Spoken Task Controls](spoken-controls/) | J.E.A.N. | Accept a small set of exact spoken commands only while a task is active. |
| [Decision Audit Record](decision-record/) | J.E.A.N. | Build a structured event from a policy decision with optional task, working directory and outcome fields. |
| [Saved Layout Validator](saved-layout/) | LearningEdge | Restore a panel tree only when its structure and pane membership are valid. |
| [Panel Docking](panel-docking/) | LearningEdge | Remove a pane and reinsert it beside a target using the selected edge. |
| [Split-Pane Geometry](pane-geometry/) | LearningEdge | Convert nested split fractions into rectangles for visible panels. |
| [Measured Text Wrapping](measured-wrap/) | LearningEdge | Break text using measured glyph widths and split a token when it cannot fit on one line. |
| [Narration Partitioner](narration-parts/) | LearningEdge | Split narration across several visual parts to keep text aligned with paginated scenes. |
| [Typed Tauri Command Bridge](tauri-command/) | LearningEdge | Lazy-load Tauri core and invoke a named Rust command with typed frontend results. |
| [Local Media URL Adapter](local-media-url/) | LearningEdge | Convert a native file path into a webview media URL only when the Tauri runtime is present. |
| [Scene Coverage Validator](scene-coverage/) | LearningEdge | Check scene IDs and source references for structural gaps before rendering generated material. |
| [Bundled Tool Locator](bundled-tool/) | LearningEdge | Search expected sidecar locations for a packaged executable. |
| [Source Path Exclusions](source-path-exclusions/) | CodeWeb | Remove ignored folders and files before parsing a project tree. |
| [Source Offset Locator](source-offset-locator/) | CodeWeb | Index line starts once and use binary search to convert parser offsets into line numbers. |
| [Relative Import Resolver](relative-import-resolver/) | CodeWeb | Try candidate extensions and local paths to connect an import to a tracked file. |
| [Python Import Resolver](python-import-resolver/) | CodeWeb | Map Python package and module names to candidate source files. |
| [HTTP Route Extractor](http-route-extractor/) | CodeWeb | Identify server route declarations and retain their source location for inspection. |
| [Frontend Call Finder](frontend-call-finder/) | CodeWeb | Extract frontend API call sites and the paths they request from source text. |
| [Dropped Directory Reader](dropped-directory-reader/) | CodeWeb | Convert a browser file or directory drop into relative-path records for local processing. |
| [Parser Worker Cancellation](parser-worker-cancellation/) | CodeWeb | Cancel an earlier parser worker when a new document is selected and handle fallback parsing. |
| [Graph Lookup Indexes](graph-lookup-indexes/) | CodeWeb | Build reusable node and edge lookup tables for traversal and filtering. |
| [Node Collision Resolver](node-collision-resolver/) | CodeWeb | Separate overlapping graph nodes using their displayed dimensions. |
| [Graph Fingerprint](graph-fingerprint/) | CodeWeb | Derive a document identifier for associating saved view state with the correct graph. |
| [Floating Panel Placement](floating-panel-placement/) | NetCroc | Anchor a compact panel to an edge or a saved position inside the chosen monitor. |
| [Screen Edge Trigger](screen-edge-trigger/) | NetCroc | Detect a pointer entering a narrow edge zone while ignoring points outside the selected monitor. |
| [Maximize and Restore Toggle](maximize-restore/) | NetCroc | Save the previous Tk geometry, fill the current monitor work area and switch the maximize glyph on restore. |
| [Tk Title Bar Controls](tk-title-controls/) | NetCroc | Wire close, minimize and tray buttons to separate handlers and keep the surrounding header draggable. |
| [Close to Tray Preference](close-to-tray/) | NetCroc | Choose between hiding and quitting when the user closes the window. |
| [Conditional Update Button](conditional-update-button/) | NetCroc | Show a sidebar update button only when the release check reports a newer version. |
| [Tk GitHub Sidebar Button](github-sidebar-button/) | NetCroc | Open the configured repository in the default browser from a star button above the version label. |
| [Plain-Language Error Summary](error-summary/) | NetCroc | Map technical failures to a short title and user-facing explanation while keeping details available. |
| [Resolver Comparison](resolver-comparison/) | NetCroc | Shuffle repeated DNS measurements and rank by failure count before median latency. |
| [Baseline Health Check](baseline-health-check/) | NetCroc | Check connectivity and snapshot the adapter before attempting a settings change. |
| [Data Precision Notice](precision-notice/) | NetCroc | Tell the reader when a chart includes coarse legacy records or minute buckets. |
| [Usage CSV Export](usage-csv/) | NetCroc | Write queried usage records to a CSV file for a chosen time range and grouping. |
| [Calendar Label Spacing](calendar-labels/) | 4Raisan | Keep the newest month visible and leave enough horizontal space between earlier labels. |
| [Daily Series Validator](daily-series/) | 4Raisan | Reject gaps, duplicate dates, weekday mismatches and negative counts in a contribution calendar. |
| [Durable Single-File Write](durable-write/) | 4Raisan | Flush and sync a temporary file in the target folder before replacing the destination. |
| [SVG Grid Consistency Check](svg-grid/) | 4Raisan | Compare cell positions and contribution levels with expected calendar data. |
| [HTTPS Link Validator](https-link/) | Portfolio | Require HTTPS and escape the URL before embedding it in generated page markup. |
| [Visibility-Aware Animation Loop](visible-animation/) | Portfolio | Start a frame only for a visible scene in an active tab and resume on visibility changes. |
| [High-DPI Canvas Budget](canvas-density/) | Portfolio | Scale the backing canvas to device density with a cap of 2× to limit pixel work. |
| [Repeatable Landscape Variation](landscape-variation/) | Portfolio | Seed a small visual randomizer so a procedurally drawn scene stays consistent across redraws. |
| [Label Conflict Cleaner](label-conflict-cleaner/) | DisasterWatch | Remove blank examples, conflicting labels and duplicate texts and record how many rows each rule removed. |
| [Repeatable Stratified Split](stratified-split/) | DisasterWatch | Use a fixed seed and label proportions to create comparable train, validation and test sets. |
| [Validation Blend Selector](validation-blend-selector/) | DisasterWatch | Score candidate weights on validation predictions and retain the score table with the chosen weight. |
| [Single-Item Inference Timer](single-item-inference-timer/) | DisasterWatch | Time repeated individual predictions and report their median separately from training time. |
| [Accuracy Uncertainty Interval](wilson-interval/) | DisasterWatch | Return a Wilson interval for a binomial proportion so small evaluation sets show uncertainty. |
| [Experiment Seed Setup](experiment-seed/) | DisasterWatch | Apply a run seed to Python, NumPy and available PyTorch generators. |
| [Renamed Filter Migration](filter-name-migration/) | Decision-Model-Benchmarks | Translate old model labels when loading saved chart settings so prior selections remain usable. |
| [Ordered Comparison Filter](ordered-comparison-filter/) | Decision-Model-Benchmarks | Resolve selected rows in a stable user-defined order across multiple result sets. |
| [Missing Chart Metrics](chart-missing-metrics/) | Decision-Model-Benchmarks | Skip observations without both requested values and show an explicit empty chart state. |
| [Chart Range Padding](chart-range-padding/) | Decision-Model-Benchmarks | Give axes a minimum margin even when measured values have little spread. |
| [Graph Node Removal](graph-node-removal/) | Smart-City-Algorithms | Remove a location and clean up incoming adjacency references in the same operation. |
| [Breadth-First Traversal](breadth-first-traversal/) | Smart-City-Algorithms | Visit reachable neighbors once using a queue and visited set. |
| [Ordered Tree Deletion](ordered-tree-deletion/) | Smart-City-Algorithms | Preserve search-tree ordering when deleting a node with zero, one or two children. |
| [Matched Sort Timing](matched-sort-timing/) | Smart-City-Algorithms | Clone one input for each algorithm and time the sorts separately. |
| [Path Field Placeholder](path-field-placeholder/) | Git-Mate | Restore a hint on blur. |
| [Minimum-Value Stepper](minimum-value-stepper/) | Git-Mate | Change a read-only display with plus and minus controls and stop decrementing at one. |
| [Conditional History Button](conditional-history-button/) | Git-Mate | Enable the history action when its prerequisite holds. |
| [Bounded Image Navigation](bounded-image-navigation/) | Tkinter-GUI-making- | Move the current image index without crossing the first or last entry. |
| [Tk Window Icon](tk-window-icon/) | Tkinter-GUI-making- | Set a window icon from an ICO asset. |
| [Message Severity Dialogs](message-severity-dialogs/) | Tkinter-GUI-making- | Choose native information, warning or error dialogs according to the action result. |
| [Fixed-Width Input Display](fixed-width-input-display/) | tkinter_Calculator_project01.py | Keep the full input buffer while displaying only the last 20 characters. |
| [Data-Driven Keypad](data-driven-keypad/) | tkinter_Calculator_project01.py | Build button labels and grid coordinates from a small table so layouts can change independently of actions. |
| [Paired Input Processing](paired-input-processing/) | py-Tricks | Parse two integer lists and apply a function pairwise. |
| [Elapsed-Time Display](elapsed-time-display/) | py-Libraries | Measure an operation using a performance counter and format the result to two decimal places. |
| [Default Browser Action](default-browser-action/) | py-Libraries | Open a configured help or documentation URL with the platform browser. |
| [Active Work Close Guard](active-close-guard/) | YT-Duo | Cancel a native window close while a job is active and save state when it is safe to exit. |
| [Unsaved Editor Warning](editor-warning/) | RaisanWall | Ask before discarding a dirty form and guard browser navigation while the editor is open. |
| [Create or Edit Submitter](record-submit/) | RaisanWall | Select POST or PATCH and the corresponding resource path from whether an existing record is being edited. |
| [Rounded Native Window Region](rounded-window/) | NetCroc | Apply a round-rectangle region after a size change and release the GDI object if Windows rejects it. |
| [Viewer-Only Text Selection](viewer-selection/) | OmniView | Read selected editor or document text while excluding content outside the viewer and code line decorations. |
| [Segmented Clock Stepping](clock-stepping/) | YT-Duo | Increment hours, minutes or seconds with carry through a bounded total-seconds value. |
| [Saved Graph View Repair](graph-view-repair/) | CodeWeb | Validate restored graph settings and discard filters that no longer correspond to the current document. |
| [ANSI Terminal Output Cleaner](ansi-cleaner/) | YT-Duo | Remove ANSI terminal formatting from captured command output. |
| [Audio Stream Quality Selector](audio-selector/) | YT-Duo | Select an audio-only stream that meets the requested delivery policy. |
| [Desktop and Browser Download Adapter](download-adapter/) | OmniView | Save a file through a desktop bridge or a browser download. |
| [Common Directory Detector](common-directory/) | CodeWeb | Find the shared parent directory of normalized source paths. |
| [Database Model and Schema Extractor](schema-model-extraction/) | CodeWeb | Locate model declarations and table definitions in source text. |
| [Package Dependency Extractor](package-dependencies/) | CodeWeb | Read package dependencies and retain the manifest group for each entry. |
| [Graph Document Validator and Normalizer](graph-document-normalization/) | CodeWeb | Validate graph records and normalize nodes and edges for display. |
| [Graph Search and Visibility Filter](graph-visibility-filter/) | CodeWeb | Filter graph nodes by search text, category and focus. |
| [Automatic Graph Layout Engine](automatic-graph-layout/) | CodeWeb | Calculate initial graph positions while respecting saved layout information. |
| [Calendar and Rolling Periods](period-calculator/) | NetCroc | Convert calendar and rolling period choices into concrete time ranges. |
| [Human-Readable File Size](file-size/) | YT-Duo | Format byte counts in readable units with consistent precision. |
| [Hardware Profile Resolver](hardware-profile/) | PLATTERIQ | Match a device model against ordered rules and fall back to a broader class when no rule matches. |
| [Visible Range Selection](visible-range/) | Vision | Extend a selection in filtered display order and end incomplete gestures on pointer cancellation. |
| [ZIP Manifest Identity](zip-manifest/) | Vision | Recognize a previously opened archive by entry names, sizes and CRCs without reading every body. |
| [Transcript Selection Policy](transcript-choice/) | Vision | Rank candidate text files using a saved choice, conventional filenames and the archive name. |
| [Attachment Lookup Index](attachment-index/) | Vision | Match normalized paths first, accept unique basenames and flag ambiguous files for review. |
| [Wishlist Reconciliation](wishlist-sync/) | Steama | Compare remote membership with local categories and preserve user organization. |
| [Currency-Aware Catalog Refresh](catalog-refresh/) | Steama | Reuse fresh product metadata across accounts and refresh when the price currency changes or the record expires. |
| [Historical Low Alert Rule](historical-low/) | Steama | Check that a discounted offer meets its previous low before alerting. |
| [Persistent Alert Cooldown](alert-cooldown/) | Steama | Consult delivery history before repeating an alert for the same recipient and product. |
| [Selectable Catalog Sorting](catalog-sort/) | Steama | Switch between user order, discount and price without losing manual positions. |
| [Basket Savings Summary](basket-savings/) | Steama | Aggregate list prices, sale prices and savings for a single currency. |
| [Bounded Drawing History](drawing-history/) | WB_Cam | Limit stored canvas snapshots and discard redo history after a new drawing action. |
| [Mirrored Camera Coordinates](camera-coordinates/) | WB_Cam | Map camera points to a mirrored, aspect-filled display while accounting for cropping. |
| [Stroke Hit Testing](stroke-hit/) | WB_Cam | Pick the topmost stroke by measuring point-to-segment distance including stroke width and dots. |
| [Cursor-Centered Pan and Zoom](anchored-zoom/) | WB_Cam | Keep the board point under a cursor or moving pinch midpoint stable while clamping zoom. |
| [Circular Hue Comparison](hue-distance/) | WB_Cam | Convert RGB samples to HSV and compare hues correctly across the red boundary. |
| [Staggered Scene Entrances](scene-entrances/) | MotionGraphics | Give text and layers independent delays and easing from one scene clock. |
| [Seekable Scene Timeline](scene-timeline/) | MotionGraphics | Map an absolute playback position to a scene and local time for scrubbing or rendering. |
| [Deterministic Frame Capture](frame-capture/) | MotionGraphics | Seek by frame number and allow the browser to repaint before capturing each frame. |
| [Tri-State Bulk Selection](bulk-selection/) | Codex Model Atlas | Keep a master checkbox in sync with none, some or all eligible rows. |
| [Token Cost and Turn Budget](token-budget/) | Codex Model Atlas | Apply separate token rates to estimate the cost of one turn and how many fit a budget. |
| [Relative Comparison Bars](comparison-bars/) | Codex Model Atlas | Scale bar lengths against a shared maximum so values remain comparable across rows. |
| [Storage Category Mapper](storage-category/) | Nivini | Group disk usage by extension and special filenames, retaining an unknown category. |
| [Streaming Largest Files](largest-files/) | Nivini | Keep only the largest N files during a directory walk instead of sorting every path. |
| [Folder Size Rollup](folder-rollup/) | Nivini | Accumulate file counts, folder counts and bytes from children to parents after a scan. |

## Not extracted yet

- [Download manager](download-manager/)
