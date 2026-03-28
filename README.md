# DEXBot Integration for Nanobot

This is a complete plugin that supercharges your BitShares `nanobot` by allowing it to setup, deploy, and manage background DEXBot array workers (Market Makers) completely natively through conversational AI. 

Because we bypass PM2 and interactive system passphrases for agent-controlled background orchestration, a few setup steps are required.

## Installation Kit

### 1. Download DEXBot
Download or duplicate the `DEXBot2-main` engine into a new `dexbot/` folder in the root of your nanobot trajectory:

```bash
git clone https://github.com/froooze/DEXBot2.git dexbot
cd dexbot
npm install
```

### 2. Apply Security Patch to `bot.js`
In order for the AI to securely launch the bot in the background without getting stuck waiting for an interactive terminal master password, we instruct DEXBot to look for the secret via an injected environment variable first.

Open `dexbot/bot.js`.
Find the `async function getPrivateKeyForAccount(accountName)` (around line 122). 
Insert this check at the very top of that function:

```javascript
async function getPrivateKeyForAccount(accountName) {
    if (process.env.DEXBOT_PRIVATE_KEY) {
        console.log('[bot.js] Loaded private key from environment variable (agent mode)');
        return process.env.DEXBOT_PRIVATE_KEY;
    }
    // ... remaining logic ...
```

### 3. Add Nanobot Tool Schemas
The LLM agent needs the JSON API schemas so it understands how to trigger the Python scripts.
Open your nanobot's `config.json` file. Scroll to the `tools` object and paste the contents of the `config_snippet.json` provided into it. (Be careful with JSON commas).

### 4. Add the Python Tool Logistics
Open your nanobot's `tools/bitshares_tools.py` file. Scroll to the bottom and paste the entirety of the `dexbot_tools.py` file bridging the configuration functions with background system processing.

### 5. Install the Skill Prompt Rules
Finally, copy the `skills/dexbot_worker/` folder provided in this kit directly into your nanobot's `skills/` directory.

```bash
cp -r skills/dexbot_worker ../nanobot-bitshares-wallet/skills/
```

Your nanobot is now fully prepared to manage decentralized exchange market making bots transparently in the background!

## Example Prompts
- "I want to start a 50% mountain bot on the TWENTIX/BTS pool"
- "Set up a grid bot for TWENTIX"
- "Start my TWENTIX grid worker"
- "What is the status of the TWENTIX bot?"
- "Stop the TWENTIX market maker"
