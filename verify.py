"""Offline Codex discovery test in a temporary trusted copy."""
from pathlib import Path
import os, subprocess, tempfile, shutil, tomllib
root=Path(__file__).resolve().parent
roles=set('lead_architect ux_director security_privacy full_stack_mobile qa_reliability'.split())
with tempfile.TemporaryDirectory() as d:
    project=Path(d)/'project'
    home=Path(d)/'home'
    home.mkdir()
    project.mkdir()
    for name in ['.codex/agents','.agents/skills/release-review']:
        shutil.copytree(root/name,project/name)
    shutil.copy(root/'AGENTS.md',project)
    subprocess.run(['git','init','-q'],cwd=project,check=True)
    (home/'config.toml').write_text(f'[projects."{project}"]\ntrust_level = "trusted"\n')
    prompt=subprocess.check_output(['codex','debug','prompt-input','check'],cwd=project,env={**os.environ,'CODEX_HOME':str(home)},text=True)
    descriptions=set()
    for role in sorted(roles):
        data=tomllib.loads((project/'.codex/agents'/f'{role}.toml').read_text())
        description=data["description"].strip()
        if not description or description in descriptions:
            raise ValueError(f"Empty or duplicate description for {role}")
        descriptions.add(description)
        if data['name']!=role or not data['developer_instructions'] or data['description'] not in prompt:
            raise ValueError(role)
        print('PASS',role)
    for marker in ['Engineering team protocol v1','Run after substantial changes to assess evidence']:
        if marker not in prompt: raise ValueError(marker)
        print('PASS',marker)
