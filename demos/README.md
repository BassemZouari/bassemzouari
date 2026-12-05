# Engineering demonstrations

Four reproducible evaluations of the selected projects, performed on 2026-12-05 using fictional data and disposable workspaces. These demonstrate bounded behavior, not general production readiness. No personal conversations, accounts, browser profiles or workspace catalogs are included.

## AI-First Filesystem — native Git worktree discovery

**Scenario:** a fictional repository has a main checkout and a linked worktree. A caller requests context for the linked checkout and audits the declared registry.

Source: [9020950](https://github.com/bassemzouari/AI-First-Filesystem/tree/9020950cd65f5ccbc822ff2965411c5de3573198) · [Project documentation](https://github.com/bassemzouari/AI-First-Filesystem#readme)

From the repository root in PowerShell, with Python 3.12+ and compatible Git for Windows, use a new temporary directory:

~~~powershell
$demo = Join-Path ([IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
python -I -B build.py "$demo.pyz"
python -I -B examples/make_demo.py $demo
python -I -B "$demo.pyz" --config "$demo/registry.json" context git.sample --checkout "$demo/task"
python -I -B "$demo.pyz" --config "$demo/registry.json" audit
~~~

Observed values (selected fields from actual JSON):

| Context | Result |
| --- | --- |
| id | git.sample |
| branch | demo-task |
| role | linked-worktree |
| entry_points | README.md |
| catalog_worktree_count | 2 |
| status | live-identity-verified-metadata-only |
| authorized | false |

The audit returned exit code 0, status no_new_drift_observed, one configured identity, two native registrations, zero findings and zero errors.

**What this demonstrates:** native Git identity checks and explicit read-only workspace context. It does not establish write authority or inspect file contents. The synthetic fixture generator is a separate, intentionally writing tool.

## ExtensionOps — transactional deployment qualification

**Scenario:** a disposable Edge integration validates staged activation, recovery and subsequent deployment.

Source: [87b6118](https://github.com/bassemzouari/ExtensionOps-Public/tree/87b61189aaa6fc7aa0f0b8c61b1ee9132a7f0df4) · [Hosted Windows CI evidence](https://github.com/bassemzouari/ExtensionOps-Public/actions/runs/47536057865) · [Architecture](https://github.com/bassemzouari/ExtensionOps-Public/blob/main/docs/architecture.md)

The linked run completed successfully. Selected actual CI step outcomes:

| Verification | Outcome |
| --- | --- |
| Disposable Edge integration | Success |
| Transactional deployment integration | Success |
| Nested classic worker transactional deployment | Success |
| Installed release integrity, repair and execution reconciliation | Success |
| Shared runtime state upgrade and rollback | Success |
| Recover rejected migration with compatible fallback | Success |

The [transactional integration fixture](https://github.com/bassemzouari/ExtensionOps-Public/blob/87b61189aaa6fc7aa0f0b8c61b1ee9132a7f0df4/tests/e2e/transactional_deployment.py) checks verified commits, recovery completion and worker behavior using disposable state. Reproduce in a dedicated Windows environment using the prerequisites and sequence in the [pinned CI workflow](https://github.com/bassemzouari/ExtensionOps-Public/blob/87b61189aaa6fc7aa0f0b8c61b1ee9132a7f0df4/.github/workflows/ci.yml).

**What this demonstrates:** integration evidence for a specific tested configuration, not a fresh local deployment, a guarantee for every browser configuration, or broad release qualification.

## ChatArchive — offline conversation processing

**Scenario:** import one fictional conversation about lexical analysis, verify the snapshot, search its contents and export the selected record.

Source: [606aaca](https://github.com/bassemzouari/ChatArchive/tree/606aacab02756cf0df1fbdf9a415c21b7d6350f1) · [Offline CLI guide](https://github.com/bassemzouari/ChatArchive/blob/main/docs/OFFLINE_CLI.md)

From the pinned source checkout, use the project's locked dependencies and Node.js 24. A minimal fixture generator is provided [here](make-chat-fixture.py).

~~~powershell
npm ci --ignore-scripts
npm run build:offline
$demo = Join-Path ([IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
New-Item -ItemType Directory $demo | Out-Null
# Replace this with the path to the downloaded fixture generator.
$generator = Read-Host "Absolute path to make-chat-fixture.py"
python -I $generator "$demo/synthetic.zip"
node dist/offline/cli.mjs import "$demo/synthetic.zip" "$demo/snapshot"
node dist/offline/cli.mjs verify "$demo/snapshot"
node dist/offline/cli.mjs search "$demo/snapshot" --query "lexical analysis"
node dist/offline/cli.mjs export "$demo/snapshot" --output "$demo/output.json"
node dist/offline/cli.mjs import "$demo/synthetic.zip" "$demo/snapshot"
~~~

The local run used cached locked dependencies and Node.js 24.22.3. Selected actual results:

| Operation | Observed result |
| --- | --- |
| Import | valid = 1; incomplete, invalid, unsupported, duplicate, conflict = 0 |
| Verify | valid = 1; incomplete, invalid, unsupported, duplicate, conflict = 0 |
| Search | count = 1 |
| Export | count = 1; messageId = message-fixture |
| Repeat import | unchanged = true |

**What this demonstrates:** local source reconciliation, search, export and repeat-import behavior on a synthetic fixture. It does not establish completeness of a real account export or live provider compatibility.

## Conversation Relay — deterministic extension packaging

**Scenario:** build the same committed source twice into independent directories; compare both artifact and archive SHA-256 values.

Source: [31d31ae](https://github.com/bassemzouari/ConversationRelay/tree/31d31ae20404b2aa3ac7086824f08fb23d3c9277) · [Packaging source](https://github.com/bassemzouari/ConversationRelay/blob/31d31ae20404b2aa3ac7086824f08fb23d3c9277/tools/package.py)

~~~powershell
$demo = Join-Path ([IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
python -I tools/package.py --target managed --out "$demo/build-a"
python -I tools/package.py --target managed --out "$demo/build-b"
~~~

Both builds produced the following matching receipt values:

| Field | Value |
| --- | --- |
| Product version | 0.2.0-dev.8 |
| Chromium manifest version | 0.2.0.8 |
| Channel / target | dev / managed |
| Files | 139 |
| Archive SHA-256 | a082fcdaa04ba25695a182a2d235d9d7f232ff38e5c7556b80ff64c7102e7faa |
| Artifact SHA-256 | 43ab7aec25d1bdc0cd56ffc1e1c79b9d97808c821349eb11cfa3614f5defff54 |

**What this demonstrates:** reproducible packaging of a committed source tree. No signed-in browser or conversation was used. This is not a test of live continuation, recognition accuracy or delivery recovery.
