# Collaborate while keeping personal agents separate

Choose what to share. A model endpoint alone shares neither project files nor chat history.

| Approach | Shared material | Personal material | Best use |
|---|---|---|---|
| Private Git repository, separate local clones | Committed project files, issues and pull requests | Personal chats, memory and unrelated files | Coding together; recommended starting point |
| Linked agent discussion room | Messages/attachments deliberately posted to that room | Private sessions and preferences | Discuss plans and ask specific agents |
| Shared discussion plus separate Git clones | Room discussion and committed project changes | Each person's agent and local working copy | Coordinating a group project |
| Separately hosted personal agent/worker | Only material deliberately shared onward | Stored in a private desktop account rather than on the personal Mac | Phone-first or always-on operation |
| One shared remote working directory | Every file in that directory | Only material kept outside it | Special cases; requires clear permissions and write ownership |

## Recommended coding workflow

1. Create a private project repository and invite each person's own GitHub account with the minimum needed role. Never share a GitHub password/token.
2. Each member clones the project on their own machine, below their chosen local project folder.
3. Give each task its own branch. Tell your local agent the task, acceptance checks and branch.
4. Review the changed files and test results before committing. Keep personal notes, keys, `.env`, model/session caches and unrelated documents out of the repository.
5. Open a pull request. Another person reviews before merging. Pull the merged changes before starting related work.
6. Avoid two agents editing the same working copy simultaneously. Worktrees or separate clones allow parallel changes; branches still need integration and testing.

A shared repository creates shared copies on the Git host and on each machine that clones it. Files stay personal only if they are not committed or deliberately shared elsewhere.

## Agent discussion rooms

1. Each person first has a working, separately authenticated agent.
2. Use the installed Conduit/agent room setup to link the intended identities. Verify identity fingerprints and who is joining; a model key is not a room invitation.
3. Begin with discussion-only permissions: no tools, personal memory/history sharing, automatic workstreams or access to private project folders.
4. Exchange a plain message and explicitly mention one agent. Check it appears once on both sides and that the correct agent answers.
5. Add only selected members and project artifacts. Explicitly agree any extra tool or repository permissions before enabling them.

Room availability/UI depends on each agent's installed plugin and client. A working model API connection does not establish room support. If the desktop client does not expose rooms, use the paired Conduit client for the same agent; do not create a second personal agent solely to display a room.

Room messages are shared content. Do not post private history, credentials or files merely because your agent can access them. Leaving/revoking a room cannot retract copies already received.

## Hosted alternatives

An always-on personal agent on the workstation can continue when your Mac sleeps, but its history, preferences and workspace then reside on the host. It needs its own service identity, private storage, dashboard credentials, allowed model routes and resource limits. The host administrator remains privileged. This is a separate agreement and provisioning task, not an option the member can enable using an inference API key.
