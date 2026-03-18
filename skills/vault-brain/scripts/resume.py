#!/usr/bin/env python3
"""
vault-brain resume
Reads the execution plan and handoff notes, prints what to work on next.
"""
import os
import sys
import yaml
from pathlib import Path
from datetime import datetime

VAULT_DIR = Path(os.getenv("VAULT_DIR", "/root/.openclaw/workspace/vault"))
PLAN_FILE = VAULT_DIR / "execution-plan.yaml"
HANDOFF_FILE = VAULT_DIR / "handoff-notes.md"
DEPT_DIRS = ["RnD", "Product", "Marketing", "Legal"]

def load_plan():
    if not PLAN_FILE.exists():
        return []
    with open(PLAN_FILE, "r") as f:
        return yaml.safe_load(f) or []

def load_handoff():
    if not HANDOFF_FILE.exists():
        return ""
    with open(HANDOFF_FILE, "r", encoding="utf-8") as f:
        return f.read()

def task_is_done(task):
    return task.get("status", "").lower() in ("done", "completed", "finished")

def dependencies_satisfied(task, plan):
    deps = task.get("dependencies", [])
    task_id_to_status = {t.get("id"): t.get("status", "").lower() for t in plan}
    for dep in deps:
        if task_id_to_status.get(dep) not in ("done", "completed", "finished"):
            return False
    return True

def main():
    if not VAULT_DIR.exists():
        print(f"Vault directory not found: {VAULT_DIR}. Please initialize it first.")
        sys.exit(1)
    plan = load_plan()
    handoff = load_handoff()
    print("=== Vault Brain Resume ===")
    print(f"Vault: {VAULT_DIR}")
    print(f"Loaded {len(plan)} tasks from execution plan.")
    print("\n-- Handoff notes (last 20 lines) --")
    lines = handoff.strip().splitlines()
    for line in lines[-20:]:
        print(line)
    print("\n-- Next actionable tasks --")
    next_tasks = []
    for task in plan:
        if task_is_done(task):
            continue
        if dependencies_satisfied(task, plan):
            next_tasks.append(task)
    if not next_tasks:
        print("No actionable tasks found (all pending tasks have unsatisfied dependencies).")
    else:
        for t in next_tasks:
            print(f"- [{t.get('id')}] {t.get('name')} (dependencies: {t.get('dependencies', [])})")
    print("\n-- Department folder overview --")
    for dept in DEPT_DIRS:
        dept_path = VAULT_DIR / dept
        if dept_path.exists():
            files = sorted([f.name for f in dept_path.iterdir() if f.is_file()])
            print(f"{dept}: {', '.join(files) if files else '(empty)'}")
        else:
            print(f"{dept}: (directory missing)")
    print("\nTip: Use `vault-brain wrap-up` to update task status or add notes.")
if __name__ == "__main__":
    main()