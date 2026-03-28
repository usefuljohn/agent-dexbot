# ─────────────────────────────────────────────
# DEXBot Worker Plugin Tools
# (Append this to your nanobot/tools/bitshares_tools.py file)
# ─────────────────────────────────────────────

def setup_dexbot_worker(bot_name: str, bot_config: dict) -> dict:
    """Sets up or updates a DEXBot worker configuration in profiles/bots.json."""
    import json
    import os
    
    # Assume PROJECT_DIR is defined globally in bitshares_tools.py 
    dexbot_dir = os.path.join(PROJECT_DIR, "dexbot")
    profiles_dir = os.path.join(dexbot_dir, "profiles")
    bots_file = os.path.join(profiles_dir, "bots.json")
    
    if not os.path.exists(profiles_dir):
        os.makedirs(profiles_dir, exist_ok=True)
        
    bots_data = {"config": {"bots": []}}
    if os.path.exists(bots_file):
        try:
            with open(bots_file, 'r') as f:
                bots_data = json.load(f)
        except Exception:
            pass
            
    bots = bots_data.get("config", {}).get("bots", [])
    found = False
    for i, b in enumerate(bots):
        if b.get("name") == bot_name:
            bots[i].update(bot_config)
            bots[i]["name"] = bot_name
            found = True
            break
            
    if not found:
        bot_config["name"] = bot_name
        bots.append(bot_config)
        
    bots_data["config"]["bots"] = bots
    
    with open(bots_file, 'w') as f:
        json.dump(bots_data, f, indent=4)
        
    return {"status": "success", "message": f"Bot {bot_name} configuration saved.", "config": bot_config}

def start_dexbot_worker(bot_name: str, private_key: str) -> dict:
    """Starts a DEXBot worker as a background process using standard python subprocess."""
    import subprocess
    import os
    
    dexbot_dir = os.path.join(PROJECT_DIR, "dexbot")
    log_file = os.path.join(PROJECT_DIR, f"dexbot_{bot_name}.log")
    
    env = os.environ.copy()
    env["BOT_NAME"] = bot_name
    env["DEXBOT_PRIVATE_KEY"] = private_key
    
    try:
        with open(log_file, "a") as f:
            process = subprocess.Popen(
                ["node", "bot.js", bot_name],
                cwd=dexbot_dir,
                env=env,
                stdout=f,
                stderr=subprocess.STDOUT
            )
            
        pid_file = os.path.join(PROJECT_DIR, f"dexbot_{bot_name}.pid")
        with open(pid_file, "w") as f:
            f.write(str(process.pid))
            
        return {"status": "success", "message": f"Bot {bot_name} started with PID {process.pid}. Logs: {log_file}"}
    except Exception as e:
        return {"error": f"Failed to start bot {bot_name}: {str(e)}"}

def stop_dexbot_worker(bot_name: str) -> dict:
    """Stops the running DEXBot worker."""
    import os
    import signal
    
    pid_file = os.path.join(PROJECT_DIR, f"dexbot_{bot_name}.pid")
    if not os.path.exists(pid_file):
        return {"error": f"No active PID file found for {bot_name}."}
        
    try:
        with open(pid_file, "r") as f:
            pid = int(f.read().strip())
        
        os.kill(pid, signal.SIGTERM)
        os.remove(pid_file)
        return {"status": "success", "message": f"Bot {bot_name} (PID {pid}) terminated."}
    except Exception as e:
        return {"error": f"Failed to stop bot {bot_name}: {str(e)}"}

def check_dexbot_status(bot_name: str) -> dict:
    """Checks the status and recent logs of a DEXBot worker."""
    import os
    
    pid_file = os.path.join(PROJECT_DIR, f"dexbot_{bot_name}.pid")
    log_file = os.path.join(PROJECT_DIR, f"dexbot_{bot_name}.log")
    
    status = "Stopped"
    if os.path.exists(pid_file):
        try:
            with open(pid_file, "r") as f:
                pid = int(f.read().strip())
            os.kill(pid, 0) # Check if process exists
            status = f"Running (PID: {pid})"
        except OSError:
            status = "Crashed/Stale PID"
            
    logs = ""
    if os.path.exists(log_file):
        try:
            with open(log_file, "r", encoding='utf-8', errors='replace') as f:
                lines = f.readlines()
                logs = "".join(lines[-20:])
        except:
            logs = "Error reading log file."
            
    return {"status": status, "recent_logs": logs}
