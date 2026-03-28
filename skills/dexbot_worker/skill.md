---
name: DEXBot Worker Manager
description: An interface to set up, launch, and manage DEXBot market making bots running as background processes.
---

# DEXBot Worker Manager Skill

This skill allows the agent to handle the entire lifecycle around setting up, running, and monitoring DEXBot grid trading bots locally without utilizing PM2 or manual CLI workflows. The agent handles configuration, private key injection, and process execution on behalf of the user.

## Features

### 1. Worker Setup
The agent can query you for market parameters, strategy specifics, bounds, and order sizes to set up a new Grid Market Maker configuration.
- Saves parameters to `dexbot/profiles/bots.json`
- Supports all strategy models implemented in the core DEXBot application

**Triggers**:
- "Set up a grid bot for TWENTIX/BTS"
- "I want to start a 50% mountain bot on the TWENTIX pool"

### 2. Worker Lifecycle Management (Start/Stop)
Once configured, the agent can launch the bot as a background process and inject your private keys securely. 
- You MUST provide the necessary Private Key during the active session when asked or supply an environment alias. The Private Key is NEVER saved to a file natively.
- The agent tracks background process IDs internally to terminate active bots upon request.

**Triggers**:
- "Start the TWENTIX/BTS bot"
- "Stop the TWENTIX market maker"

### 3. Monitoring & Status
The agent can fetch live logs and process states for any actively running daemon or worker bots to ensure smooth operations.

**Triggers**:
- "What is the status of the TWENTIX bot?"
- "Check the logs of the dexbot worker"

---

## Tools Used
- `setup_dexbot_worker`: Writes/updates bot configuration to `profiles/bots.json`
- `start_dexbot_worker`: Spawns the node `bot.js` subprocess
- `stop_dexbot_worker`: Terminates a running worker
- `check_dexbot_status`: Pulls memory or logs to confirm status
