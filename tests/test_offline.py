#!/usr/bin/env python3
"""Offline self-check: no network, no account, no paid service."""
import importlib.util, subprocess, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load(name, rel):
    spec=importlib.util.spec_from_file_location(name, ROOT/rel)
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod
def skill_text(): return (ROOT/"SKILL.md").read_text(encoding="utf-8")
def check_frontmatter():
    text=skill_text(); assert text.startswith("---\n"), "missing frontmatter"
    assert f"name: {ROOT.name}" in text.split("---",2)[1], "name mismatch"
    assert "description:" in text.split("---",2)[1], "missing description"

def main():
    check_frontmatter(); text=skill_text()
    for phrase in ("只用原话模式","A 工具安全拦截","B 工具错误","C 已生成但质量不合格","D 用户纠正"): assert phrase in text, phrase
    assert "rw01–rw60" not in text and "zs01–zs73" not in text, "stale counts in main skill"
    for rel in ("references/实测记录.md","references/借鉴方法.md","references/历史与明细.md"): assert (ROOT/rel).exists(), rel
    print("image-gen-guide offline ok")
if __name__=="__main__": main()
