# c6s

[c6s](https://c6svault.com) is a password manager that lets an agent use a secret without
seeing it. The agent finds an item by name and asks to run one exact command. You see the
command and the secrets it wants on your iPhone, and approve or reject it. An approved command
runs once.

c6s is in beta.

## What you need

- The c6s app on an iPhone, where you make your account and approve requests. During the beta,
  it comes with a TestFlight invitation.
- The c6s command line tool, v0.21 or newer, on the computer where the agent works: a Mac with
  Apple Silicon, or Ubuntu x86_64 (preview).

```sh
brew install c6svault/tap/c6s
c6s login
c6s device enroll
```

The plugin has only instructions. It installs nothing, and without the command line tool it
can't do anything. It doesn't work in a chat or cloud session that can't run programs on your
computer.

## Try it

- "Set up c6s on this computer."
- "Deploy with the API token from my c6s vault."
- "Save the new database password in c6s, in the Work group."
- "Which of my c6s items have no group yet?"
- "Sign the build with the certificate in our organization's vault."

## Skills

| Skill | What it does |
| --- | --- |
| `setup` | Installs the command line tool after you agree, connects an account, finds problems |
| `find` | Finds items, fields and files without reading their values |
| `organize` | Creates, changes, groups, moves and shares items, and uploads files |
| `request` | Asks for your approval of one exact command |
| `run` | Runs an approved command once |
| `otp` | Puts a one-time code into an approved command |
| `codes` | Reads one-time codes for a limited time after your approval, to type into a form |

## What the agent can see and do

- It sees the names of your items, fields, files, vaults and organizations, and the output of
  the commands it runs. c6s removes the exact secret from that output, but a program could still
  change a secret or send it somewhere. Read the command before you approve it.
- It doesn't see passwords, keys or files. With `codes`, it sees the current one-time code until
  the time you approved is over, and never the setup key.
- It can create, change and delete items when you ask. Some changes need no approval on the
  iPhone, above all in an organization's vault.
- No skill can approve a request.

## Network and data

The plugin has no server, hook or telemetry of its own. The command line tool talks to
`api.c6svault.com` over HTTPS, and signing in opens your browser. Your vault is encrypted on
your devices, and the service can't read it. See the
[privacy policy](https://c6svault.com/privacy/) and the [terms](https://c6svault.com/terms/).

## Help

[Support](https://c6svault.com/support/), or an issue in
[feedback](https://github.com/c6svault/feedback/issues/new/choose) without secrets or
unredacted logs. Report a vulnerability as the
[security policy](https://github.com/c6svault/.github/blob/main/SECURITY.md) says.

## License

MIT, for the skills. The c6s apps, command line tool and service have their own terms.
