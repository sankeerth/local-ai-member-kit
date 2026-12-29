# Set up your Mac

## 1. Connect your own Tailscale account

1. Install the official [Tailscale Mac app](https://tailscale.com/download/mac).
2. Sign into **your own** account and make sure the app says Connected.
3. Open the owner's machine-sharing invitation while signed into that account. Accept it once.
4. Confirm the shared workstation appears. Do not try SSH: model access deliberately does not include it.

Keep the Tailscale app connected throughout the following steps. The owner must have granted your identity access to your assigned inference port.

## 2. Use Hermes Desktop on this Mac

1. Install Hermes Desktop from the [official Hermes releases](https://github.com/NousResearch/hermes-agent/releases). Use its Apple Silicon/macOS installer; verify the publisher. If already installed, use that installation.
2. Use the agent on **this Mac**, rather than connecting to the owner's remote dashboard. Desktop can be a client for a remote agent too, so check its selected machine/connection before entering settings.
3. Open Settings → Providers → Custom Endpoints → New endpoint.
4. Give it a name such as `Shared local models`.
5. Enter **your assigned full endpoint**. It ends with an assigned port followed by `/v1`. It is not the owner's dashboard URL.
6. Choose **Chat Completions**. Enter your own model key with no quotes, spaces or `Bearer` prefix.
7. Enable model discovery. Choose a discovered current model, rather than pasting a formatted name. Current supported models are `muse-glimmer-1.5-30b` and `inkling-2-mini`; the endpoint may make only some available.
8. Use **Auto** context. The server advertises its configured capacity; typing a larger number cannot increase it.
9. Test with the key filled in, then Save. A blank key field after saving may mean the app hides the saved key; it does not by itself mean the key was lost.
10. Start a new chat and ask `What is 9 + 4? Answer with the number only.` Confirm a full answer.

**Check:** the selected machine is your Mac, the custom endpoint is active, the chosen model is current, and reopening the chat retains your message. There is no need to sign into the workstation owner's Hermes account.

For an existing chat, open its model selector, refresh if necessary, select an available model and choose its thinking level. The next turn uses the new selection; an already-running job keeps its captured settings. Increasing effort is not a guarantee of better answers.

## 3. Add terminal coding with OpenCode

Skip this if you only want chat. With this kit extracted to Downloads, open Terminal in the kit's `mac` folder, then run:

```sh
python3 install.py
```

The script asks for your assigned endpoint and hidden API key. It checks discovery first, downloads the pinned official OpenCode executable if needed, checks its checksum and installs the six included procedural skills. No sudo is used. Existing dedicated key/binary files are reused; configuration backups are kept locally. If Python 3 is missing, install it from [python.org](https://www.python.org/downloads/macos/), then reopen Terminal.

Create a small test project and start OpenCode:

```sh
mkdir -p ~/HermesProjects/first-check
~/.local/bin/ai-code ~/HermesProjects/first-check
```

Ask it to create `hello.py` with `print("Hello")` and run it. Approve only the expected file/command operations. Confirm the file is in this project and its output is `Hello`.

Use `/models` to choose the available model and thinking variant. Use `/sessions` to reopen a saved coding conversation. Direct OpenCode and Hermes have separate chats, even when they use the same project. Keep one active coding session for this dedicated setup.

Your coding state is under `~/.local/share/ai4000-code`; projects are under `~/HermesProjects`. Review mode on a Mac is **not** an operating-system-enforced read-only boundary. Tools run as your account and can reach files/network that your account can access, subject to tool approvals.

## 4. Optional: let Hermes delegate to OpenCode

Direct terminal coding does not require this step. Do it only after confirming the matching Hermes CLI and the home/profile used by the Desktop app. Do not install a second agent just to get a command named `hermes`.

Check:

```sh
command -v hermes
```

If that command is missing, keep using direct OpenCode and use Hermes's own runtime/installation instructions to identify its managed CLI. If the CLI is present, confirm it belongs to the same local Desktop agent. The following example applies only when that agent's actual home is `~/.hermes`:

```sh
python3 install.py --enable-hermes-worker --hermes-home ~/.hermes
```

This backs up/replaces only the named coding plugin, runs Plugin Doctor and enables it in that explicit home. It does not rewrite Hermes's provider settings. Restart the matching agent when idle.

In Hermes, explicitly ask: `Use OpenCode in ~/HermesProjects/handoff-check. Create hello.py printing Hello and run it. Report the selected model, thinking level, file path and result.` Create the named project directory first. Confirm the handoff actually occurred and the local file exists. The worker inherits the chat's model/effort unless you explicitly override either. A running job does not change model midway when you change the chat selector.

Mac tool approval prompts can require the interactive OpenCode terminal. Do not enable unattended tools to make an approval error disappear. This Mac worker retains a ten-minute non-interactive job limit; it is separate from the owner's asynchronous desktop worker.
