# Wait for the owner's decision

| The user wants | Do |
| --- | --- |
| To send a request and come back later | Create it, report ID and expiry, stop |
| To know the decision | `c6s --profile PROFILE request wait REQUEST_ID --json` |
| The command to run after the approval | `c6s --profile PROFILE request wait REQUEST_ID --execute --json`, through `c6s:run` |
| The state now | `c6s --profile PROFILE request inspect REQUEST_ID --json` |

Use one wait command, not both. Waiting first and running later can use up the time the
command has to start.

## Keep one process

- Tell the user what to approve and until when before you wait.
- Start one wait. If your tool returns a handle while it runs, go back to that handle. Don't
  start a second wait or another request.
- The CLI ends the wait by itself. Give the command enough time to finish after the approval.
  For a request with its own `--approval-ttl`, set `--timeout` to match.
- If you can't keep a process running, report the request ID and stop. Don't build a
  background loop.
- Stopping the wait doesn't reject the request. Once the command has started, stopping it
  doesn't undo what it did.

## Read the result

- After a plain wait, the command can still run only with `grantState: available` and
  `effectiveState: executable`.
- After `--execute`, read `exitCode`: the CLI can succeed while the command failed. Either way
  the approval is used up.
- `outputSuppressed: true` is normal for very short secrets. The output was hidden on purpose.
- With `--json`, a failed wait prints one `request_wait_*` error on stderr. Follow its
  `nextAction`. `executionAttempted: false` speaks only of this wait.
- After a rejection or expiry, stop and say so. Don't ask again by yourself.
- After a timeout or a lost handle, inspect the same request. If it is still pending and
  still wanted, wait again. If the command may have started, don't run it again; say that you
  are not sure.

The MCP server can create, inspect and run requests, but it has no tool that waits. Use the
CLI to wait.
