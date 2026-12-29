# Your own assistant, using shared local models

Keep Hermes, OpenCode, chat history and projects on your Mac. The workstation supplies model inference through your own restricted connection. You do not need a cloud AI subscription or the workstation owner's login.

**Start with [Mac setup](MAC.md).** It walks through Tailscale, Hermes Desktop and optional terminal coding. Then use [phone access](PHONE.md) or [collaboration](COLLABORATION.md).

Before starting, obtain these **privately from the owner**:

- A single-use Tailscale machine-sharing invitation for your own Tailscale account.
- Your assigned full model endpoint, including its port and `/v1`.
- Your own model API key. This is separate from Tailscale sign-in and any personal Hermes dashboard password.

Do not borrow another member's key or the owner's password. Being able to see a shared workstation in Tailscale does not grant SSH or access to its personal agents.

**Security boundary:** this kit configures access and local tools; it does not put the Mac agent inside a protected VM. Mac tools run with your account permissions. Use a disposable project copy for unfamiliar code, and review requested actions. Read [the privacy and access limits](PRIVACY.md) before using sensitive files.

This kit supports **Apple Silicon Macs**. A phone connects to your Mac-hosted agent; your Mac must remain awake and online. If you need an agent while your Mac is off, agree a separately hosted private agent with the owner instead.

## Files

- [MAC.md](MAC.md): installation, first chat, model/thinking changes and OpenCode.
- [PHONE.md](PHONE.md): connect your own iPhone to your own Mac agent.
- [COLLABORATION.md](COLLABORATION.md): Git projects, discussion rooms and hosted-worker alternatives.
- [PRIVACY.md](PRIVACY.md): storage, access and inference retention boundaries.
- [TROUBLESHOOTING.md](TROUBLESHOOTING.md): short checks and error explanations.
- `mac/install.py`: interactive OpenCode setup; asks for your assigned endpoint and hidden key, checks authenticated discovery, and verifies the pinned executable download.

The installer needs Python 3. It makes no model-generation calls, uses no administrator password and does not purchase anything. It configures a dedicated local OpenCode installation; it does not download model weights. Read the script before running it. Preserve existing work and close active coding sessions before updating.

Authoritative product references: [Hermes Desktop](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/desktop.md), [OpenCode providers](https://opencode.ai/docs/providers), [Tailscale machine sharing](https://tailscale.com/kb/1084/sharing). This kit targets its included pinned OpenCode configuration; do not assume a future product version has identical settings.
