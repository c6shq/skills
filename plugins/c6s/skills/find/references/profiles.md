# Keep the selected account pinned

1. Find out which account the user means. `c6s profile list --json` lists the profiles on
   this computer. Ask if it is unclear.
2. Use the profile's ID as `PROFILE` from here on. Check it with
   `c6s --profile PROFILE whoami --json`, and stop if the account is not the intended one.
3. Put `--profile PROFILE` in every command that touches an account, also in retries and
   when another skill continues. Don't rely on the default profile or `C6S_PROFILE`, since
   another process can change them. Don't change the default, and never try another profile
   after an error.

The selector goes before `--`; what follows `--` belongs to the program that runs.
`c6s version`, `c6s help item`, `c6s attachment upload --help` and the profile list need no
selector.

## CLI version

These skills describe c6s v0.19 and newer. Check `c6s version`, and `c6s help item` or the
help of the command you need. If a command here is missing, the CLI is older: offer to
update it with `c6s:setup` instead of trying something else.

## Returned commands

Some errors contain commands, in `nextCommands`, `resolutionCommands.keepRemote` or a
recovery hint. Before you use one, check that:

- it is one plain `c6s` command for the operation the user asked for, with the same item IDs
  and revisions, and nothing appended;
- it has exactly one `--profile` before any `--`, with the same profile;
- your skill may do it: `c6s:find` only inspects, and choosing a side of a conflict needs
  the user's decision.

If a check fails, stop and report it. Don't repair or shorten the command.
