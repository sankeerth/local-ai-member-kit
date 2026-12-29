# Check a connection without exposing secrets

From the kit's `mac` folder:

```sh
python3 install.py --check-only
```

Enter your assigned endpoint and hidden key if requested. This performs authenticated model discovery only; it does not install software, modify settings or generate an answer. Existing key files are reused. Share only the status and discovered model names, never the key.

| Symptom | Check |
|---|---|
| Timeout / workstation not visible | Both Tailscale apps connected; invitation accepted; owner has granted your exact model port |
| HTTP 401 | Dedicated key belongs to this endpoint; no quotes, whitespace or `Bearer` prefix |
| HTTP 404 | Full HTTPS URL includes your assigned port and ends `/v1`; no extra `/models` or chat path |
| HTTP 409 / parked Qwen | Select discovered Glimmer or Inkling in the existing chat; don't silently substitute models |
| HTTP 400 / model name rejected | Choose from discovery; avoid invisible copied characters; use Chat Completions |
| Discovery works, chat fails | A listing is not inference acceptance; try one short new chat and share time/model/error code with owner |
| Old model in a saved chat | Refresh and explicitly change the chat's selected model; refreshing visibility alone does not switch it |
| Key field blank after Save | Some builds hide saved keys. Test while the key is filled in; don't assume blank means deleted |
| OpenCode installer says busy | Close/finish its current session; do not kill or overwrite active work |
| Phone cannot connect | Conduit must use your Mac dashboard, not the workstation model endpoint; Mac must be awake |
| Hermes worker tool missing | Verify matching runtime/home, plugin enabled, Doctor passed and idle restart completed |
| Tool approval stops a job | Use the interactive OpenCode terminal; review the action instead of enabling unattended execution |
| Long Mac worker fails near ten minutes | Its non-interactive wrapper has a ten-minute limit; split/checkpoint work or use the direct terminal; don't assume owner desktop async policies apply |

Do not repeatedly resubmit a slow task. Save its visible job/session ID, timestamp and model, then inspect status or ask the owner. Never send raw configuration, private logs or histories as a first diagnostic.
