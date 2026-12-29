# What stays where

With a Mac-local agent, the authoritative Hermes history, memory/preferences, OpenCode history and project files are stored on your Mac. The inference workstation receives the prompt context, tool results and other content the agent sends for generation. It can hold runtime logs, model caches, swap, backups or other retained copies depending on its configuration. **This is not zero-retention hosting**, and the host administrator has privileged access.

The owner should provide an inference-only Tailscale grant and a dedicated revocable key/session namespace. That access should deny owner dashboards, SSH, raw model ports, other members' dashboards and management routes. Your model key must not expose the owner's tools, filesystem, GPT broker, email or cloud credentials.

Local coding tools run as your Mac account. Approval prompts and instructions are not an operating-system security boundary. Read proposed shell commands, keep sensitive files outside the project and avoid running unfamiliar downloaded code. Mac review mode is not a host-enforced read-only filesystem.

Keep your own dashboard credentials, Tailscale login and model key separate. Store the key only in the local private key file/configuration mechanism. Don't put it in chat, command-line arguments, screenshots, Git or room messages. Use your Mac's normal disk encryption and backups as appropriate.

When leaving: the owner revokes the endpoint key and Tailscale grant; remove any room/repository access separately. Revocation blocks future access but does not erase prior copies. You retain your local files and histories. Ask the host owner about its retention policy before sending sensitive data.
